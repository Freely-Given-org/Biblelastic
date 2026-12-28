"""
Finding Bible references in plain English text, e.g., ‘John 3:16’, ‘2 Tim. 3:1–9’, ‘Mark 2-3:6’, ‘Rom 8:28, 31-39; 9:1’, or ‘Jude 5’,
or in the older way, with chapters in Roman numerals, e.g., ‘Eph. v. 21’ or ‘Num. xii. 14, 15; xiii. 2’, or Spanish text, e.g., ‘Juan 3:16’, ‘Sal 119:105’, or ‘1 Co 13:4-7’ (with language='spa')

Each reference found becomes passages in the form that the compiler reads: ‘JHN 3:16’, ‘TI2 3:1-3:9’, or ‘ROM 8’ for a whole chapter.
A book's name must be followed by a number, so ‘Mark’ the name (or ‘Job’ the word) isn't taken for a book on its own.
Where the context gives a book (e.g., a chapter of a book about Mark), bare ‘(1:21-28)’ is taken to be in that book too.
"""
import re

# Names and abbreviations → BibleOrgSys codes. Keys are in lower case without dots or spaces, e.g., ‘1cor’ or ‘songofsongs’.
_NAMES = {
    'GEN':'genesis gen gn ge', 'EXO':'exodus exod exo ex', 'LEV':'leviticus lev lv le', 'NUM':'numbers num nm nu', 'DEU':'deuteronomy deut deu dt',
    'JOS':'joshua josh jos', 'JDG':'judges judg jdg jgs', 'RUT':'ruth ru rth', 'SA1':'1samuel 1sam 1sa 1sm isamuel', 'SA2':'2samuel 2sam 2sa 2sm iisamuel',
    'KI1':'1kings 1kgs 1ki ikings', 'KI2':'2kings 2kgs 2ki iikings', 'CH1':'1chronicles 1chron 1chr 1ch ichronicles', 'CH2':'2chronicles 2chron 2chr 2ch iichronicles',
    'EZR':'ezra ezr', 'NEH':'nehemiah neh', 'EST':'esther esth est', 'JOB':'job jb', 'PSA':'psalm psalms ps psa pss', 'PRO':'proverbs prov pro prv pr',
    'ECC':'ecclesiastes eccl eccles ecc qoh', 'SNG':'songofsongs songofsolomon song sos canticles', 'ISA':'isaiah isa is', 'JER':'jeremiah jer',
    'LAM':'lamentations lam', 'EZE':'ezekiel ezek eze ezk', 'DAN':'daniel dan dn', 'HOS':'hosea hos', 'JOL':'joel joe jl', 'AMO':'amos am',
    'OBA':'obadiah obad ob', 'JNA':'jonah jon', 'MIC':'micah mic', 'NAH':'nahum nah', 'HAB':'habakkuk hab', 'ZEP':'zephaniah zeph zep',
    'HAG':'haggai hag', 'ZEC':'zechariah zech zec', 'MAL':'malachi mal',
    'MAT':'matthew matt mat mt', 'MRK':'mark mk mrk mar', 'LUK':'luke lk luk', 'JHN':'john jn jhn joh', 'ACT':'acts act ac', 'ROM':'romans rom ro rm',
    'CO1':'1corinthians 1cor 1co icorinthians', 'CO2':'2corinthians 2cor 2co iicorinthians', 'GAL':'galatians gal', 'EPH':'ephesians eph',
    'PHP':'philippians philip phil php', 'COL':'colossians col', 'TH1':'1thessalonians 1thess 1thes 1th ithessalonians', 'TH2':'2thessalonians 2thess 2thes 2th iithessalonians',
    'TI1':'1timothy 1tim 1ti itimothy', 'TI2':'2timothy 2tim 2ti iitimothy', 'TIT':'titus tit', 'PHM':'philemon philem phlm phm', 'HEB':'hebrews heb',
    'JAM':'james jas jam jms', 'PE1':'1peter 1pet 1pe 1pt ipeter', 'PE2':'2peter 2pet 2pe 2pt iipeter', 'JN1':'1john 1jn 1jo 1jhn ijohn', 'JN2':'2john 2jn 2jo 2jhn iijohn',
    'JN3':'3john 3jn 3jo 3jhn iiijohn', 'JDE':'jude jud jd', 'REV':'revelation rev rv apocalypse',
}
# The same in Spanish (without accents), e.g., ‘exodo’ for ‘Éxodo’
_SPANISH_NAMES = {
    'GEN':'genesis gn gen ge', 'EXO':'exodo ex exo', 'LEV':'levitico lv lev', 'NUM':'numeros nm num nu', 'DEU':'deuteronomio dt deut',
    'JOS':'josue jos', 'JDG':'jueces jue jc', 'RUT':'rut rt', 'SA1':'1samuel 1sam 1sa', 'SA2':'2samuel 2sam 2sa',
    'KI1':'1reyes 1re 1ry', 'KI2':'2reyes 2re 2ry', 'CH1':'1cronicas 1cron 1cro 1cr', 'CH2':'2cronicas 2cron 2cro 2cr',
    'EZR':'esdras esd', 'NEH':'nehemias neh', 'EST':'ester est', 'JOB':'job', 'PSA':'salmos salmo sal', 'PRO':'proverbios prov pr pro',
    'ECC':'eclesiastes ecl ec qoh', 'SNG':'cantares cantar cantardeloscantares cnt cant', 'ISA':'isaias is isa', 'JER':'jeremias jer jr',
    'LAM':'lamentaciones lam lm', 'EZE':'ezequiel ez eze ezq', 'DAN':'daniel dn dan', 'HOS':'oseas os', 'JOL':'joel jl', 'AMO':'amos am',
    'OBA':'abdias abd', 'JNA':'jonas jon', 'MIC':'miqueas mi miq', 'NAH':'nahum nah', 'HAB':'habacuc hab', 'ZEP':'sofonias sof',
    'HAG':'hageo hag ag', 'ZEC':'zacarias zac', 'MAL':'malaquias mal',
    'MAT':'mateo mt mat', 'MRK':'marcos mr mc mar', 'LUK':'lucas lc luc', 'JHN':'juan jn', 'ACT':'hechos hch hech', 'ROM':'romanos ro rom',
    'CO1':'1corintios 1cor 1co', 'CO2':'2corintios 2cor 2co', 'GAL':'galatas gal ga', 'EPH':'efesios ef', 'PHP':'filipenses fil flp',
    'COL':'colosenses col', 'TH1':'1tesalonicenses 1tes 1ts', 'TH2':'2tesalonicenses 2tes 2ts', 'TI1':'1timoteo 1tim 1ti', 'TI2':'2timoteo 2tim 2ti',
    'TIT':'tito tit', 'PHM':'filemon filem flm', 'HEB':'hebreos heb he', 'JAM':'santiago sant stg', 'PE1':'1pedro 1pe', 'PE2':'2pedro 2pe',
    'JN1':'1juan 1jn', 'JN2':'2juan 2jn', 'JN3':'3juan 3jn', 'JDE':'judas jud', 'REV':'apocalipsis apoc ap',
}
BOOKS = { name:BBB for BBB, names in _NAMES.items() for name in names.split() }
SPANISH_BOOKS = { name:BBB for BBB, names in _SPANISH_NAMES.items() for name in names.split() }
SINGLE_CHAPTER = {'OBA', 'PHM', 'JN2', 'JN3', 'JDE'}
# How many chapters each book has, for references with Roman numerals (where e.g. ‘Phil. c. 2’ may mean chapter 2 of another book called Phil.)
CHAPTER_COUNTS = dict( zip( _NAMES, (50,40,27,36,34,24,21,4,31,24,22,25,29,36,10,13,10,42,150,31,12,8,66,52,5,48,12,14,3,9,1,4,7,3,3,3,2,14,4,28,16,24,21,28,16,16,13,6,6,4,4,5,3,6,4,3,1,13,5,5,3,5,1,1,1,22) ) )

_NUMBERED = r'(?:[1-3]|I{1,3})\s*'
_NAME = r'[A-Z][a-z]+(?:\s+of\s+(?:Songs|Solomon))?'
_SPANISH_NAME = r'[A-ZÁÉÍÓÚ][a-záéíóúñü]+(?:\s+de\s+los\s+Cantares)?'
_RANGE = r'\d{1,3}(?::\d{1,3}[a-c]?)?(?:\s*[-–]\s*\d{1,3}(?::\d{1,3})?[a-c]?)?'
_NEXT_BOOK = r'(?!\s*[A-Z][a-z]+\.?\s+\d)' # A later number that starts another reference (e.g., the 2 in ‘1 Cor. 10:6; 2 Cor. 3:5’) isn't part of this one
REFERENCE_RE = re.compile( rf'\b(?P<book>(?:{_NUMBERED})?{_NAME})\.?\s+(?P<ranges>{_RANGE}(?:\s*[,;]\s*{_RANGE}{_NEXT_BOOK})*)' )
SPANISH_REFERENCE_RE = re.compile( rf'(?<!\w)(?P<book>(?:{_NUMBERED})?{_SPANISH_NAME})\.?\s+(?P<ranges>{_RANGE}(?:\s*[,;]\s*{_RANGE}{_NEXT_BOOK})*)' )
BARE_RE = re.compile( rf'(?<![\w:.])(?P<ranges>\d{{1,3}}:\d{{1,3}}[a-c]?(?:\s*[-–]\s*\d{{1,3}}(?::\d{{1,3}})?[a-c]?)?(?:\s*[,;]\s*{_RANGE}{_NEXT_BOOK})*)(?![\w:])' )
_ROMAN_PART = r'(?:[ivxlc]{1,8}|[IVXLC]{1,8})\.\s*\d{1,3}(?:\s*[-–]\s*\d{1,3})?(?:\s*,\s*\d{1,3}(?:\s*[-–]\s*\d{1,3})?)*' # e.g., ‘xii. 14, 15’ (or ‘XII. 14, 15’)
ROMAN_RE = re.compile( rf'\b(?P<book>(?:{_NUMBERED})?{_NAME})\.?\s+(?P<ranges>{_ROMAN_PART}(?:\s*;\s*{_ROMAN_PART}{_NEXT_BOOK})*)(?:(?![\w])|(?=ff?\b))' ) # (‘xviii. 18f.’ is taken as only verse 18, as ‘18:18f.’ is)
# Before a reference with Roman numerals, these mean it's to a work on that book, e.g., Origen's ‘Hom. in Num. XIV. 1’ (his fourteenth homily on Numbers), or ‘Hist. Eccles. III. 2’;
# and before one in capitals, so does ‘in’ (‘Origen (in Gen. II. 2)’)
WORK_BEFORE_RE = re.compile( r'\b(?:(?:Hom|Homil|Comment|Comm|Selecta|Tract|Expos|Enarr)\.?\s+in|Hist)\.?\s+$' )
CAPITALS_WORK_BEFORE_RE = re.compile( r'\bin\s+$' )
VERSES_RE = re.compile( r'\((?P<ranges>\d{1,2}(?:\s*[-–]\s*\d{1,2})?(?:\s*,\s*\d{1,2}(?:\s*[-–]\s*\d{1,2})?)*)\)' ) # e.g., (1-2), in a one-chapter book


def book_code( name:str, language:str='eng' ) -> str|None:
    key = re.sub( r'[\s.]', '', name ).lower()
    if language == 'spa': return SPANISH_BOOKS.get( key.translate( _UNACCENTED ) )
    return BOOKS.get( key )

_UNACCENTED = str.maketrans( 'áéíóúü', 'aeiouu' )


def roman( numeral:str ) -> int|None:
    """ The value of a Roman numeral in lower case (e.g., ‘xliv’ → 44), or None if it isn't one written in the usual way """
    values = {'i':1, 'v':5, 'x':10, 'l':50, 'c':100}
    total = sum( -values[letter] if values[letter] < values.get( later, 0 ) else values[letter] for letter, later in zip( numeral, numeral[1:] + ' ' ) )
    written, rest = '', total # (Written again in the usual way, to compare)
    for value, letters in ((100,'c'), (90,'xc'), (50,'l'), (40,'xl'), (10,'x'), (9,'ix'), (5,'v'), (4,'iv'), (1,'i')):
        count, rest = divmod( rest, value )
        written += letters * count
    return total if total and written == numeral else None


def _roman_ranges( BBB:str, ranges:str ) -> str|None:
    """ ‘v. 21, 22; vi. 2’ → ‘5:21, 22; 6:2’ (or None if a chapter isn't in the book) """
    parts = []
    for part in re.split( r'\s*;\s*', ranges.strip() ):
        numeral, verses = part.split( '.', 1 )
        chapter = roman( numeral.lower() )
        if chapter is None or chapter > CHAPTER_COUNTS[BBB]: return None
        parts.append( f'{chapter}:{verses.strip()}' )
    return '; '.join( parts )


def _passages( BBB:str, ranges:str ) -> list:
    """ ‘3:16–17, 20; 4:2’ in a book → ['JHN 3:16-3:17', 'JHN 3:20', 'JHN 4:2'] (a later number without a chapter is a verse, after one with a verse) """
    passages, chapter, verses = [], None, False
    for part in re.split( r'\s*[,;]\s*', ranges.strip() ):
        match = re.fullmatch( r'(\d+)(?::(\d+))?[a-c]?(?:\s*[-–]\s*(\d+)(?::(\d+))?[a-c]?)?', part )
        if not match: return []
        first, firstVerse, last, lastVerse = (int(group) if group else None for group in match.groups())
        if BBB in SINGLE_CHAPTER and firstVerse is None and lastVerse is None: # Jude 5 is verse 5, and Jude 1-4 is verses 1-4
            first, firstVerse, last, lastVerse = 1, first, (1 if last is not None else None), last
        elif firstVerse is None and verses: # The 20 in ‘3:16, 20’ is a verse of chapter 3
            first, firstVerse = chapter, first
            if last is not None and lastVerse is None: last, lastVerse = chapter, last
        chapters = CHAPTER_COUNTS.get( BBB, 150 ) # (e.g., ‘Ep. ad Phil. 9’ is Polycarp's, not Paul's: Philippians has 4 chapters)
        if firstVerse is None: # Whole chapters: ‘Romans 8’, ‘Mark 2-3’, or ‘Mark 2-3:6’
            if first > chapters or (last or 0) > chapters and lastVerse is None: return []
            if last is None: passages.append( f'{BBB} {first}' ); chapter, verses = first, False; continue
            if lastVerse is None: passages.append( f'{BBB} {first}-{last}' ); chapter, verses = last, False; continue
            firstVerse = 1
        if last is None: last, lastVerse = first, firstVerse
        elif lastVerse is None: last, lastVerse = first, last # ‘3:16-18’
        if (last, lastVerse) < (first, firstVerse) or not 0 < first <= chapters or last > chapters or not 0 < firstVerse <= 176 or lastVerse > 176: return []
        if BBB in SINGLE_CHAPTER and (first, last) != (1, 1): return [] # e.g., ‘9:5’ can't be in Jude
        passages.append( f'{BBB} {first}:{firstVerse}' + ('' if (last, lastVerse) == (first, firstVerse) else f'-{last}:{lastVerse}') )
        chapter, verses = last, True
    return passages


def find( text:str, context:str|None=None, language:str='eng' ) -> list:
    """
    The Bible references in some text: [(start, end, [passage, …]), …] with character offsets.
    context is the book that bare references (e.g., ‘(1:21-28)’) are taken to be in, if any. language is `eng` or `spa` (for the books' names).
    """
    found, taken = [], []
    for match in (SPANISH_REFERENCE_RE if language == 'spa' else REFERENCE_RE).finditer( text ):
        BBB = book_code( match.group( 'book' ), language )
        if not BBB: continue
        passages = _passages( BBB, match.group( 'ranges' ) )
        if passages: found.append( (match.start(), match.end(), passages) ); taken.append( (match.start(), match.end()) )
    if language != 'spa':
        for match in ROMAN_RE.finditer( text ):
            BBB = book_code( match.group( 'book' ) )
            ranges = _roman_ranges( BBB, match.group( 'ranges' ) ) if BBB else None
            before = text[max( 0, match.start() - 30 ):match.start()]
            if WORK_BEFORE_RE.search( before ) or (match.group( 'ranges' )[:1].isupper() and CAPITALS_WORK_BEFORE_RE.search( before )): continue
            if ranges and (passages := _passages( BBB, ranges )) and not any( start < match.end() and match.start() < end for start, end in taken ):
                found.append( (match.start(), match.end(), passages) ); taken.append( (match.start(), match.end()) )
    if context:
        outside = lambda match: not any( start <= match.start() < end for start, end in taken )
        for match in BARE_RE.finditer( text ):
            if outside( match ) and (passages := _passages( context, match.group( 'ranges' ) )): found.append( (match.start(), match.end(), passages) )
        if context in SINGLE_CHAPTER:
            for match in VERSES_RE.finditer( text ):
                if outside( match ) and (passages := _passages( context, match.group( 'ranges' ) )): found.append( (match.start( 'ranges' ), match.end( 'ranges' ), passages) )
    found.sort()
    return found
