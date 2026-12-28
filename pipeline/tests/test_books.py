"""
Tests for books (epub.py) and for finding Bible references in plain text (references.py).
Run from the pipeline/ folder with: python3 -m unittest discover tests
"""
import sys
import tempfile
import unittest
import zipfile
from pathlib import Path

sys.path.insert( 0, str( Path( __file__ ).resolve().parent.parent ) )
from biblelastic_ingest import epub, references

CONTAINER = '<?xml version="1.0"?><container><rootfiles><rootfile full-path="OEBPS/content.opf" media-type="application/oebps-package+xml"/></rootfiles></container>'
OPF = '''<package><manifest><item id="one" href="one.xhtml" media-type="application/xhtml+xml"/><item id="two" href="two.xhtml" media-type="application/xhtml+xml"/>
<item id="toc" href="toc.ncx" media-type="application/x-dtbncx+xml"/><item id="css" href="style.css" media-type="text/css"/></manifest>
<spine toc="toc"><itemref idref="one"/><itemref idref="two"/></spine></package>'''
NCX = '''<ncx><docTitle><text>A Book</text></docTitle><navMap>
<navPoint><navLabel><text>Preface</text></navLabel><content src="one.xhtml"/></navPoint>
<navPoint><navLabel><text>Mark 1:1-20</text></navLabel><content src="two.xhtml"/>
  <navPoint><navLabel><text>1:9-11 Baptism</text></navLabel><content src="two.xhtml#b"/></navPoint></navPoint></navMap></ncx>'''
ONE = '<html><body><p>Why we <em>wrote</em> this.</p></body></html>'
TWO = '''<html><body><h1>Mark 1:1-20</h1><p>John appears (see Isa. 40:3; Mal 3:1).<sup><a epub:type="noteref" href="#n1">1</a></sup></p>
<p id="b">1:9-11 Baptism</p><p>Compare 1:14 and <span class="big">not a heading here</span>.</p><p><span class="big">Big Heading</span></p>
<aside epub:type="footnote" id="n1"><p>1 A note.</p></aside></body></html>'''
CSS = '.big { font-weight: bold; font-size: 22pt; }'


class ReferenceTests( unittest.TestCase ):
    def test_references( self ):
        cases = { 'John 3:16':['JHN 3:16'], '2 Tim. 3:1–9':['TI2 3:1-3:9'], 'Mark 2-3:6':['MRK 2:1-3:6'], 'Rom 8:28, 31-39; 9:1':['ROM 8:28', 'ROM 8:31-8:39', 'ROM 9:1'],
                  'Jude 5':['JDE 1:5'], 'Romans 8':['ROM 8'], 'Job 38–41':['JOB 38-41'], 'II Kings 2:11':['KI2 2:11'], 'Song of Songs 2:4':['SNG 2:4'] }
        for text, expected in cases.items(): self.assertEqual( [ passage for _start, _end, passages in references.find( text ) for passage in passages ], expected, text )
        for text in ('the Mark of a True Disciple', 'Enoch 1:9', 'I am 5:2 tall'): self.assertEqual( references.find( text ), [], text )

    def test_roman_chapters( self ):
        cases = { 'Eph. v. 21; 1 Pet. v. 5.':['EPH 5:21', 'PE1 5:5'], 'Num. xii. 14, 15.':['NUM 12:14', 'NUM 12:15'], 'Gen. iv. 3-8, The writer':['GEN 4:3-4:8'],
                  'Matt. v. 3, 4; vi. 2; Mark i. 1':['MAT 5:3', 'MAT 5:4', 'MAT 6:2', 'MRK 1:1'], 'Ps. cxix. 105':['PSA 119:105'], 'John 3:16 and Rom. viii. 28':['JHN 3:16', 'ROM 8:28'],
                  'Luke xviii. 18f.':['LUK 18:18'], 'Matt. VI. 16.':['MAT 6:16'], 'written in John i. 6':['JHN 1:6'] }
        for text, expected in cases.items(): self.assertEqual( [ passage for _start, _end, passages in references.find( text ) for passage in passages ], expected, text )
        for text in ('Chap. i. 2', 'Wisd. ii. 24', 'Pol. Ep. ad Phil. c. 2', 'Gen. iiii. 2', 'Ep. ad Phil. 9, 13', 'Mar 27, 2020', '2 Peter 4:5', 'Hist. Eccl. iii. 39', 'Hom. in Num. XIV. 1', 'Origen (in Gen. II. 2)', 'Matt. Iv. 2'): self.assertEqual( references.find( text ), [], text ) # (Philippians has 4 chapters)
        self.assertEqual( [ references.roman( numeral ) for numeral in ('iv', 'xliv', 'cxix', 'vx', 'iiii') ], [4, 44, 119, None, None] )

    def test_context( self ):
        self.assertEqual( references.find( 'Seeking service (1:21-28).', 'MRK' ), [ (17, 24, ['MRK 1:21-1:28']) ] )
        self.assertEqual( references.find( 'Never forget. (1-2) and (9:5)', 'JDE' ), [ (15, 18, ['JDE 1:1-1:2']) ] ) # Jude has no chapter 9
        self.assertEqual( references.find( 'Seeking service (1:21-28).' ), [] ) # No context: a bare reference isn't taken


class BookTests( unittest.TestCase ):
    def test_book( self ):
        with tempfile.TemporaryDirectory() as folderName:
            path = Path( folderName ) / 'book.epub'
            with zipfile.ZipFile( path, 'w' ) as book:
                for name, content in (('META-INF/container.xml', CONTAINER), ('OEBPS/content.opf', OPF), ('OEBPS/toc.ncx', NCX),
                                      ('OEBPS/one.xhtml', ONE), ('OEBPS/two.xhtml', TWO), ('OEBPS/style.css', CSS)):
                    book.writestr( name, content )
            parsed, contents = epub.parse( str(path), 'MRK' )
        self.assertEqual( [ (depth, label) for depth, label, _index in contents ], [ (1, 'Preface'), (1, 'Mark 1:1-20'), (2, '1:9-11 Baptism') ] )
        tokens = parsed.doc.tokens
        text = lambda start, end: ''.join( before+word+after for before,word,after,_features in tokens[start:end] )
        self.assertEqual( [ (entry[2], entry[4], text( entry[0], entry[1] )) for entry in parsed.entries ], [
            ('1', 'Preface', 'Why we wrote this.'),
            ('2', 'Mark 1:1-20', 'Mark 1:1-20John appears (see Isa. 40:3; Mal 3:1).1:9-11 BaptismCompare 1:14 and not a heading here.Big Heading1 A note.') ] )
        styles = [ (node[3], text( node[1], node[2] )) for node in parsed.doc.nodes if node[0] == 'para' ]
        self.assertEqual( styles, [ ('p', 'Why we wrote this.'), ('h1', 'Mark 1:1-20'), ('p', 'John appears (see Isa. 40:3; Mal 3:1).'), ('h2', '1:9-11 Baptism'),
                                    ('p', 'Compare 1:14 and not a heading here.'), ('h3', 'Big Heading'), ('note', '1 A note.') ] ) # The footnote marker is left out
        self.assertIn( ('span', 2, 3, 'ital', {}), parsed.doc.nodes ) # ‘wrote’
        anchors = sorted( (kind, passage, text( start, end )) for start, end, kind, passage in parsed.anchors )
        self.assertEqual( anchors, [ ('about', 'MRK 1:1-1:20', text( parsed.entries[1][0], parsed.entries[1][1] )), # The chapter, from its heading
                                     ('about', 'MRK 1:9-1:11', '1:9-11 BaptismCompare 1:14 and not a heading here.Big Heading1 A note.'), # Under the heading, to the next one as high (a lower one doesn't end it)
                                     ('cites', 'ISA 40:3', 'Isa. 40:3; '), ('cites', 'MAL 3:1', 'Mal 3:1).'), ('cites', 'MRK 1:14', '1:14 ') ] )

    def test_gutenberg_and_settings( self ):
        """ Project Gutenberg's boilerplate and page list are left out; its notes (at the end) move to their paragraphs; and the `epub` settings skip, retitle, and keep items whole """
        opf = '''<package><manifest><item id="pg-header" href="h0.xhtml"/><item id="a" href="h1.xhtml"/><item id="b" href="h2.xhtml"/><item id="c" href="h3.xhtml"/>
<item id="ncx" href="toc.ncx"/></manifest><spine><itemref idref="pg-header"/><itemref idref="a"/><itemref idref="b"/><itemref idref="c"/></spine></package>'''
        ncx = '''<ncx><navMap>
<navPoint><navLabel><text>THE EPISTLE OF POLYCARP.</text></navLabel><content src="h1.xhtml#p"/>
  <navPoint><navLabel><text>INTRODUCTORY NOTICE.</text></navLabel><content src="h1.xhtml#i"/></navPoint>
  <navPoint><navLabel><text>THE EPISTLE OF POLYCARP TO THE PHILIPPIANS.[1]</text></navLabel><content src="h1.xhtml#e"/></navPoint></navPoint>
<navPoint><navLabel><text>APPENDIX. THE EPISTLE TO DIOGNETUS.</text></navLabel><content src="h2.xhtml#d"/>
  <navPoint><navLabel><text>Chap. i.—Of idols.</text></navLabel><content src="h2.xhtml#c1"/></navPoint>
  <navPoint><navLabel><text>Chap. ii.—Of Jews.</text></navLabel><content src="h2.xhtml#c2"/></navPoint></navPoint>
<navPoint><navLabel><text>INDEX OF TEXTS.</text></navLabel><content src="h3.xhtml#x"/></navPoint>
</navMap><pageList><pageTarget><navLabel><text>7</text></navLabel><content src="h1.xhtml#e"/></pageTarget></pageList></ncx>'''
        files = { 'h0.xhtml':'<html><body><header class="pg-boilerplate pgheader"><h2>The Project Gutenberg eBook</h2><p>Licence</p></header></body></html>',
                  'h1.xhtml':'''<html><body><h2 id="p">THE EPISTLE OF POLYCARP.</h2><h3 id="i">INTRODUCTORY NOTICE.</h3><p>Polycarp wrote it.</p>
<h3 id="e">THE EPISTLE OF POLYCARP TO THE PHILIPPIANS.<a href="h3.xhtml#f1"><sup>[1]</sup></a></h3><p>Be ye steadfast,<a href="h3.xhtml#f2"><sup>[2]</sup></a> as Paul said.</p></body></html>''',
                  'h2.xhtml':'''<html><body><h2 id="d">APPENDIX. THE EPISTLE TO DIOGNETUS.</h2><h4 id="c1">Chap. i.—Of idols.</h4><p>Idols are nothing.</p>
<h4 id="c2">Chap. ii.—Of Jews.</h4><p>Of sacrifices.</p></body></html>''',
                  'h3.xhtml':'''<html><body><h2 id="x">INDEX OF TEXTS.</h2><p>Phil. i. 5 … 12</p><div class="footnote" id="f1"><p>1. Or, “to the Philippians.”</p></div>
<div class="footnote" id="f2"><p>2. 1 Cor. xv. 58.</p><p>Compare Col. i. 23.</p></div><footer class="pg-boilerplate"><p>THE FULL PROJECT GUTENBERG LICENSE</p></footer></body></html>''' }
        with tempfile.TemporaryDirectory() as folderName:
            path = Path( folderName ) / 'book.epub'
            with zipfile.ZipFile( path, 'w' ) as book:
                for name, content in (('META-INF/container.xml', CONTAINER), ('OEBPS/content.opf', opf), ('OEBPS/toc.ncx', ncx)): book.writestr( name, content )
                for name, content in files.items(): book.writestr( f'OEBPS/{name}', content )
            parsed, contents = epub.parse( str(path), settings={ 'skip':['INDEX OF *'], 'notes':'inline', 'titles':'capitalised', 'whole':['Appendix. The Epistle to Diognetus'] } )
        self.assertNotIn( '7', [ label for _depth, label, _index in contents ] ) # (The page list isn't contents)
        tokens = parsed.doc.tokens
        text = lambda start, end: ''.join( before+word+after for before,word,after,_features in tokens[start:end] )
        self.assertEqual( [ (entry[4], text( entry[0], entry[1] )) for entry in parsed.entries ], [
            ('Introductory Notice', 'THE EPISTLE OF POLYCARP.INTRODUCTORY NOTICE.Polycarp wrote it.'), # (The item it's under is named only where titles repeat)
            ('The Epistle of Polycarp to the Philippians', 'THE EPISTLE OF POLYCARP TO THE PHILIPPIANS.1. Or, “to the Philippians.”Be ye steadfast, as Paul said.2. 1 Cor. xv. 58.Compare Col. i. 23.'),
            ('Appendix. The Epistle to Diognetus', 'APPENDIX. THE EPISTLE TO DIOGNETUS.Chap. i.—Of idols.Idols are nothing.Chap. ii.—Of Jews.Of sacrifices.') ] )
        styles = [ node[3] for node in parsed.doc.nodes if node[0] == 'para' ]
        self.assertEqual( styles, ['h1', 'h3', 'p', 'h1', 'note', 'p', 'note', 'note', 'h1', 'h4', 'p', 'h4', 'p'] ) # (Each note after its paragraph, and Diognetus's chapters as headings)
        self.assertEqual( sorted( passage for _start, _end, _kind, passage in parsed.anchors ), ['CO1 15:58', 'COL 1:23'] )

    def test_wikisource( self ):
        """ Wikisource's licence banner is left out, and its verse numbers have a space after them """
        page = '''<html><body><h2 id="c1">Chapter 1</h2><p><span class="wst-verse"><sup>1</sup></span>There are two ways.
<span class="wst-verse"><sup>2</sup></span>The way of life is this.</p><div class="licenseContainer licenseBanner"><p>This work is in the public domain.</p></div></body></html>'''
        opf = '<package><manifest><item id="a" href="a.xhtml"/><item id="ncx" href="toc.ncx"/></manifest><spine><itemref idref="a"/></spine></package>'
        ncx = '<ncx><navMap><navPoint><navLabel><text>The Didache</text></navLabel><content src="a.xhtml"/></navPoint></navMap></ncx>'
        with tempfile.TemporaryDirectory() as folderName:
            path = Path( folderName ) / 'book.epub'
            with zipfile.ZipFile( path, 'w' ) as book:
                for name, content in (('META-INF/container.xml', CONTAINER), ('OEBPS/content.opf', opf), ('OEBPS/toc.ncx', ncx), ('OEBPS/a.xhtml', page)): book.writestr( name, content )
            parsed, _contents = epub.parse( str(path) )
        tokens = parsed.doc.tokens
        self.assertEqual( ''.join( before+word+after for before,word,after,_features in tokens ), 'Chapter 11 There are two ways. 2 The way of life is this.' )

    def test_wikisource_notes_and_headings( self ):
        """ Wikisource's notes lose their links back, pictures of first letters become letters, and the `headings` and `rename` settings """
        page = '''<html><body><div class="wst-center"><p><span class="smallcaps">Chap. i.</span>—<i>Address.</i></p></div>
<p><span class="dropinitial"><span class="dropinitial-fl">1.</span><span class="dropinitial-initial"><a href="https://en.wikisource.org/wiki/File:Antenicene_T.jpg" class="mw-file-description"/></span></span>O the Emperor,<sup class="mw-ref reference"><a href="#cite_note-1" epub:type="noteref">[1]</a></sup> greeting.</p>
<ol class="mw-references references"><li id="cite_note-1" epub:type="footnote"><span class="mw-cite-backlink"><a href="#cite_ref-1">↑</a></span> <span class="reference-text">Antoninus Pius.</span></li></ol></body></html>'''
        opf = '<package><manifest><item id="a" href="a.xhtml"/><item id="ncx" href="toc.ncx"/></manifest><spine><itemref idref="a"/></spine></package>'
        ncx = '<ncx><navMap><navPoint><navLabel><text>Ante-Nicene Christian Library — The First Apology</text></navLabel><content src="a.xhtml"/></navPoint></navMap></ncx>'
        with tempfile.TemporaryDirectory() as folderName:
            path = Path( folderName ) / 'book.epub'
            with zipfile.ZipFile( path, 'w' ) as book:
                for name, content in (('META-INF/container.xml', CONTAINER), ('OEBPS/content.opf', opf), ('OEBPS/toc.ncx', ncx), ('OEBPS/a.xhtml', page)): book.writestr( name, content )
            parsed, _contents = epub.parse( str(path), settings={'notes':'inline', 'headings':['Chap. *'], 'rename':{'Ante-Nicene Christian Library — The First Apology':'The First Apology'}} )
        doc = parsed.doc
        paragraphs = [ (node[3], ''.join( ''.join( token[:3] ) for token in doc.tokens[node[1]:node[2]] ).strip()) for node in sorted( doc.nodes, key=lambda node: node[1] ) if node[0] == 'para' ]
        self.assertEqual( paragraphs, [('h1', 'Chap. i.—Address.'), ('p', '1. TO the Emperor, greeting.'), ('note', 'Antoninus Pius.')] )
        self.assertEqual( [ entry[4] for entry in parsed.entries ], ['The First Apology'] )

    def test_several_files_and_contents_pages( self ):
        """ A book in two EPUB files; a page that only lists its chapters is left out (and they go under it), as are a ‘Footnotes’ heading over moved notes and a line of dashes """
        def book( folderName:str, name:str, title:str ) -> str:
            pages = { 'c0.xhtml':'<html><body><h2>Contents</h2><ul><li><a href="c1.xhtml">Chapter 1</a></li><li><a href="c2.xhtml">Chapter 2</a></li></ul></body></html>',
                      'c1.xhtml':f'<html><body><p>{title}</p><p>————————</p><p>Chapter I.—The Plan.</p><p>It is my purpose.<sup><a href="#n1" epub:type="noteref">[1]</a></sup></p><h2 id="Footnotes">Footnotes</h2><ol class="references"><li id="n1" epub:type="footnote">Compare 1 Tim. i. 4.</li></ol></body></html>',
                      'c2.xhtml':'<html><body><p>Chapter II.—The Next.</p><p>And so on.</p></body></html>' }
            opf = '<package><manifest>' + ''.join( f'<item id="{name[:2]}" href="{name}"/>' for name in pages ) + '<item id="ncx" href="toc.ncx"/></manifest><spine>' + ''.join( f'<itemref idref="{name[:2]}"/>' for name in pages ) + '</spine></package>'
            ncx = '<ncx><navMap>' + ''.join( f'<navPoint><navLabel><text>{label}</text></navLabel><content src="{name}"/></navPoint>' for label, name in ((title, 'c0.xhtml'), ('Chapter 1', 'c1.xhtml'), ('Chapter 2', 'c2.xhtml')) ) + '</navMap></ncx>'
            path = Path( folderName ) / name
            with zipfile.ZipFile( path, 'w' ) as epubFile:
                for fileName, content in (('META-INF/container.xml', CONTAINER), ('OEBPS/content.opf', opf), ('OEBPS/toc.ncx', ncx)) + tuple( ('OEBPS/' + fileName, page) for fileName, page in pages.items() ): epubFile.writestr( fileName, content )
            return str(path)
        with tempfile.TemporaryDirectory() as folderName:
            paths = [ book( folderName, 'one.epub', 'Book I' ), book( folderName, 'two.epub', 'Book II' ) ]
            parsed, contents = epub.parse( paths, settings={'notes':'inline', 'whole':['Book *'], 'headings':['Chapter *']} )
        doc = parsed.doc
        self.assertEqual( [ entry[4] for entry in parsed.entries ], ['Book I', 'Book II'] )
        self.assertEqual( [ depth for depth, _label, _index in contents ], [1, 2, 2, 1, 2, 2] )
        paragraphs = [ (node[3], ''.join( ''.join( token[:3] ) for token in doc.tokens[node[1]:node[2]] ).strip()) for node in sorted( doc.nodes, key=lambda node: node[1] ) if node[0] == 'para' ]
        self.assertEqual( paragraphs[:6], [('h1', 'Book I'), ('h2', 'Chapter I.—The Plan.'), ('p', 'It is my purpose.'), ('note', 'Compare 1 Tim. i. 4.'), ('h2', 'Chapter II.—The Next.'), ('p', 'And so on.')] )
        self.assertEqual( len(paragraphs), 12 )

    def test_capitalised( self ):
        self.assertEqual( epub.capitalised( 'THE EPISTLE OF IGNATIUS TO THE SMYRNÆANS.' ), 'The Epistle of Ignatius to the Smyrnæans' )
        self.assertEqual( epub.capitalised( 'COMMANDMENT FIRST. On Faith in God.' ), 'Commandment First. On Faith in God' )
        self.assertEqual( epub.capitalised( 'BOOK II. OF THE CITY OF GOD' ), 'Book II. Of the City of God' )


if __name__ == '__main__':
    unittest.main()
