// The Biblelastic engine in a web worker. Use it through biblelastic.js.
//
// It has to be a worker: the engine reads module files synchronously, and browsers only allow
// synchronous file access (to the Origin Private File System, OPFS) inside workers.
// Each installed module is kept open, and the engine asks for byte ranges of it as it needs them.
//
// There are three ways to read, chosen when starting:
//   'auto'    (The default.) Shared read-only access handles where the browser has them, or else 'blob'.
//   'blob'    FileReaderSync on slices of the file. Works in every browser, and in several tabs at once, but each read is slow.
//   'handle'  An exclusive FileSystemSyncAccessHandle. Locks the file, so only one tab can have the modules open.

const FOLDER = 'modules';
const encoder = new TextEncoder(), decoder = new TextDecoder();
let engine = null;   // The WebAssembly module's exports
let files = [];      // { name, file } or { name, handle }; the index is the engine's file number
let reader = 'auto';
let reading = 'blob'; // What 'auto' turned out to be
const fileReader = new FileReaderSync();

const imports = { biblelastic: {
    storage_read(file, offset, pointer, length) { // memory.buffer is fetched each time because it's replaced whenever the memory grows
        const source = files[file];
        if (source.handle) return source.handle.read(new Uint8Array(engine.memory.buffer, pointer, length), { at: offset });
        const data = new Uint8Array(fileReader.readAsArrayBuffer(source.file.slice(offset, offset + length)));
        new Uint8Array(engine.memory.buffer, pointer, data.length).set(data);
        return data.length;
    },
} };

function withText(text, call) {
    const bytes = encoder.encode(text);
    const pointer = engine.allocate(bytes.length);
    new Uint8Array(engine.memory.buffer, pointer, bytes.length).set(bytes);
    try { return call(pointer, bytes.length); } finally { engine.release(pointer, bytes.length); }
}

const folder = async () => (await navigator.storage.getDirectory()).getDirectoryHandle(FOLDER, { create: true });

function closeModules() {
    engine.clear_modules();
    for (const file of files) file.handle?.close();
    files = [];
}

async function openModules() {
    closeModules();
    const found = [];
    for await (const [name, handle] of (await folder()).entries())
        if (handle.kind === 'file' && name.endsWith('.blm')) found.push([name.slice(0, -4), handle]);
    found.sort((a, b) => a[0] < b[0] ? -1 : 1);
    reading = reader;
    if (reader === 'auto') { // A browser that doesn't know about read-only handles gives an exclusive one, so a second one can't be opened
        reading = 'blob';
        if (found.length) try {
            const first = await found[0][1].createSyncAccessHandle({ mode: 'read-only' });
            try { (await found[0][1].createSyncAccessHandle({ mode: 'read-only' })).close(); reading = 'shared'; } catch { /* Exclusive */ } finally { first.close(); }
        } catch { /* Open elsewhere, or no access handles at all */ }
    }
    for (const [name, fileHandle] of found) {
        files.push(reading === 'blob' ? { name, file: await fileHandle.getFile() }
                                      : { name, handle: await fileHandle.createSyncAccessHandle(reading === 'shared' ? { mode: 'read-only' } : undefined) });
        withText(name, (pointer, length) => engine.add_module(pointer, length, files.length - 1));
    }
}

// Downloads. Like the app's own on phones (see app/lib/engine/engine_native.dart), each goes into a partial file first, which a later try carries on from
// if the connection is lost. Only once it's all there, and its SHA-256 is right, does it take the place of the old copy.
const TRIES = 6;
const QUIET = 30000; // ms to wait for a connection that has stopped sending, before giving up on it and trying again
const pause = milliseconds => new Promise(resolve => setTimeout(resolve, milliseconds));

/** An error that trying again won't help (e.g., the file isn't there) */
class Hopeless extends Error {}

async function copy(from, to) {
    const source = await from.createSyncAccessHandle();
    try {
        const target = await to.createSyncAccessHandle();
        try {
            target.truncate(0);
            const piece = new Uint8Array(1 << 20);
            for (let at = 0, length; (length = source.read(piece, { at })) > 0; at += length) store(target, piece.subarray(0, length), at);
            target.flush();
        } finally { target.close(); }
    } finally { source.close(); }
}

function store(handle, data, at) {
    let written;
    try { written = handle.write(data, { at }); } catch (error) { if (error.name !== 'QuotaExceededError') throw error; }
    if (written !== data.length) throw new Hopeless("There isn't enough space for it in this browser's storage");
}

// One try at downloading into the partial file: carrying on from its end if the server can send the rest
async function fetchInto(handle, url, onWritten) {
    const stop = new AbortController();
    let timer;
    const waitAgain = () => { clearTimeout(timer); timer = setTimeout(() => stop.abort(new Error('the connection stopped sending')), QUIET); };
    waitAgain();
    try {
        const have = handle.getSize();
        // (Not through the browser's cache, which would only keep a second copy, and would give a download that arrived wrong again)
        const response = await fetch(url, { cache: 'no-store', signal: stop.signal, headers: have ? { Range: `bytes=${have}-` } : {} });
        const { status, headers } = response;
        if (status === 416 && have) return; // It's all here already
        if (status !== 200 && status !== 206)
            throw new (status >= 400 && status < 500 && status !== 408 && status !== 429 ? Hopeless : Error)(`HTTP ${status}`);
        const carryOn = status === 206; // Otherwise the server sent it all again
        if (carryOn && !headers.get('Content-Range')?.startsWith(`bytes ${have}-`)) { handle.truncate(0); throw new Error('the server sent the wrong part'); }
        if (!carryOn) handle.truncate(0);
        let written = carryOn ? have : 0;
        const expected = headers.has('Content-Length') && !headers.has('Content-Encoding') ? written + Number(headers.get('Content-Length')) : null;
        onWritten(written);
        const reader = response.body.getReader();
        for (;;) {
            const { done, value } = await reader.read();
            if (done) break;
            waitAgain();
            store(handle, value, written);
            written += value.length;
            onWritten(written);
        }
        if (expected !== null && written !== expected) throw new Error('the connection closed early');
    } finally {
        clearTimeout(timer);
        stop.abort(); // Nothing more is wanted from a try that failed
        handle.flush();
    }
}

async function hashOf(handle) {
    const data = new Uint8Array(handle.getSize());
    for (let at = 0; at < data.length;) {
        const length = handle.read(data.subarray(at), { at });
        if (!length) throw new Error("the download couldn't be read back");
        at += length;
    }
    return Array.from(new Uint8Array(await crypto.subtle.digest('SHA-256', data)), byte => byte.toString(16).padStart(2, '0')).join('');
}

/** Download a module, and give the name of the (finished and checked) partial file that it's in */
async function download({ name, url, sha256 }, progress) {
    const directory = await folder();
    // The partial file is named for the version being downloaded, so that a try that carries on never mixes two versions
    const partial = `${name}.${sha256 ? sha256.slice(0, 16) : 'unknown'}.part`;
    const others = [];
    for await (const file of directory.keys()) if (file.startsWith(`${name}.`) && file.endsWith('.part') && file !== partial) others.push(file);
    for (const file of others) await directory.removeEntry(file).catch(() => {}); // Partial downloads of other versions (unless another tab is busy with one)
    let handle;
    try { handle = await (await directory.getFileHandle(partial, { create: true })).createSyncAccessHandle(); }
    catch (error) { throw error.name === 'NoModificationAllowedError' ? new Error(`${name} is already being downloaded in another tab.`) : error; }
    let useless = false;
    try {
        if (!sha256) handle.truncate(0); // What was left by an earlier download could be of any version
        for (let attempt = 1; ; attempt++) {
            try { await fetchInto(handle, url, written => progress({ name, written })); break; }
            catch (error) {
                if (error instanceof Hopeless) { useless = true; throw new Error(`${name} couldn't be downloaded (${error.message})`); }
                if (attempt >= TRIES) throw new Error(`${name} couldn't be downloaded (${error.message}). Try again to carry on from where it stopped.`);
                await pause(1000 * 2 ** (attempt - 1)); // 1, 2, 4, 8, 16 s
            }
        }
        if (sha256 && await hashOf(handle) !== sha256) {
            useless = true;
            throw new Error(`${name} didn't download correctly (its SHA-256 isn't the catalogue's), so it wasn't installed. Try again.`);
        }
    } finally {
        handle.close();
        if (useless) await directory.removeEntry(partial).catch(() => {});
    }
    return partial;
}

const list = () => files.map(file => ({ name: file.name, bytes: file.handle ? file.handle.getSize() : file.file.size }));

const actions = {
    async start({ wasm, reader: wanted, cacheBytes }) {
        reader = wanted ?? reader;
        const response = await fetch(wasm);
        if (!response.ok) throw new Error(`${wasm}: ${response.status}`);
        engine = (await WebAssembly.instantiate(await response.arrayBuffer(), imports)).instance.exports;
        if (cacheBytes) engine.set_cache_bytes(cacheBytes); // How much of the modules the engine may keep in memory
        await openModules();
        return list();
    },

    // Put a module that has been downloaded in the place of the old copy (if there is one)
    async place({ name, partial }) {
        closeModules();
        try {
            const directory = await folder();
            const handle = await directory.getFileHandle(partial);
            if (handle.move) await handle.move(`${name}.blm`);
            else { // A browser that can't rename files
                await copy(handle, await directory.getFileHandle(`${name}.blm`, { create: true }));
                await directory.removeEntry(partial);
            }
        } catch (error) {
            if (error.name === 'NoModificationAllowedError') throw new Error(`${name} is open in another tab. Close that, then try again.`);
            throw error;
        } finally { await openModules(); }
        return list();
    },

    async remove({ names }) { // No names: remove them all
        closeModules();
        const directory = await folder();
        const all = [];
        for await (const name of directory.keys()) all.push(name);
        for (const name of all) if (!names || names.includes(name.replace(/\.blm$/, ''))) await directory.removeEntry(name);
        await openModules();
        return list();
    },

    async list() { return list(); },

    // text: lines of key=value (see crates/biblelastic-engine/src/api.rs)
    async request({ text }) {
        const started = performance.now();
        const json = withText(text, (pointer, length) => {
            const result = engine.request(pointer, length);
            const size = new DataView(engine.memory.buffer).getUint32(result, true);
            return decoder.decode(new Uint8Array(engine.memory.buffer, result + 4, size));
        });
        const milliseconds = performance.now() - started;
        return { ...JSON.parse(json), milliseconds, memoryBytes: engine.memory.buffer.byteLength, reading };
    },
};

// One at a time, in the order that they arrive. Downloads (and removals, which mustn't take a partial file away from one) wait for each other
// in a queue of their own, so that the engine can still be asked things while a module is downloading.
let queue = Promise.resolve(), downloads = Promise.resolve();
const perform = (action, parameters) => {
    const result = queue.then(() => {
        if (!engine && action !== 'start') throw new Error('the engine has not been started');
        return actions[action](parameters);
    });
    queue = result.catch(() => {});
    return result;
};
onmessage = ({ data: { id, action, ...parameters } }) => {
    const answer = result => result.then(result => postMessage({ id, result }), error => postMessage({ id, error: String(error.message ?? error) }));
    if (action === 'install') downloads = downloads.then(() => answer(
        download(parameters, progress => postMessage({ id, progress })).then(partial => perform('place', { name: parameters.name, partial }))));
    else if (action === 'remove') downloads = downloads.then(() => answer(perform(action, parameters)));
    else answer(perform(action, parameters));
};
