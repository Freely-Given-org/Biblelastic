"""
Books (EPUB files): each top-level item of the book's table of contents becomes an entry, e.g., a chapter
(or, where a top-level item is only a title page for the items under it, each of those: see entry_items).

- Paragraphs are the book's blocks (paragraphs, list items, table cells, notes). A heading is an h1-h6 element,
  a block that the table of contents points to below its top level, or a block whose text the book's stylesheet makes bold and large.
- Bible references in the text (see references.py) become ‘cites’ anchors. A heading that names a passage (e.g., ‘Mark 1:1-20’,
  or ‘1:21-28 Jesus heals’ in a chapter about Mark) makes the text under it, up to the next heading of the same or a higher level, ‘about’ that passage.
- Footnote markers in the text are left out; the notes themselves are kept, as paragraphs of their own.
- Project Gutenberg's header and footer (its licence), and Wikisource's licence banners, are left out; Wikisource's verse numbers are kept, with a space after each.

A book's `epub` settings in the registry can leave items of its contents out (`skip`, with any `*` in a label matching anything, e.g., ‘INDEX OF *’),
move notes from the end of the book to just after the paragraph that first refers to each (`notes = "inline"`, for a book whose notes are all at its end),
give titles in capitals capital letters only at the start of words (`titles = "capitalised"`: ‘THE EPISTLE OF POLYCARP.’ → ‘The Epistle of Polycarp’),
and keep items as one entry each, with the items under them as headings (`whole`, by their titles as they're shown, e.g., ‘The Epistle to Diognetus’, rather than an entry for each chapter;
where an item and one under it have the same title, the lower one is kept whole).
They can also give items of its contents other titles (`rename`, e.g., { "Ante-Nicene Christian Library — Dialogue with Trypho" = "Dialogue with Trypho" }),
and make paragraphs that aren't in its contents headings (`headings`, by their text, if they're short, e.g., ‘Chap. *’ for ‘Chap. ii.—Justice demanded.’).
A book can be in several EPUB files (e.g., one for each of its books), read in order. A page that only lists the items under it (e.g., Wikisource's ‘Contents’ for a book's chapters) is left out,
and so is a heading over notes that are moved (Wikisource's ‘Footnotes’).
Wikisource's notes lose their links back to their markers, and its large first letters that are pictures (e.g., ‘File:Antenicene_T.jpg’) become letters.
"""
import collections
import fnmatch
import itertools
import html
import html.parser
import posixpath
import re
import zipfile

from . import items, references, usfm

# Chapters and headings with these words are lists of things, not text: references in them aren't citations
LISTING_RE = re.compile( r'(?i)\b(index|contents|bibliography|glossary|abbreviations|sigla)\b' )
BLOCKS = {'p', 'h1', 'h2', 'h3', 'h4', 'h5', 'h6', 'li', 'dt', 'dd', 'td', 'th', 'div', 'blockquote', 'figcaption', 'caption', 'pre'}
SKIPPED = {'head', 'script', 'style', 'svg', 'math'}
# Items of a book's contents that are volumes (e.g., ‘Book II’, ‘Act I’), and items under them whose labels don't say which volume they're in
VOLUME_RE = re.compile( r'(?:Book|Part|Volume|Act)\s+(?:[IVXLC]+|\d+)\b(?!:?\s*\d)' )
VOLUME_ITEM_RE = re.compile( r'(?:(?:Scene|Canto)\s+(?:[IVXLC]+|\d+)|(?:[IVXLC]+|\d+):\s)' )
# An item with items under it whose whole text is longer than this (in characters) is divided into them, even if its own page has more than its title
LONG_ITEM = 200_000
NOTE_CONTAINERS = {'aside', 'dl'} # Footnotes are in these (with epub:type="footnote", or a footnote class)
NOTE_MARKER_RE = re.compile( r'\[?\d+\]?' ) # A footnote marker's text, e.g., ‘[12]’ (Project Gutenberg's)
BOILERPLATE = {'pg-boilerplate', 'licenseContainer', 'mw-cite-backlink'} # The classes of Project Gutenberg's header and footer, and of Wikisource's licence banners and its notes' links back to their markers
DROP_INITIAL = 'dropinitial-initial' # The class of Wikisource's large first letters, which may be pictures, e.g., ‘File:Antenicene_T.jpg’ for ‘T’
DROP_INITIAL_FILE_RE = re.compile( r'_([A-Z])\.(?:jpe?g|png|gif|svg)$' )
VERSE_NUMBER = 'wst-verse' # The class of Wikisource's verse numbers
RULE_RE = re.compile( r'[—―─-]{4,}' ) # A paragraph that's only a line drawn with dashes (e.g., Wikisource's ‘————————————’ under a title) is left out
HEADING_LENGTH = 500 # The `headings` setting only makes paragraphs this short (in characters) headings
HEADINGS = {'h1', 'h2', 'h3', 'h4', 'h5', 'h6'}
NOTES_HEADING_RE = re.compile( r'(?i)foot-?notes|notes|references' ) # The heading over a page's notes (e.g., Wikisource's ‘Footnotes’)
SMALL_WORDS = {'a', 'an', 'and', 'as', 'at', 'by', 'for', 'from', 'in', 'into', 'near', 'of', 'on', 'or', 'the', 'to', 'upon', 'with'}


class Block:
    def __init__( self, tag:str, ids:list ) -> None:
        self.tag, self.ids = tag, ids
        self.parts = [] # (text, italic, heading-like)
        self.note = False
        self.markers = [] # The targets of the footnote markers in it (e.g., ‘notes.xhtml#f12’)
        self.first = False # The first block of its file (a book's files are often one per chapter, section, or e.g., prayer)

    @property
    def text( self ) -> str: return ''.join( text for text, _italic, _large in self.parts )


class _Reader( html.parser.HTMLParser ):
    """ Reads one XHTML file of a book into blocks """
    def __init__( self, styles:dict, name:str='' ) -> None:
        super().__init__( convert_charrefs=True )
        self.styles = styles # class → (bold, size in points, italic)
        self.name = name # The file's name in the book, for the targets of its footnote markers
        self.blocks, self.stack, self.block, self.pendingIds = [], [], None, []

    def _inside( self, tags:set ) -> bool: return any( tag in tags for tag, _attributes in self.stack )

    def handle_starttag( self, tag:str, attributes:list ) -> None:
        attributes = dict( attributes )
        if tag in ('br', 'img', 'hr', 'link', 'meta'):
            if tag == 'br' and self.block is not None: self.block.parts.append( (' ', False, False) )
            if attributes.get( 'id' ): self.pendingIds.append( attributes['id'] )
            return
        self.stack.append( (tag, attributes) )
        if attributes.get( 'id' ): self.pendingIds.append( attributes['id'] )
        if tag == 'a' and any( DROP_INITIAL in attributes.get( 'class', '' ).split() for _tag, attributes in self.stack ):
            letter = DROP_INITIAL_FILE_RE.search( attributes.get( 'href', '' ) )
            if letter: # (A picture of the letter, which isn't in the text, perhaps after a paragraph's number, e.g., ‘1.’)
                self.handle_data( (' ' if self.block is not None and self.block.text.strip() and not self.block.text[-1].isspace() else '') + letter.group( 1 ) )
        if tag in BLOCKS:
            self._finish()
            self.block = Block( tag, self.pendingIds ); self.pendingIds = []
            classes = ' '.join( attributes.get( 'class', '' ) for _tag, attributes in self.stack )
            self.block.note = self._inside( NOTE_CONTAINERS ) or 'footnote' in classes or any( 'footnote' in attributes.get( 'epub:type', '' ) for _tag, attributes in self.stack )

    def handle_endtag( self, tag:str ) -> None:
        if tag in ('br', 'img', 'hr', 'link', 'meta'): return
        while self.stack:
            open_tag, _attributes = self.stack.pop()
            if open_tag in BLOCKS: self._finish()
            if open_tag == tag: break

    def handle_data( self, data:str ) -> None:
        data = data.replace( '\u00ad', '' ).replace( '\u200b', '' ) # Soft hyphens and zero-width spaces are only hints for line breaking
        if self._inside( SKIPPED ) or not data: return
        if any( BOILERPLATE & set( attributes.get( 'class', '' ).split() ) for _tag, attributes in self.stack ): return
        if any( VERSE_NUMBER in attributes.get( 'class', '' ).split() for _tag, attributes in self.stack ): data = data.strip() + ' ' # (A verse's number, which is run into its text)
        # Footnote markers: a superscript link (the notes themselves are kept where they are), e.g., ‘<sup><a href="#n1">1</a></sup>’ or Project Gutenberg's ‘<a href="…#f1"><sup>[1]</sup></a>’
        links = [ attributes for tag, attributes in self.stack if tag == 'a' ]
        if links and self._inside( {'sup'} ) and ('noteref' in links[-1].get( 'epub:type', '' ) or 'note' in links[-1].get( 'href', '' )
                                                  or ('#' in links[-1].get( 'href', '' ) and NOTE_MARKER_RE.fullmatch( data.strip() ))):
            if self.block is not None:
                href = html.unescape( links[-1].get( 'href', '' ) )
                self.block.markers.append( posixpath.normpath( posixpath.join( posixpath.dirname( self.name ), href ) ) if not href.startswith( '#' ) else f'{self.name}{href}' )
            return
        if self.block is None:
            if not data.strip(): return
            self.block = Block( 'div', self.pendingIds ); self.pendingIds = []
        bold = large = italic = False
        size = 0.0
        for tag, attributes in self.stack:
            if tag in ('b', 'strong'): bold = True
            if tag in ('i', 'em'): italic = True
            for cls in attributes.get( 'class', '' ).split():
                styleBold, styleSize, styleItalic = self.styles.get( cls, (False, 0.0, False) )
                bold, italic, size = bold or styleBold, italic or styleItalic, max( size, styleSize )
        large = bold and size >= 13.5
        self.block.parts.append( (data, italic, large) )

    def _finish( self ) -> None:
        if self.block is not None and self.block.text.strip() and not RULE_RE.fullmatch( self.block.text.strip() ): self.blocks.append( self.block )
        elif self.block is not None and self.block.ids and self.blocks is not None: self.pendingIds = self.block.ids + self.pendingIds
        self.block = None

    def close( self ) -> None:
        super().close()
        self._finish()


def stylesheet_rules( css:str ) -> dict:
    """ class → (bold, size in points, italic), from a book's stylesheet (only simple ‘.class { … }’ rules are understood) """
    rules = {}
    for selector, body in re.findall( r'([^{}]+)\{([^}]*)\}', css ):
        for name in re.findall( r'\.([\w-]+)\s*$', selector.strip() ) or []:
            bold = bool( re.search( r'font-weight:\s*(bold|[6-9]00)', body ) )
            italic = bool( re.search( r'font-style:\s*italic', body ) )
            size = re.search( r'font-size:\s*([\d.]+)\s*(pt|px|em|rem)', body )
            points = 0.0
            if size: points = float(size.group( 1 )) * {'pt':1, 'px':0.75, 'em':12, 'rem':12}[size.group( 2 )]
            rules[name] = (bold, points, italic)
    return rules


def read_epub( path:str ) -> tuple:
    """ Returns (blocks in reading order, table of contents) where the table of contents is [(depth, label, block index), …] """
    with zipfile.ZipFile( path ) as book:
        container = book.read( 'META-INF/container.xml' ).decode( 'utf-8' )
        opfPath = re.search( r'full-path="([^"]+)"', container ).group( 1 )
        opf = book.read( opfPath ).decode( 'utf-8' )
        folder = posixpath.dirname( opfPath )
        within = lambda href: posixpath.normpath( posixpath.join( folder, html.unescape( href ) ) )
        manifest = { item_id:within( href ) for item_id, href in re.findall( r'<item\b[^>]*?\bid="([^"]+)"[^>]*?\bhref="([^"]+)"', opf ) }
        manifest.update( { item_id:within( href ) for href, item_id in re.findall( r'<item\b[^>]*?\bhref="([^"]+)"[^>]*?\bid="([^"]+)"', opf ) } )
        styles = {}
        for name in book.namelist():
            if name.endswith( '.css' ): styles.update( stylesheet_rules( book.read( name ).decode( 'utf-8', 'replace' ) ) )
        blocks, positions = [], {} # positions: 'file' or 'file#id' → block index
        for item_id in re.findall( r'<itemref\b[^>]*\bidref="([^"]+)"', opf ):
            name = manifest.get( item_id )
            if not name or not name.endswith( ('.html', '.xhtml', '.htm') ): continue
            positions[name] = len(blocks)
            reader = _Reader( styles, name )
            reader.feed( book.read( name ).decode( 'utf-8', 'replace' ) )
            reader.close()
            if reader.blocks: reader.blocks[0].first = True
            for block in reader.blocks:
                for block_id in block.ids: positions[f'{name}#{block_id}'] = len(blocks)
                blocks.append( block )
            for pending in reader.pendingIds: positions.setdefault( f'{name}#{pending}', len(blocks) )
        # The table of contents (EPUB 2's NCX, which EPUB 3 books usually include too)
        contents = []
        ncxName = next( (name for name in manifest.values() if name.endswith( '.ncx' )), None )
        if ncxName:
            ncx = book.read( ncxName ).decode( 'utf-8' )
            ncx = ncx[:ncx.find( '</navMap>' )] if '</navMap>' in ncx else ncx # (Not its list of the printed book's pages)
            ncxFolder = posixpath.dirname( ncxName )
            depth = 0
            for match in re.finditer( r'<navPoint\b|</navPoint>|<navLabel>\s*<text>(.*?)</text>\s*</navLabel>\s*<content\s+src="([^"]*)"', ncx, re.DOTALL ):
                if match.group( 0 ).startswith( '<navPoint' ): depth += 1
                elif match.group( 0 ) == '</navPoint>': depth -= 1
                else:
                    target = posixpath.normpath( posixpath.join( ncxFolder, html.unescape( match.group( 2 ) ) ) )
                    index = positions.get( target, positions.get( target.split( '#' )[0] ) )
                    label = usfm.WHITESPACE_RE.sub( ' ', html.unescape( match.group( 1 ) ) ).strip()
                    label = re.sub( r'\s*\[\d+\]$', '', label ) # (Without a footnote's marker)
                    if index is not None: contents.append( (depth, label, index) )
        # Which block each footnote is
        noteIds = { position:index for position, index in positions.items() if '#' in position and index < len(blocks) and blocks[index].note }
        for block in blocks: block.markers = [ noteIds[marker] for marker in block.markers if marker in noteIds ]
    return blocks, contents


def capitalised( title:str ) -> str:
    """
    A title with its words in capitals given capital letters only at their start (but small words none), without a full stop at its end,
    e.g., ‘THE EPISTLE OF IGNATIUS TO THE SMYRNÆANS.’ → ‘The Epistle of Ignatius to the Smyrnæans’, or ‘COMMANDMENT FIRST. On Faith in God.’ → ‘Commandment First. On Faith in God’
    """
    words = iter( range( 1_000 ) )
    def word( match:re.Match ) -> str:
        text = match.group( 0 )
        if re.search( r'[^\W\d_]', text ) and text != text.upper(): next( words ); return text # (Not in capitals)
        if re.fullmatch( r'[IVXLC]+', text ) and text not in ('CIVIL', 'LIVID', 'VIC'): next( words ); return text # A Roman numeral
        lower = text.lower()
        starts = not next( words ) or title[:match.start()].rstrip().endswith( ('.', ':', '—', '(') ) # (The first word, or one after a full stop, e.g., ‘Appendix. The …’)
        return lower if not starts and lower in SMALL_WORDS else lower[:1].upper() + lower[1:]
    return re.sub( r"[^\W\d_]+(?:'[^\W\d_]+)?", word, title ).rstrip( '.' )


def inline_notes( blocks:list, contents:list ) -> tuple:
    """ (blocks, contents) with each footnote (and any paragraphs that continue it) moved to just after the paragraph that first refers to it """
    moved, after = set(), collections.defaultdict( list ) # after: block index → the blocks of the notes that go after it
    for index, block in enumerate( blocks ):
        for note in block.markers:
            if note in moved or note == index: continue
            end = note + 1
            while end < len(blocks) and blocks[end].note and not blocks[end].ids: end += 1 # (A paragraph that continues the note: the next note has an id)
            for part in range( note, end ): moved.add( part )
            after[index].extend( range( note, end ) )
    # A heading over notes that are moved (e.g., Wikisource's ‘Footnotes’ at the end of each page) is left out
    dropped = { index for index, block in enumerate( blocks ) if block.tag in HEADINGS and NOTES_HEADING_RE.fullmatch( block.text.strip() ) and index + 1 in moved }
    moved |= dropped
    order = []
    def place( index:int ) -> None:
        order.append( index )
        for part in after.get( index, [] ): place( part )
    for index in range( len(blocks) ):
        if index not in moved: place( index )
    newIndex = { old:new for new, old in enumerate( order ) }
    # (An item of the contents that pointed to a note that was moved points to the next block that wasn't)
    def kept( index:int ) -> int:
        while index < len(blocks) and index in moved: index += 1
        return newIndex.get( index, len(order) )
    return [ blocks[index] for index in order ], [ (depth, label, kept( index )) for depth, label, index in contents ]


def contents_lists( blocks:list, contents:list ) -> tuple:
    """
    (blocks, contents) without the pages of items that only list the items after them (e.g., Wikisource's page for a book that only lists its chapters):
    the items it lists are put under it, if they're beside it in the contents.
    """
    simple = lambda text: re.sub( r'\W', '', text ).casefold()
    contents, dropped = list( contents ), set()
    for number, (depth, label, index) in enumerate( contents ):
        end = contents[number+1][2] if number + 1 < len(contents) else len(blocks)
        own = range( index, end )
        listed = [ simple( blocks[ix].text ) for ix in own if blocks[ix].tag == 'li' ]
        if not listed or not all( blocks[ix].tag == 'li' or blocks[ix].tag in HEADINGS for ix in own ): continue
        later = contents[number+1:]
        children = [ laterLabel for laterDepth, laterLabel, _index in itertools.takewhile( lambda item: item[0] > depth, later ) if laterDepth == depth + 1 ]
        if children and [ simple( childLabel ) for childLabel in children ] == listed: dropped.update( own ); continue
        # (Items beside it, with the items under each of them)
        count, last = 0, number
        for laterNumber in range( number + 1, len(contents) ):
            laterDepth, laterLabel, _index = contents[laterNumber]
            if laterDepth < depth: break
            if laterDepth == depth:
                if count == len(listed) or simple( laterLabel ) != listed[count]: break
                count += 1
            last = laterNumber
        if count == len(listed) and last > number:
            dropped.update( own )
            for laterNumber in range( number + 1, last + 1 ):
                laterDepth, laterLabel, laterIndex = contents[laterNumber]
                contents[laterNumber] = (laterDepth + 1, laterLabel, laterIndex)
    if not dropped: return blocks, contents
    kept = [ index for index in range( len(blocks) ) if index not in dropped ]
    newIndex = { old:new for new, old in enumerate( kept ) }
    following = lambda index: next( (newIndex[later] for later in range( index, len(blocks) ) if later in newIndex), len(kept) )
    return [ blocks[index] for index in kept ], [ (depth, label, following( index )) for depth, label, index in contents ]


def skip_items( blocks:list, contents:list, patterns:list ) -> tuple:
    """ (blocks, contents) without the items of the contents whose labels match any of the patterns (and the items under them) """
    dropped = set()
    for number, (depth, label, index) in enumerate( contents ):
        if any( fnmatch.fnmatchcase( label, pattern ) for pattern in patterns ):
            end = next( (later for laterDepth, _label, later in contents[number+1:] if laterDepth <= depth), len(blocks) )
            dropped.update( range( index, end ) )
    kept = [ index for index in range( len(blocks) ) if index not in dropped ]
    newIndex = { old:new for new, old in enumerate( kept ) }
    return [ blocks[index] for index in kept ], [ (depth, label, newIndex[index]) for depth, label, index in contents if index not in dropped and index in newIndex ]


class BookParser( items._Parser ):
    def __init__( self, context:str|None, language:str='eng' ) -> None:
        super().__init__( {}, 'Latn' )
        self.context = context # The Bible book that bare references are in (e.g., MRK for a study of Mark), if any
        self.language = language # The book's language, for the names of the Bible's books in its references (`eng` or `spa`)
        self.openAbout = [] # Headings that name a passage: (level, start token, passages)
        self.listing = 0 # While above 0: the level of the heading of an index, contents, bibliography, etc., where references aren't citations

    def close_about( self, level:int ) -> None:
        while self.openAbout and self.openAbout[-1][0] >= level:
            _level, start, passages = self.openAbout.pop()
            for passage in passages: self.parsed.anchors.append( (start, len(self.doc.tokens), 'about', passage) )

    def add_block( self, block:Block, style:str, level:int ) -> None:
        tokens = self.doc.tokens
        if level > 1: self.close_about( level )
        if level and self.listing and level <= self.listing: self.listing = 0
        if level and LISTING_RE.search( block.text ): self.listing = level
        start = len(tokens)
        self.start_paragraph( style, {} )
        italicStart = None
        for text, italic, _large in block.parts:
            if italic and italicStart is None: italicStart = len(tokens)
            elif not italic and italicStart is not None:
                if len(tokens) > italicStart: self.doc.nodes.append( ('span', italicStart, len(tokens), 'ital', {}) )
                italicStart = None
            self.add_text( text )
        if italicStart is not None and len(tokens) > italicStart: self.doc.nodes.append( ('span', italicStart, len(tokens), 'ital', {}) )
        self.end_paragraph()
        # References in the text: matched against the paragraph's words by character position
        text, offsets = '', []
        for ix in range( start, len(tokens) ):
            before, word, after, _features = tokens[ix]
            offsets.append( (len(text) + len(before), ix) ); text += before + word + after
        word_at = lambda position: next( (ix for offset, ix in reversed( offsets ) if offset <= position), start )
        for first, last, passages in references.find( text, self.context, self.language ):
            if self.listing: break # e.g., a Scripture index: its references aren't the book citing those passages
            if level == 1: break # (A chapter's title is taken from its entry in the contents)
            if level: # A heading that names a passage: what's under it is about that passage
                self.openAbout.append( (level, start, passages) ); break
            for passage in passages: self.parsed.anchors.append( (word_at( first ), word_at( max( first, last - 1 ) ) + 1, 'cites', passage) )


def entry_items( contents:list, blocks:list, whole:list|None=None ) -> tuple:
    """
    (starts, headings) for a book's table of contents: { block index: title } where each entry starts, and { block index: heading level } for the items below them.
    Each top-level item is an entry, except one with items under it whose own text is only its title (e.g., a page that only says ‘Book I’, or ‘Part I’ and
    ‘On the Creature Called Man’ for ‘Part I: On the Creature Called Man’), or, at the top level, its title and a subtitle (e.g., Standard Ebooks' half-title page,
    ‘Lilith’ and ‘A Romance’, before all its chapters): the items under it are entries instead, and its title page goes with the first of them.
    An item labelled only with a number gets the label of the item it's under (e.g., ‘Book I, III’), except under a book's own half-title
    (the only item at the top level that has items under it; in a collection, e.g., George MacDonald's stories, there are several: ‘A Double Story, III’).
    A scene or canto, or an item labelled with a number and a title, gets the name of the act or book that it's in (e.g., ‘Act I, Scene II’, or ‘Book II, 1: Expostulation’
    in a hymnbook whose books each number their hymns from 1), or else of the item it's under (‘Mutability, Canto VI’).
    An item with items under it that's very long (over LONG_ITEM characters) is divided into them too, and its own page (e.g., a proem) goes with the first of them.
    An item whose title matches one of the `whole` patterns isn't divided (unless one under it matches too).
    Entries that would have the same title get the label of the item they're under (‘PART ONE, THE FIRST STAGE’ and ‘PART TWO, THE FIRST STAGE’).
    """
    simple = lambda text: re.sub( r'\W', '', text ).casefold()
    def title_page( own:list, label:str, top:bool ) -> bool:
        """ Whether a page's text (its blocks) is only its title, which may be in several blocks (and at the top level, a subtitle after it) """
        joined = ''
        for count, text in enumerate( own, start=1 ):
            joined += simple( text )
            if joined == simple( label ):
                rest = own[count:]
                return not rest or (top and len(rest) == 1 and len(rest[0].strip()) <= 200 and not re.search( r'[.!?]$', rest[0].strip() ))
        return not own
    tree, stack, ends = [], [], {}
    for number, (depth, label, index) in enumerate( contents ):
        node = (depth, label, index, [])
        ends[id(node)] = next( (later for laterDepth, _label, later in contents[number+1:] if laterDepth <= depth), len(blocks) )
        while stack and stack[-1][0] >= depth: stack.pop()
        (stack[-1][3] if stack else tree).append( node )
        stack.append( node )
    starts, headings, under = {}, {}, {} # under: block index → the label of the item that an entry is under
    def descendants( node:tuple ):
        for child in node[3]: yield child; yield from descendants( child )
    def own_text( node:tuple ) -> list|None:
        """ The text of an item's own page (before the items under it), or None if it has none under it """
        _depth, _label, index, children = node
        return [ block.text for block in blocks[index:children[0][2]] if block.text.strip() ] if children and children[0][2] >= index else None
    matches = lambda label: any( fnmatch.fnmatchcase( label, pattern ) for pattern in whole or [] )
    def kept_whole( node:tuple ) -> bool: return matches( node[1] ) and not any( matches( descendant[1] ) for descendant in descendants( node ) )
    def visit( node:tuple, top:bool, prefix:str='', likeSiblings:bool=False, collection:bool=False, volume:str='', parent:str='' ) -> None:
        depth, label, index, children = node
        if re.fullmatch( r'[IVXLC]+|\d+', label.strip().rstrip( '.' ) ) and prefix: label = f'{prefix}, {label.strip()}' # e.g., ‘Book I, III’ for chapter III of Book I
        elif (volume or prefix) and VOLUME_ITEM_RE.match( label.strip() ): label = f'{volume or prefix}, {label.strip()}' # e.g., ‘Act I, Scene II’, or ‘Book II, 1: Expostulation’ in a hymnbook whose books each number from 1
        volume = VOLUME_RE.match( label ).group( 0 ) if VOLUME_RE.match( label ) else volume
        own = own_text( node )
        # (Where one of its siblings is only a title page, one whose own page is short, e.g., with an epigraph too, is split in the same way)
        if own is not None and not kept_whole( node ) and (title_page( own, node[1], top ) or (likeSiblings and sum( len(text.strip()) for text in own ) <= 600)
                                or sum( len(block.text) for block in blocks[index:ends[id(node)]] ) > LONG_ITEM):
            before = set( starts )
            split = any( own_text( child ) is not None and title_page( own_text( child ), child[1], False ) for child in children )
            for child in children: visit( child, False, label.split( ':' )[0].strip() if not top or collection else '', split, volume=volume, parent=label.split( ':' )[0].strip() )
            added = sorted( set( starts ) - before )
            if added and index < added[0]: # (The title page goes with the first of them)
                starts[index] = starts.pop( added[0] )
                if added[0] in under: under[index] = under.pop( added[0] )
            return
        if index not in starts: starts[index] = label; under[index] = parent
        for descendant in descendants( node ): headings.setdefault( descendant[2], descendant[0] - depth + 1 ) # Lower levels of the contents are headings
    collection = sum( 1 for node in tree if node[3] ) > 1
    for node in tree: visit( node, True, collection=collection )
    counts = collections.Counter( starts.values() )
    for index, title in starts.items():
        if counts[title] > 1 and under.get( index ): starts[index] = f'{under[index]}, {title}'
    return starts, headings


def parse( path:str|list, context:str|None=None, language:str='eng', settings:dict|None=None ) -> tuple:
    """
    Returns (parsed items, table of contents) for a book, with one entry for each top-level item of its contents (see the module's description for its settings).
    A book in several EPUB files (e.g., one for each of its books) is read from them in order, as if their contents were one.
    """
    settings = settings or {}
    blocks, contents = [], []
    for onePath in ([path] if isinstance( path, str ) else path):
        fileBlocks, fileContents = inline_notes( *read_epub( onePath ) ) if settings.get( 'notes' ) == 'inline' else read_epub( onePath )
        contents.extend( (depth, label, index + len(blocks)) for depth, label, index in fileContents )
        blocks.extend( fileBlocks )
    blocks, contents = contents_lists( blocks, contents )
    if settings.get( 'skip' ): blocks, contents = skip_items( blocks, contents, settings['skip'] )
    if settings.get( 'rename' ): contents = [ (depth, settings['rename'].get( label, label ), index) for depth, label, index in contents ]
    if settings.get( 'titles' ) == 'capitalised': contents = [ (depth, capitalised( label ), index) for depth, label, index in contents ]
    headingBlocks = { index for index, block in enumerate( blocks ) if not block.note and len(block.text) <= HEADING_LENGTH and any( fnmatch.fnmatchcase( usfm.WHITESPACE_RE.sub( ' ', block.text ).strip(), pattern ) for pattern in settings.get( 'headings', [] ) ) }
    parser = BookParser( context, language )
    tokens = parser.doc.tokens
    starts, headings = entry_items( contents, blocks, settings.get( 'whole' ) )
    if 0 not in starts: starts[0] = 'Front matter'
    names, entry, entryStart, entryTitle = 0, None, 0, ''
    def finish_entry() -> None:
        parser.close_about( 0 )
        if len(tokens) > entryStart: parser.parsed.entries.append( (entryStart, len(tokens), str(names), 'Chapter', entryTitle) )
    for index, block in enumerate( blocks ):
        if index in starts:
            finish_entry()
            names += 1
            entryStart, entryTitle = len(tokens), starts[index]
            parser.listing = 1 if LISTING_RE.search( entryTitle ) else 0
            # A chapter whose title names a passage (e.g., ‘Mark 1:1-20’) is about that passage
            found = references.find( entryTitle, parser.context, language )
            if found: parser.openAbout.append( (1, entryStart, found[0][2]) )
        level = 0
        if block.tag in HEADINGS: level = int(block.tag[1])
        elif index in headings: level = headings[index]
        elif index in headingBlocks: level = 2
        elif not block.note and all( large for text, _italic, large in block.parts if text.strip() ) and len(block.text) < 150: level = 3
        # A short line that starts a file, and isn't a sentence, is that file's title, e.g., ‘God of Grace,’ for a prayer in a book of them
        elif block.first and index not in starts and not block.note and len(block.text.strip()) <= 50 and not block.text.strip()[:1].islower() and not re.search( r'[.!?:;”"’)\]]$', block.text.strip() ): level = 3
        if index in starts and (level or block.text.strip() == entryTitle): level = 1 # The chapter's own title
        style = 'note' if block.note else f'h{level}' if level else 'li' if block.tag == 'li' else 'p'
        parser.add_block( block, style, level )
    finish_entry()
    return parser.finish(), contents
