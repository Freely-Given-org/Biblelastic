# Licences: what each source says

Before the modules are published, a person should check each work's licence at its source and set `licence_verified = true` for it
in `pipeline/sources.toml` (or, for the books from books.freely.giving, in `pipeline/books-freely-giving.toml`, where the survey tool keeps it when it runs again;
and for the models, under `[[model]]` in `sources.toml`). This page gathers what the sources say, as found on 26 November 2026, so that checking is quick.
Every work's was marked as checked on 26 November 2026, except the thesaurus's and the models'.

## The Bibles, notes, dictionaries, and handbooks

| Work | Registry | Where its source says so | What it says | |
| --- | --- | --- | --- | --- |
| OET-RV | CC BY-SA 4.0 | `OpenEnglishTranslation--OET/translatedTexts/ReadersVersion/README.md` and `LICENSE` | ‘Copyright (c) 2010-2026 Robert Hunt’; CC BY-SA 4.0 | Corrected: the registry had ‘Freely-Given.org’ |
| OET-LV | CC BY-SA 4.0 | `…/derivedTexts/auto_edited_*_ESFM/README.md` and `LICENSE` | ‘Copyright © 2010-2026 Robert Hunt (Freely-Given.org)’; CC BY-SA 4.0 | Corrected (as above) |
| The OET word tables (the `OET` layers of the SR-GNT and UHB) | CC BY-SA 4.0 | In the OET-RV's folder (its licence); the VLT README credits the CNTR data, CC BY 4.0 | | Corrected the holder (as above) |
| SR-GNT | CC BY 4.0 | `Forked/CNTR-SR/README.md` and `LICENSE.md` | ‘Copyright © 2022-2023 by Alan Bunning … CC BY 4.0’ | Corrected: the registry had 2022–2024 |
| UHB | CC BY-SA 4.0 | https://git.door43.org/unfoldingWord/hbo_uhb (LICENSE.md; there's no licence in the local copy) | ‘Copyright © 2022 by unfoldingWord’; CC BY-SA 4.0; see the question below | Corrected the year, and added the attribution that its licence asks of a derivative |
| TOSN | CC BY-SA 4.0 | `OET_TyndaleOpenResources/Tyndale Open Study Notes/_README.txt`, `LICENSE` | ‘Copyright (C) 2022 by Tyndale House Publishers’; CC BY-SA 4.0; the attribution wording | Matches |
| TOBD | CC BY-SA 4.0 | `OET_TyndaleOpenResources/TyndaleOpenBibleDictionary/_README.txt`, `LICENSE` | ‘Copyright (C) 2023 by Tyndale House Publishers’; CC BY-SA 4.0; the attribution wording | Matches |
| UBS dictionaries (the `UBS` meanings) | CC BY-SA 4.0 | `/mnt/SSDs/Programming/ExternalPrograms/ubs-open-license/OET_ubs-open-license/UBS_README.md`, `UBS_LICENSE.md`, `LICENSE` | The copyright lines as the registry has them; CC BY-SA 4.0 | Matches |
| UBSH (the handbooks) | CC BY-SA 4.0 | `…/OET_ubs-open-license/flora-fauna-realia/README.md` | Three copyright lines, each with the book it's adapted from | Corrected: the registry gave the original of only the first, and called the third ‘Objects in the Bible’ (it's ‘Human-made Things in the Bible’) |
| ASBRT | CC BY-SA 4.0 | `/srv/Bibles/BibleAquifer/AquiferSpanishBibleReferenceText/README.md` | ‘© 2026 Mission Mutual’; CC BY-SA 4.0; revised from Biblica's Open Nueva Biblia Viva (CC BY-SA 4.0) | Matches; added what was changed |
| RV1909 | Public domain | `…/ReinaValera1909/README.md` | ‘© 1909 Public Domain’; CC0 | Matches |
| AOSN-ES | CC BY-SA 4.0 | `…/AquiferOpenStudyNotes/README.md` (and its BookIntros and Profiles) | ‘© 2026 Mission Mutual’; an adaptation of Tyndale Open Study Notes ‘© 2023 Tyndale House Publishers’; CC BY-SA 4.0 | Corrected: the registry gave the Tyndale notes as 2022; added what was changed |
| AOBD-ES | CC BY-SA 4.0 | `…/AquiferOpenBibleDictionary/README.md` | ‘© 2026 Mission Mutual’; an adaptation of Tyndale Open Bible Dictionary ‘© 2023 Tyndale House Publishers’; CC BY-SA 4.0 | Corrected (the year); added what was changed |
| The Spanish Bibles' alignments | As each Bible | In each Bible's Aquifer repository (whose README gives its licence) | | |
| Thesaurus (English) | CC0 1.0 | Written for Biblelastic (`pipeline/thesaurus/eng.tsv`) | ‘Freely-Given.org’ | Confirmed by you (26 November 2026) |

## More English Bibles (added 26 November 2026)

All are in the public domain, as their sources say, and aren't in the English starter set. Each was checked at its source on 26 November 2026.

| Work | Registry | Where its source says so | What it says |
| --- | --- | --- | --- |
| BSB | Public domain | https://berean.bible/terms.htm (the local copy is `OpenBibleData/copiedBibles/English/Berean.Bible/BSB/bsb_tables.tsv`) | ‘This text of God’s Word has been dedicated to the public domain’ (as quoted in the Jude commentary’s notices; to be checked on the site) |
| KJB-1769 | Public domain | `OpenBibleData/copiedBibles/English/eBible.org/KJB/copr.htm` | Public domain, except that letters patent restrict printing it in the United Kingdom (see the question below) |
| KJB-1611 | Public domain | `OpenBibleData/Bibles/EnglishTranslations/KJB-1611/README.md` | The 1611 text is out of copyright (except, it says, in England); Open Bible Data’s USFM is in the public domain |
| ASV, RV, YLT, Drby, Wbstr, DRA, JPS, Gnva, TNT | Public domain | Each one’s `copr.htm` in `OpenBibleData/copiedBibles/English/eBible.org/` | ‘Public Domain’ |
| WEBBE | Public domain | `…/eBible.org/WEBBE/copr.htm` | Public domain; ‘World English Bible’ is a trademark, which mayn't be used for a changed text (it isn't changed) |
| Wymth | Public domain | `OpenBibleData/Bibles/EnglishTranslations/Weymouth_NT-1903/README.md` | Out of copyright (1903) |
| Wycl | Public domain | `OpenBibleData/copiedBibles/English/eBible.org/Wycliffe/copr.htm` (for the Pentateuch and Gospels); the whole Bible is from the Zefania XML, whose `<rights>` is empty | Public domain (c. 1395) |

Left out: the Bible in Basic English, which eBible.org says is in the public domain only in the United States (it was printed in 1965 without a copyright notice);
and those whose licences need reading first (the LSV, FBV, T4T, and TCNT, all on eBible.org) or that mayn't be passed on (the NET Bible).

Question: the King James Bible (1611 and 1769) is under letters patent in the United Kingdom, which restrict printing it there.
Electronic copies are widely given away (eBible.org, Crosswire), and the registry says so in its copyright notice. Is that enough?

## Public-domain reference works and books (added 27 November 2026)

None is in the English starter set. Each was checked at its source on 27 November 2026.

| Work | Registry | Where its source says so | What it says |
| --- | --- | --- | --- |
| `Easton` Easton's Bible Dictionary (M. G. Easton, third edition, 1897) | Public domain | The SWORD module's `mods.d/easton.conf` (in `build/downloads/crosswire/Easton.zip`, from https://crosswire.org/ftpmirror/pub/sword/packages/rawzip/Easton.zip) | `DistributionLicense=Public Domain`; ‘Public Domain -- Copy Freely’; `TextSource=CCEL` |
| `Nave` Nave's Topical Bible (Orville J. Nave, c. 1896) | Public domain | `mods.d/nave.conf` in `Nave.zip` (as above) | `DistributionLicense=Public Domain`; the text is from https://ccel.org/ccel/n/nave/bible.xml |
| `TSK` Treasury of Scripture Knowledge (c. 1880) | Public domain | `mods.d/tsk.conf` in `TSK.zip` (as above) | `DistributionLicense=Public Domain` |
| `UnspokenSermons` *Unspoken Sermons* (George MacDonald, 1867, 1885, and 1889) | Public domain (Standard Ebooks' edition: CC0 1.0) | The EPUB's `uncopyright.xhtml` (https://standardebooks.org/ebooks/george-macdonald/unspoken-sermons) | Believed to be in the US public domain; Standard Ebooks' own work on it is CC0 1.0. MacDonald died in 1905 |
| `Orthodoxy` *Orthodoxy* (G. K. Chesterton, 1908) | Public domain (Standard Ebooks' edition: CC0 1.0) | The EPUB's `uncopyright.xhtml` (https://standardebooks.org/ebooks/g-k-chesterton/orthodoxy) | As above. Chesterton died in 1936 |

All five were first published before 1931 by authors who died before 1956, so they're in the public domain in the United States and in countries where copyright lasts 70 years after the author's death.
CrossWire's modules are from the Christian Classics Ethereal Library's texts. CCEL claims copyright on its own formatting, but the modules are CrossWire's conversions, and CrossWire only hosts a module
whose text is in the public domain or whose holder has given it permission.

## More books from Standard Ebooks (added 27 November 2026)

Each EPUB's `uncopyright.xhtml` says that the text is believed to be in the United States public domain, and that Standard Ebooks' own work on it is CC0 1.0.
Each was first published (or translated) before 1931, by an author (and translator) who died before 1956. None is in the English starter set. Each was checked at its source on 27 November 2026.

| Work | First published | Author (and translator) | Source |
| --- | --- | --- | --- |
| `ImitationOfChrist` *The Imitation of Christ* | 1877 | Thomas à Kempis (died 1471), William Benham (died 1910) | https://standardebooks.org/ebooks/thomas-a-kempis/the-imitation-of-christ/william-benham |
| `WayToGod` *The Way to God and How to Find It* | 1884 | D. L. Moody (died 1899) | https://standardebooks.org/ebooks/d-l-moody/the-way-to-god-and-how-to-find-it |
| `PracticalMysticism` *Practical Mysticism: A Little Book for Normal People* | 1914 | Evelyn Underhill (died 1941) | https://standardebooks.org/ebooks/evelyn-underhill/practical-mysticism |
| `ArtOfIllustration` *The Art of Illustration* | 1894 | C. H. Spurgeon (died 1892) | https://standardebooks.org/ebooks/c-h-spurgeon/the-art-of-illustration |
| `NewmanVerses` *Verses on Various Occasions* | 1903 | John Henry Newman (died 1890) | https://standardebooks.org/ebooks/john-henry-newman/verses-on-various-occasions |
| `Heretics` *Heretics* | 1905 | G. K. Chesterton (died 1936) | https://standardebooks.org/ebooks/g-k-chesterton/heretics |
| `EverlastingMan` *The Everlasting Man* | 1925 | G. K. Chesterton (died 1936) | https://standardebooks.org/ebooks/g-k-chesterton/the-everlasting-man |
| `WhatsWrongWithTheWorld` *What’s Wrong with the World* | 1910 | G. K. Chesterton (died 1936) | https://standardebooks.org/ebooks/g-k-chesterton/whats-wrong-with-the-world |
| `ManWhoWasThursday` *The Man Who Was Thursday: A Nightmare* | 1908 | G. K. Chesterton (died 1936) | https://standardebooks.org/ebooks/g-k-chesterton/the-man-who-was-thursday |
| `Phantastes` *Phantastes: A Faerie Romance for Men and Women* | 1858 | George MacDonald (died 1905) | https://standardebooks.org/ebooks/george-macdonald/phantastes |
| `Lilith` *Lilith: A Romance* | 1895 | George MacDonald (died 1905) | https://standardebooks.org/ebooks/george-macdonald/lilith |
| `BackOfTheNorthWind` *At the Back of the North Wind* | 1871 | George MacDonald (died 1905) | https://standardebooks.org/ebooks/george-macdonald/at-the-back-of-the-north-wind |
| `PrincessAndTheGoblin` *The Princess and the Goblin* | 1872 | George MacDonald (died 1905) | https://standardebooks.org/ebooks/george-macdonald/the-princess-and-the-goblin |
| `PrincessAndCurdie` *The Princess and Curdie* | 1883 | George MacDonald (died 1905) | https://standardebooks.org/ebooks/george-macdonald/the-princess-and-curdie |
| `DivineComedy` *The Divine Comedy* | 1867 | Dante Alighieri (died 1321), Henry Wadsworth Longfellow (died 1882) | https://standardebooks.org/ebooks/dante-alighieri/the-divine-comedy/henry-wadsworth-longfellow |
| `ParadiseLost` *Paradise Lost* | 1667 | John Milton (died 1674) | https://standardebooks.org/ebooks/john-milton/paradise-lost |
| `BenHur` *Ben-Hur: A Tale of the Christ* | 1880 | Lew Wallace (died 1905) | https://standardebooks.org/ebooks/lew-wallace/ben-hur |

Left out: A. W. Tozer's *The Pursuit of God* (1948: Tozer died in 1963, so it's in copyright in the United Kingdom until 2034), and Archibald Alexander's *A Day at a Time* (1916),
because when its author died isn't known. Augustine's *Confessions*, *Introduction to the Devout Life*, and Hopkins's poems are only on Standard Ebooks' list of wanted books so far.

## More reference works from CrossWire, and a third batch of books (added 27 November 2026)

None is in the English starter set. Each was checked at its source on 27 November 2026. Each was first published (or translated) before 1931,
by an author (and translator) who died before 1956, except where it says otherwise below. The CrossWire modules are in `build/downloads/crosswire/`
(from https://crosswire.org/ftpmirror/pub/sword/packages/rawzip/), and the books in `build/downloads/standardebooks/`.

| Work | Registry | Where its source says so | What it says |
| --- | --- | --- | --- |
| `MHCC` Matthew Henry's Concise Commentary (Matthew Henry, died 1714) | Public domain | `mods.d/mhcc.conf` in `MHCC.zip` | `DistributionLicense=Public Domain`; ‘Public Domain--Copy Freely’; the text matches Moody Press's printing, which shows no copyright; `TextSource=https://ccel.org/ccel/h/henry/mhcc/cache/mhcc.txt` |
| `JFB` Commentary Critical and Explanatory on the Whole Bible (Robert Jamieson, died 1880; A. R. Fausset, died 1910; David Brown, died 1897; 1871) | Public domain | `mods.d/jfb.conf` in `JFB.zip` | `DistributionLicense=Public Domain`; `TextSource=https://ccel.org/ccel/j/jamieson/jfb/cache/jfb.txt` |
| `Torrey` The New Topical Text Book (R. A. Torrey, died 1928; 1897) | Public domain | `mods.d/torrey.conf` in `Torrey.zip` | `DistributionLicense=Public Domain`; from a reprint that has no copyright notice, ‘of the original edition which is out of copyright’ |
| `Smith` Smith's Bible Dictionary (William Smith, died 1893; 1884 edition) | Public domain | `mods.d/smith.conf` in `Smith.zip` | `DistributionLicense=Public Domain`; ‘(1884) Public domain.’ |
| `Hitchcock` Hitchcock's Bible Names (Roswell D. Hitchcock, died 1887; from *Hitchcock's New and Complete Analysis of the Holy Bible*, 1869) | Public domain | `mods.d/hitchcock.conf` in `Hitchcock.zip` | `DistributionLicense=Public Domain`; ‘It is out of copyright’; `TextSource=CCEL` |
| `DonnePoetry` *Poetry* (John Donne, died 1631) | Public domain (Standard Ebooks' edition: CC0 1.0) | The EPUB's `uncopyright.xhtml` (https://standardebooks.org/ebooks/john-donne/poetry) | Believed to be in the US public domain; Standard Ebooks' own work on it is CC0 1.0 |
| `MacDonaldPoetry` *Poetry* (George MacDonald, died 1905) | As above | https://standardebooks.org/ebooks/george-macdonald/poetry | As above |
| `KingdomOfGod` *The Kingdom of God Is Within You* (Leo Tolstoy, died 1910; translated by Leo Wiener, died 1939, in 1905) | As above | https://standardebooks.org/ebooks/leo-tolstoy/the-kingdom-of-god-is-within-you/leo-wiener | As above |
| `TolstoyConfession` *A Confession* (Leo Tolstoy; translated by Aylmer Maude, died 1938, in 1921) | As above | https://standardebooks.org/ebooks/leo-tolstoy/a-confession/aylmer-maude | As above |
| `InnocenceOfFatherBrown`, `WisdomOfFatherBrown`, `IncredulityOfFatherBrown`, `SecretOfFatherBrown` (G. K. Chesterton, died 1936; 1911, 1914, 1926, and 1927) | As above | https://standardebooks.org/ebooks/g-k-chesterton/the-innocence-of-father-brown (and `the-wisdom-of-father-brown`, `the-incredulity-of-father-brown`, `the-secret-of-father-brown`) | As above |
| `ConsolationOfPhilosophy` *The Consolation of Philosophy* (Boethius; translated by H. R. James, died 1931, in 1897) | As above | https://standardebooks.org/ebooks/boethius/the-consolation-of-philosophy/h-r-james | As above (James's dates are from https://viaf.org/viaf/45545240) |
| `BrothersKaramazov` *The Brothers Karamazov* (Fyodor Dostoevsky, died 1881; translated by Constance Garnett, died 1946, in 1912) | As above | https://standardebooks.org/ebooks/fyodor-dostoevsky/the-brothers-karamazov/constance-garnett | As above |
| `QuoVadis` *Quo Vadis* (Henryk Sienkiewicz, died 1916; translated by Jeremiah Curtin, died 1906, in 1896) | As above | https://standardebooks.org/ebooks/henryk-sienkiewicz/quo-vadis/jeremiah-curtin | As above |
| `UncleTomsCabin` *Uncle Tom's Cabin* (Harriet Beecher Stowe, died 1896; 1852) | As above | https://standardebooks.org/ebooks/harriet-beecher-stowe/uncle-toms-cabin | As above |

Two things that were weighed when they were checked: Matthew Henry's *Concise Commentary* is an abridgement whose abridger isn't named (in CrossWire's module, CCEL's text, or Moody Press's printing),
so it rests on CrossWire's and CCEL's word that it's in the public domain; and Smith's dictionary is the 1884 American edition, whose editors the module doesn't name.

Left out again: Augustine's *Confessions* and *On Christian Doctrine*, *Introduction to the Devout Life*, Hopkins's and Milton's shorter poems, *Samson Agonistes*, and Pascal's *Pensées*
have pages on Standard Ebooks, but they're only on its list of wanted books. *The Scandal of Father Brown* (1935) isn't in the US public domain until 2031.

## Still more works from CrossWire, and a fourth batch of books (added 27 November 2026)

None is in the English starter set. Each was checked at its source on 27 November 2026. Each was first published (or translated) before 1931,
by an author (and translator) who died before 1956. The CrossWire modules' settings files (`mods.d/*.conf`) are in the zip files in `build/downloads/crosswire/`.

| Work | Registry | Where its source says so | What it says |
| --- | --- | --- | --- |
| `MorningAndEvening` *Morning and Evening: Daily Readings* (C. H. Spurgeon, died 1892; 1865–1868) | Public domain | `mods.d/sme.conf` in `SME.zip` | `DistributionLicense=Public Domain`; from CCEL, ‘through a generous contribution by Logos Bible Software’ |
| `DailyLight` *Daily Light on the Daily Path* (Jonathan Bagster, died 1872, and his family; c. 1875) | Public domain | `mods.d/daily.conf` in `Daily.zip` | `DistributionLicense=Public Domain`; ‘Public Domain -- Copy Freely’ |
| `Wesley` *Explanatory Notes* (John Wesley, died 1791; 1755 and 1765) | Public domain | `mods.d/wesley.conf` in `Wesley.zip` | `DistributionLicense=Public Domain`; from Sulu Kelley and Bill Brown's electronic edition and CCEL's |
| `Scofield` the Scofield Reference Bible's notes (C. I. Scofield, died 1921; 1917 edition) | Public domain | `mods.d/scofield.conf` in `Scofield.zip` | `DistributionLicense=Public Domain`; `TextSource=https://en.wikisource.org/wiki/Scofield_Reference_Bible_Notes` |
| `Barnes` *Notes on the New Testament* (Albert Barnes, died 1870; 1832–1851) | Public domain | `mods.d/barnes.conf` in `Barnes.zip` | `DistributionLicense=Public Domain` |
| `PNT` *The People's New Testament* (B. W. Johnson, died 1894; 1889–1891) | Public domain | `mods.d/pnt.conf` in `PNT.zip` | `DistributionLicense=Public Domain` |
| `Clarke` *Commentary and Critical Notes* (Adam Clarke, died 1832; 1810–1826) | Public domain | `mods.d/clarke.conf` in `Clarke.zip` | `DistributionLicense=Public Domain`; `TextSource=https://en.wikisource.org/wiki/Commentary_and_critical_notes_on_the_Bible` |
| `Josephus` *The Works of Josephus* (translated by William Whiston, died 1752; 1737) | Public domain | `mods.d/josephus.conf` in `Josephus.zip` | `DistributionLicense=Public Domain`; `TextSource=CCEL` |
| `ChristmasCarol` *A Christmas Carol* (Charles Dickens, died 1870; 1843) | Public domain (Standard Ebooks' edition: CC0 1.0) | The EPUB's `uncopyright.xhtml` (https://standardebooks.org/ebooks/charles-dickens/a-christmas-carol) | Believed to be in the US public domain; Standard Ebooks' own work on it is CC0 1.0 |
| `LesMiserables` *Les Misérables* (Victor Hugo, died 1885; translated by Isabel F. Hapgood, died 1928, in 1888) | As above | https://standardebooks.org/ebooks/victor-hugo/les-miserables/isabel-f-hapgood | As above |
| `CrimeAndPunishment` *Crime and Punishment* (Fyodor Dostoevsky; translated by Constance Garnett, died 1946, in 1914) | As above | https://standardebooks.org/ebooks/fyodor-dostoevsky/crime-and-punishment/constance-garnett | As above |
| `Resurrection` *Resurrection* (Leo Tolstoy; translated by Louise Maude, died 1939, in 1900) | As above | https://standardebooks.org/ebooks/leo-tolstoy/resurrection/louise-maude | As above |
| `MacDonaldShortFiction` *Short Fiction* (George MacDonald, died 1905) | As above | https://standardebooks.org/ebooks/george-macdonald/short-fiction | As above |

Things that were weighed when they were checked: the Scofield notes' 1917 edition had consulting editors as well as Scofield (the last of them to die, Arno C. Gaebelein, died in 1945);
*Daily Light*'s compilers, besides Jonathan Bagster, aren't named; and Spurgeon's module came to CCEL from Logos Bible Software, though the module says it's in the public domain.

Left out: Robertson's *Word Pictures* (CrossWire's module says ‘Copyrighted; Free non-commercial distribution’), the *International Standard Bible Encyclopedia*
(1915, but by many contributors, some of whom may have died after 1956, which would need checking one by one), and, for now, the largest commentaries (Calvin's, Matthew Henry's complete commentary, and Keil and Delitzsch's,
whose translators would need checking). Manzoni's *The Betrothed* is only on Standard Ebooks' list of wanted books.

## General books from CrossWire, and a fifth batch of books (added 28 November 2026)

None is in the English starter set. Each was checked at its source on 28 November 2026. Each was first published (or translated) before 1931,
by an author (and translator) who died before 1956, except where it says otherwise below. The CrossWire modules' settings files (`mods.d/*.conf`) are in the zip files in `build/downloads/crosswire/`.

| Work | Registry | Where its source says so | What it says |
| --- | --- | --- | --- |
| `Holiness` *Holiness* (J. C. Ryle, died 1900; 1877, enlarged 1879) | Public domain | `mods.d/jcrholiness.conf` in `JCRHoliness.zip` | `DistributionLicense=Public Domain`; `TextSource=CCEL` |
| `EdwardsSermons` *Select Sermons* (Jonathan Edwards, died 1758) | Public domain | `mods.d/jesermons.conf` in `JESermons.zip` | `DistributionLicense=Public Domain`; `TextSource=CCEL` |
| `Christologia` *Christologia* (John Owen, died 1683; 1679), with William H. Goold's prefatory note (died 1897; 1850–1853) | Public domain | `mods.d/jochrist.conf` in `JOChrist.zip` | `DistributionLicense=Public Domain`; `TextSource=CCEL`; ‘Archaic words in the text have been automatically modernized’ |
| `CommunionWithGod` *Of Communion with God* (John Owen; 1657), with Goold's notes | Public domain | `mods.d/jocommgod.conf` in `JOCommGod.zip` | As above |
| `GloryOfChrist` *Meditations and Discourses on the Glory of Christ* (John Owen; 1684), with Goold's note | Public domain | `mods.d/joglory.conf` in `JOGlory.zip` | As above |
| `GospelThemes` *Sermons on Gospel Themes* (Charles G. Finney, died 1875; 1876) | Public domain | `mods.d/finney.conf` in `Finney.zip` | `DistributionLicense=Public Domain`; `TextSource=CCEL` |
| `LawAndGospel` *The Proper Distinction Between Law and Gospel* (C. F. W. Walther, died 1887; translated by W. H. T. Dau, died 1944, in 1929) | Public domain | `mods.d/lawgospel.conf` in `LawGospel.zip` | `DistributionLicense=Public Domain`; ‘As the 1929 edition was not copyrighted, it is in the public domain’ |
| `Westminster` The Westminster Confession of Faith (1646) and Shorter and Larger Catechisms (1647), with their proofs (the KJV) | Public domain | `mods.d/westminster.conf` in `Westminster.zip` | `DistributionLicense=Public Domain`; from reformed.org (the Center for Reformed Theology and Apologetics) in 2011 |
| `PracticeOfThePresence` *The Practice of the Presence of God* (Brother Lawrence, died 1691; c. 1692; the translator isn't named) | Public domain | `mods.d/practice.conf` in `Practice.zip` | `DistributionLicense=Public Domain`; John Harris's electronic edition (1994), which he calls ‘this Public Domain edition’ |
| `Enoch` *The Book of Enoch* (translated by R. H. Charles, died 1931; 1913) | Public domain | `mods.d/enoch.conf` in `Enoch.zip` | `DistributionLicense=Public Domain`; from *The Apocrypha and Pseudepigrapha of the Old Testament* (1913), https://archive.org/details/apocryphapseudep02charuoft |
| `Jubilees` *The Book of Jubilees* (translated, with an introduction, by R. H. Charles; 1913) | Public domain | `mods.d/jubilees.conf` in `Jubilees.zip` | `DistributionLicense=Public Domain`; from the same (1913) |
| `VanDykePoetry` *Poetry* (Henry van Dyke, died 1933; 1897–1927) | Public domain (Standard Ebooks' edition: CC0 1.0) | The EPUB's `uncopyright.xhtml` (https://standardebooks.org/ebooks/henry-van-dyke-jr/poetry) | Believed to be in the US public domain; Standard Ebooks' own work on it is CC0 1.0 |

Things that were weighed when they were checked: *The Practice of the Presence of God*'s translator isn't named; the text is from an Epworth Press printing (‘Authentic Edition’) that its transcriber dates
to between 1932 and 1948, though its title (‘The Best Rule of a Holy Life’) is the older translation's, so its unsigned preface is left out; Owen's works are CCEL's automatically modernized texts
(the modernizing isn't creative work, but it isn't Owen's wording either); Walther's and *Holiness*'s modules each had something modern in them, which is left out
(Walther's has twenty sermons whose translations are later: eight are Donald E. Heck's, of 1960, and twelve E. Myers's, for Hope Press, undated, and *Holiness* a foreword that seems to be D. Martyn Lloyd-Jones's, who died in 1981); and Enoch's text was edited by Marjan Šavli
and Barbara Hojkar Šavli in 2023, which, from what it says, was correcting the scan rather than adding to it.

Left out: Calvin's *Institutes* (CCEL's text, which CrossWire's module is, has John Murray's introduction of 1949, and Robert J. Dunzweiler's modern footnotes mixed into the text without markup),
*The Dark Night of the Soul* (CrossWire's text is E. Allison Peers's third revised edition, of 1959), and Spurgeon's *Treasury of David* (which needs more work: CrossWire's module keeps each
psalm's whole commentary at its first verse). *The Mortification of Sin*, *Religious Affections*, *The Pilgrim's Progress*, and the Baptist Confession of 1689 were left out because they're already here,
from books.freely.giving.

## A sixth batch of books from Standard Ebooks (added 28 November 2026)

None is in the English starter set. Each was first published (or translated) before 1931, by an author (and translator) who died before 1956, except where it says otherwise below.

| Work | Registry | Where its source says so | What it says |
| --- | --- | --- | --- |
| `CityOfGod` *The City of God* (Augustine of Hippo, died 430; translated by Marcus Dods, died 1909, George Wilson and J. J. Smith, in 1871) | Public domain (Standard Ebooks' edition: CC0 1.0) | The EPUB's `uncopyright.xhtml` (https://standardebooks.org/ebooks/augustine-of-hippo/the-city-of-god/marcus-dods_george-wilson_j-j-smith) | Believed to be in the US public domain; Standard Ebooks' own work on it is CC0 1.0 |
| `OnTheMakingOfMan` *On the Making of Man* (Gregory of Nyssa, died about 395; translated by William Moore and Henry Austin Wilson, died 1927, in 1893) | Public domain (Standard Ebooks' edition: CC0 1.0) | The EPUB's `uncopyright.xhtml` (https://standardebooks.org/ebooks/gregory-of-nyssa/on-the-making-of-man/william-moore_henry-austin-wilson) | Believed to be in the US public domain; Standard Ebooks' own work on it is CC0 1.0 |
| `OlneyHymns` *Olney Hymns* (John Newton, died 1807, and William Cowper, died 1800; 1779) | Public domain (Standard Ebooks' edition: CC0 1.0) | The EPUB's `uncopyright.xhtml` (https://standardebooks.org/ebooks/john-newton_william-cowper/olney-hymns) | Believed to be in the US public domain; Standard Ebooks' own work on it is CC0 1.0 |
| `ThePearl` *The Pearl* (anonymous, late 14th century; translated by Sophie Jewett, died 1909, in 1908) | Public domain (Standard Ebooks' edition: CC0 1.0) | The EPUB's `uncopyright.xhtml` (https://standardebooks.org/ebooks/anonymous/the-pearl/sophie-jewett) | Believed to be in the US public domain; Standard Ebooks' own work on it is CC0 1.0 |
| `WheatleyPoems` *Poems on Various Subjects, Religious and Moral* (Phillis Wheatley, died 1784; 1773) | Public domain (Standard Ebooks' edition: CC0 1.0) | The EPUB's `uncopyright.xhtml` (https://standardebooks.org/ebooks/phillis-wheatley/poems-on-various-subjects-religious-and-moral) | Believed to be in the US public domain; Standard Ebooks' own work on it is CC0 1.0 |
| `WarAndChristianity` *An Inquiry Into the Accordancy of War with the Principles of Christianity* (Jonathan Dymond, died 1828; 1823) | Public domain (Standard Ebooks' edition: CC0 1.0) | The EPUB's `uncopyright.xhtml` (https://standardebooks.org/ebooks/jonathan-dymond/an-inquiry-into-the-accordancy-of-war-with-the-principles-of-christianity) | Believed to be in the US public domain; Standard Ebooks' own work on it is CC0 1.0 |
| `Hypatia` *Hypatia* (Charles Kingsley, died 1875; 1853) | Public domain (Standard Ebooks' edition: CC0 1.0) | The EPUB's `uncopyright.xhtml` (https://standardebooks.org/ebooks/charles-kingsley/hypatia) | Believed to be in the US public domain; Standard Ebooks' own work on it is CC0 1.0 |
| `WithinAndWithout` *Within and Without* (George MacDonald, died 1905; 1855) | Public domain (Standard Ebooks' edition: CC0 1.0) | The EPUB's `uncopyright.xhtml` (https://standardebooks.org/ebooks/george-macdonald/within-and-without) | Believed to be in the US public domain; Standard Ebooks' own work on it is CC0 1.0 |
| `ThePortent` *The Portent* (George MacDonald; 1864) | Public domain (Standard Ebooks' edition: CC0 1.0) | The EPUB's `uncopyright.xhtml` (https://standardebooks.org/ebooks/george-macdonald/the-portent) | Believed to be in the US public domain; Standard Ebooks' own work on it is CC0 1.0 |
| `IfIHadAFather` *If I Had a Father* (George MacDonald; 1882) | Public domain (Standard Ebooks' edition: CC0 1.0) | The EPUB's `uncopyright.xhtml` (https://standardebooks.org/ebooks/george-macdonald/if-i-had-a-father) | Believed to be in the US public domain; Standard Ebooks' own work on it is CC0 1.0 |
| `HouseOfRimmon` *The House of Rimmon* (Henry van Dyke, died 1933; 1908) | Public domain (Standard Ebooks' edition: CC0 1.0) | The EPUB's `uncopyright.xhtml` (https://standardebooks.org/ebooks/henry-van-dyke-jr/the-house-of-rimmon) | Believed to be in the US public domain; Standard Ebooks' own work on it is CC0 1.0 |
| `VarietiesOfReligiousExperience` *The Varieties of Religious Experience* (William James, died 1910; 1902) | Public domain (Standard Ebooks' edition: CC0 1.0) | The EPUB's `uncopyright.xhtml` (https://standardebooks.org/ebooks/william-james/the-varieties-of-religious-experience) | Believed to be in the US public domain; Standard Ebooks' own work on it is CC0 1.0 |
| `JesusTheSonOfMan` *Jesus the Son of Man* (Kahlil Gibran, died 1931; 1928) | Public domain (Standard Ebooks' edition: CC0 1.0) | The EPUB's `uncopyright.xhtml` (https://standardebooks.org/ebooks/kahlil-gibran/jesus-the-son-of-man) | Believed to be in the US public domain; Standard Ebooks' own work on it is CC0 1.0 |

Things to weigh when they're checked: three translators' death dates couldn't be found. George Wilson (of Glenluce) and J. J. Smith translated
seven of *The City of God*'s twenty-two books in 1871, and William Moore (‘Rector of Appleton, late Fellow of Magdalen College, Oxford’) translated *On the Making of Man* with Wilson in 1893.
To be in copyright anywhere that counts life plus 70 years, each would have had to live past 1956, 85 years or more after their translations were published, which is very unlikely.
Two of the books aren't Christian writing as such: William James writes about religious experience as a psychologist, and Kahlil Gibran's portraits of Jesus, told by people who knew him, aren't orthodox.
Standard Ebooks gives *The Portent* as published in 1894 (its later edition); it was first published as a book in 1864.

Left out: Hilaire Belloc's *The Path to Rome* (its text is one continuous chapter, with no structure to divide it into entries), and *Barlaam and Ioasaph* (its Loeb translation's co-translator,
Harold Mattingly, died in 1964). Augustine's *Confessions* and *On Christian Doctrine*, Calvin's *Institutes*, *Introduction to the Devout Life*, Pascal's *Pensées* and *Provincial Letters*,
Hopkins's poems, and Benson's *Lord of the World* are still only on Standard Ebooks' wanted list.

## A seventh batch of books from Standard Ebooks (added 28 November 2026)

None is in the English starter set. Each was first published (or translated) before 1931, by an author (and translator) who died before 1956, except where it says otherwise below.

| Work | Registry | Where its source says so | What it says |
| --- | --- | --- | --- |
| `Festus` *Festus* (Philip James Bailey, died 1902; 1839) | Public domain (Standard Ebooks' edition: CC0 1.0) | The EPUB's `uncopyright.xhtml` (https://standardebooks.org/ebooks/philip-james-bailey/festus) | Believed to be in the US public domain; Standard Ebooks' own work on it is CC0 1.0 |
| `Necromancers` *The Necromancers* (Robert Hugh Benson, died 1914; 1909) | Public domain (Standard Ebooks' edition: CC0 1.0) | The EPUB's `uncopyright.xhtml` (https://standardebooks.org/ebooks/robert-hugh-benson/the-necromancers) | Believed to be in the US public domain; Standard Ebooks' own work on it is CC0 1.0 |
| `WaterBabies` *The Water-Babies* (Charles Kingsley, died 1875; 1863) | Public domain (Standard Ebooks' edition: CC0 1.0) | The EPUB's `uncopyright.xhtml` (https://standardebooks.org/ebooks/charles-kingsley/the-water-babies) | Believed to be in the US public domain; Standard Ebooks' own work on it is CC0 1.0 |
| `HarperPoetry` *Poetry* (Frances Ellen Watkins Harper, died 1911; 1853–1901) | Public domain (Standard Ebooks' edition: CC0 1.0) | The EPUB's `uncopyright.xhtml` (https://standardebooks.org/ebooks/frances-ellen-watkins-harper/poetry) | Believed to be in the US public domain; Standard Ebooks' own work on it is CC0 1.0 |
| `JohnsonPoetry` *Poetry* (James Weldon Johnson, died 1938; 1899–1927) | Public domain (Standard Ebooks' edition: CC0 1.0) | The EPUB's `uncopyright.xhtml` (https://standardebooks.org/ebooks/james-weldon-johnson/poetry) | Believed to be in the US public domain; Standard Ebooks' own work on it is CC0 1.0 |
| `JoanOfArc` *Personal Recollections of Joan of Arc* (Mark Twain, died 1910; 1896) | Public domain (Standard Ebooks' edition: CC0 1.0) | The EPUB's `uncopyright.xhtml` (https://standardebooks.org/ebooks/mark-twain/personal-recollections-of-joan-of-arc) | Believed to be in the US public domain; Standard Ebooks' own work on it is CC0 1.0 |
| `TheIdiot` *The Idiot* (Fyodor Dostoevsky, died 1881; translated by Eva M. Martin, died 1940 (see below), in 1914) | Public domain (Standard Ebooks' edition: CC0 1.0) | The EPUB's `uncopyright.xhtml` (https://standardebooks.org/ebooks/fyodor-dostoevsky/the-idiot/eva-m-martin) | Believed to be in the US public domain; Standard Ebooks' own work on it is CC0 1.0 |
| `PowerOfDarkness` *The Power of Darkness* (Leo Tolstoy, died 1910; translated by Louise Maude, died 1939, and Aylmer Maude, died 1938, in 1919) | Public domain (Standard Ebooks' edition: CC0 1.0) | The EPUB's `uncopyright.xhtml` (https://standardebooks.org/ebooks/leo-tolstoy/the-power-of-darkness/louise-maude_aylmer-maude) | Believed to be in the US public domain; Standard Ebooks' own work on it is CC0 1.0 |
| `FaerieQueene` *The Faerie Queene* (Edmund Spenser, died 1599; 1590–1596) | Public domain (Standard Ebooks' edition: CC0 1.0) | The EPUB's `uncopyright.xhtml` (https://standardebooks.org/ebooks/edmund-spenser/the-faerie-queene) | Believed to be in the US public domain; Standard Ebooks' own work on it is CC0 1.0 |
| `SaintJoan` *Saint Joan* (George Bernard Shaw, died 1950; 1923) | Public domain (Standard Ebooks' edition: CC0 1.0) | The EPUB's `uncopyright.xhtml` (https://standardebooks.org/ebooks/george-bernard-shaw/saint-joan) | Believed to be in the US public domain; Standard Ebooks' own work on it is CC0 1.0 |
| `Manalive` *Manalive* (G. K. Chesterton, died 1936; 1912) | Public domain (Standard Ebooks' edition: CC0 1.0) | The EPUB's `uncopyright.xhtml` (https://standardebooks.org/ebooks/g-k-chesterton/manalive) | Believed to be in the US public domain; Standard Ebooks' own work on it is CC0 1.0 |
| `ScarletLetter` *The Scarlet Letter* (Nathaniel Hawthorne, died 1864; 1850) | Public domain (Standard Ebooks' edition: CC0 1.0) | The EPUB's `uncopyright.xhtml` (https://standardebooks.org/ebooks/nathaniel-hawthorne/the-scarlet-letter) | Believed to be in the US public domain; Standard Ebooks' own work on it is CC0 1.0 |

Things to weigh when they're checked: Eva M. Martin's dates (1883–1940) are from a single source (a blog post on the novel's English translations: https://www.goodreads.com/author_blog_posts/8422851-the-idiot-1-lost-and-found-in-translation),
and nothing else about her life was found. Project Gutenberg's note on the same text says it may be a revision of Frederick Whishaw's translation of 1887.
Shaw died in 1950, so *Saint Joan* is in the public domain in countries that count life plus 70 years only since 2021. Several of the books are literature rather than Christian writing:
*The Idiot*, *The Scarlet Letter*, and *Manalive* are here (like *Crime and Punishment* and *Les Misérables*) for how they deal with sin, grace, and goodness, and Shaw's play (with its long preface) is a sceptic's view of a saint.

Left out: Selma Lagerlöf's *Short Fiction*, which has her *Christ Legends*, because some of its stories are Pauline Bancroft Flach's translations, and she died in 1966 (https://runeberg.org/authors/flachpau.html);
Tolstoy's *Short Fiction* (with ‘What Men Live By’ and ‘Master and Man’), because some of its stories are Rochelle S. Townsend's translations, and she died in 1970
(https://www.patrickmileswriter.co.uk/calderonia/wp-content/uploads/2019/07/TownsendarticleEWR.pdf); and Gibran's *The Prophet*, which isn't Christian writing.
Bede's *Ecclesiastical History*, *Everyman*, *The Second Shepherds' Play*, Milton's shorter poems, and Hall Caine's *The Eternal City* are only on Standard Ebooks' wanted list, as are
Augustine's *Confessions* and *On Christian Doctrine*, Calvin's *Institutes*, *Introduction to the Devout Life*, Hopkins's poems, and Benson's *Lord of the World*.

## Commentaries on the verses of the Bible from CrossWire (added 28 November 2026)

None is in the English starter set. Each was first published (or translated) before 1931, by an author (and translator) who died before 1956, except where it says otherwise below.
The modules' settings files (`mods.d/*.conf`) are in the zip files in `build/downloads/crosswire/` (from https://crosswire.org/ftpmirror/pub/sword/packages/rawzip/).

| Work | Registry | Where its source says so | What it says |
| --- | --- | --- | --- |
| `MHC` *An Exposition of the Old and New Testaments* (Matthew Henry, died 1714; 1706–1721, finished from his notes, Romans to Revelation, by other ministers after his death) | Public domain | `mods.d/mhc.conf` in `MHC.zip` | `DistributionLicense=Public Domain`; ‘Public Domain--Copy Freely’; from CCEL, which had its text from Logos Research |
| `KeilDelitzsch` *Biblical Commentary on the Old Testament* (Carl Friedrich Keil, died 1888, and Franz Delitzsch, died 1890; 1861–1875; translated for T. & T. Clark's Foreign Theological Library, 1864–1891, by James Martin, died 1891, and others) | Public domain | `mods.d/kd.conf` in `KD.zip` | `DistributionLicense=Public Domain`; `TextSource=https://en.wikisource.org/wiki/Biblical_commentary_the_Old_Testament` |
| `TreasuryOfDavid` *The Treasury of David* (C. H. Spurgeon, died 1892; 1869–1885) | Public domain | `mods.d/tdavid.conf` in `TDavid.zip` | `DistributionLicense=Public Domain`; ‘It is now in the public domain’; `TextSource=http://archive.spurgeon.org/treasury/` |
| `CatenaAurea` *Catena Aurea* on the Gospels (Thomas Aquinas, died 1274; translated under John Henry Newman's editorship, died 1890, 1841–1845) | Public domain | `mods.d/catena.conf` in `Catena.zip` | `DistributionLicense=Public Domain`; ‘Compiled from various public domain sources, checked against scans of the original publication’ (by Tom Lemmens) |
| `Burkitt` *Expository Notes, with Practical Observations, on the New Testament* (William Burkitt, died 1703; 1700–1703) | Public domain | `mods.d/burkitt.conf` in `Burkitt.zip` | `DistributionLicense=Public Domain` |
| `GenevaNotes` The notes of the Geneva Bible (1560–1599) | Public domain | `mods.d/geneva.conf` in `Geneva.zip` | No licence is given (the module is from 2001); the notes are over 400 years old |
| `Calvin` *Commentaries* (John Calvin, died 1564; 1540–1564; translated for the Calvin Translation Society, 1843–1855, by John King (Genesis) and others) | Public domain | `mods.d/calvincommentaries.conf` in `CalvinCommentaries.zip` | `DistributionLicense=Public Domain`; from CCEL, converted by Luke Plant |
| `Lightfoot` *Horae Hebraicae et Talmudicae* (John Lightfoot, died 1675; in Latin, 1658–1674), in the English of Robert Gandell's edition (died 1887; Oxford, 1859) | Public domain | `mods.d/lightfoot.conf` in `Lightfoot.zip` | `DistributionLicense=Public Domain`; from philologos.org |
| `Abbott` The notes of the *Illustrated New Testament* (John S. C. Abbott, died 1877, and Jacob Abbott, died 1879; 1878) | Public domain | `mods.d/abbott.conf` in `Abbott.zip` | `DistributionLicense=Public Domain`; ‘Electronic edition by Ernie Stefanik’ |

Things to weigh when they're checked: Keil and Delitzsch's translators besides James Martin aren't named in the module or in the catalogue records found, but the last of the translations
was published in 1891, so to be in copyright anywhere that counts life plus 70 years, a translator would have had to live past 1956, 65 years or more later, which is very unlikely
(and Wikisource, the module's source, takes it as public domain). Thirteen of its Greek words are in an old font's encoding (‘aÏrxiereuÃj’), as in Wikisource's text.
The *Catena Aurea*'s translators (besides Newman, its editor) aren't named either, but the translation was published by 1845. Wikisource's text of Keil and Delitzsch, Tom Lemmens's of the *Catena*,
and Ernie Stefanik's of Abbott's are transcriptions, which aren't creative work of their own. The Geneva Bible's notes are by several hands (Laurence Tomson's New Testament notes of 1576,
and Franciscus Junius's on Revelation, were in the editions from 1599), all long dead. The module has no notes on Judges, Jonah, or Philemon, and *Treasury of David*'s has no exposition of Psalm 119:1.
Calvin's translators besides John King aren't named in the module, but the Calvin Translation Society's volumes were all published by 1855, so the same holds for them, by a wider margin.
The module has only the first passage of each psalm, and of each chapter of Zechariah, Malachi, 1 and 2 Timothy, and Titus, and nothing on Isaiah 49–66: what it has is about 6.7 million words
(see [IntermediateFormat.md](IntermediateFormat.md)). CCEL's line on Genesis's title page (‘CHRISTIAN CLASSICS ETHEREAL LIBRARY GRAND RAPIDS, MI’) is left out.

Left out: Luther's commentary (some of its translations are from the Holman edition's volumes of 1932 and 1933, which aren't in the US public domain yet);
the Family Bible Notes (whose authors and source aren't given); *The Fourfold Gospel* and Darby's notes (their RawCom modules, in GBF markup, can't be read yet); and Robertson's *Word Pictures*
and the King Comments (copyrighted).

## The apostolic fathers (added 27 December 2026)

Neither is in the English starter set. Each was checked at its source on 27 December 2026.

| Work | Registry | Where its source says so | What it says |
| --- | --- | --- | --- |
| `ApostolicFathers` *The Writings of the Apostolic Fathers* (*Ante-Nicene Christian Library*, volume 1; Edinburgh: T. & T. Clark, 1870), translated by Alexander Roberts (died 1901), James Donaldson (died 1915) and Frederick Crombie (died 1889) | Public domain | Project Gutenberg's page for eBook 77576 (https://www.gutenberg.org/ebooks/77576) | ‘Public domain in the USA’; produced by David King and the Online Proofreading Team at www.pgdp.net from the Internet Archive's scans (released 30 December 2025) |
| `Didache` *The Didache, or Teaching of the Apostles*, translated by J. B. Lightfoot (died 1889) in *The Apostolic Fathers* (edited by J. R. Harmer, died 1944; 1891) | Public domain | Wikisource's page (https://en.wikisource.org/wiki/Didache_(Lightfoot_translation)) | `{{PD-old-100}}`: ‘published before January 1, 1931, and is in the public domain worldwide because the author died at least 100 years ago’ |

Things to weigh when they're checked: every translator died over 70 years ago, so both are in the public domain everywhere, not only in the US.
Project Gutenberg's licence (with its trademark) goes with its own files; its terms say that once the licence and all references to Project Gutenberg are taken away,
the text can be used for anything. The module has neither its header nor its licence, and its copyright line credits the transcribers (David King and Distributed Proofreaders)
rather than Project Gutenberg. The registry's `source` is still Project Gutenberg's page, as a record of where it came from: it isn't in the module, but the website's *Books* page links the book's title to it.
Wikisource's export says that its e-books may be used under CC BY-SA 4.0 or the GFDL, but that's for Wikisource's own work on them: the text is Lightfoot's, which is in the public domain,
and the page's transcription isn't creative work. That page isn't checked against a scan on Wikisource; its translation is the one in Lightfoot and Harmer's book.

Not used: CCEL's text of Lightfoot and Harmer's whole book (CCEL refuses scripts, and claims copyright on its formatting), Gutenberg's Didache (eBook 42053, Hitchcock and Brown's of 1884,
an older transcription with the printed book's line numbers and broken words), and CrossWire's `Didache` module (it's the Greek text, from Kirsopp Lake's edition, with Strong's numbers).

## Justin Martyr and Irenaeus (added 28 December 2026)

None is in the English starter set. Each was checked at its source on 28 December 2026.

| Work | Registry | Where its source says so | What it says |
| --- | --- | --- | --- |
| `JustinFirstApology` *The First Apology of Justin Martyr*, translated by Marcus Dods in *The Writings of Justin Martyr and Athenagoras* (*Ante-Nicene Christian Library*, volume 2; Edinburgh: T. & T. Clark, 1867) | Public domain | Wikisource's page (https://en.wikisource.org/wiki/Ante-Nicene_Christian_Library/The_First_Apology_of_Justin_Martyr) | `{{translation license\|original={{PD-old-100}}\|translation={{PD-old-100}}}}`: the original and the translation are each ‘in the public domain worldwide because the author died at least 100 years ago’ |
| `JustinTrypho` *Dialogue with Trypho*, translated by George Reith in the same volume | Public domain | Wikisource's page (https://en.wikisource.org/wiki/Ante-Nicene_Christian_Library/Dialogue_with_Trypho) | The same tags |
| `AgainstHeresies` *Against Heresies*, translated by Alexander Roberts and W. H. Rambaut in *The Writings of Irenæus* (*Ante-Nicene Christian Library*, volumes 5 and 9; 1868–1869) | Public domain | Wikisource's page (https://en.wikisource.org/wiki/Ante-Nicene_Christian_Library/Against_Heresies_(Iren%C3%A6us)) | Its pages have no tag of their own; the series' page (https://en.wikisource.org/wiki/Ante-Nicene_Christian_Library) and Rambaut's author page have `{{PD-old}}` |

Things weighed when they were checked: the translations were published over 150 years ago by translators who were working then, so they're in the public domain everywhere, as the Apostolic Fathers' are.
As with the Didache, Wikisource's CC BY-SA 4.0 (or GFDL) notice in its exports is for its own work, not the text. Unlike the Didache, these pages are transcribed from scans of the printed volumes,
and every page used is proofread (most are validated by a second person).

Not used: the American edition (*Ante-Nicene Fathers*, volume 1, edited by A. Cleveland Coxe, 1885), which is also on Wikisource, because it adds Coxe's notes and
isn't transcribed from scans there; the first edition matches the Apostolic Fathers' translation, which is from the same series.

## Athanasius and Eusebius (added 28 December 2026)

Neither is in the English starter set. Each was checked at its source on 28 December 2026.

| Work | Registry | Where its source says so | What it says |
| --- | --- | --- | --- |
| `AthanasiusIncarnation` *On the Incarnation of the Word*, translated by Archibald Robertson in *St. Athanasius: Select Works and Letters* (*Nicene and Post-Nicene Fathers*, Series II, volume 4; 1892) | Public domain | Wikisource's page (https://en.wikisource.org/wiki/Nicene_and_Post-Nicene_Fathers:_Series_II/Volume_IV/Incarnation_of_the_Word/On_the_Incarnation_of_the_Word), and the volume's page | The volume's page has `{{PD/US\|1915}}`; the series' page has `{{PD-US}}` |
| `EusebiusChurchHistory` *The Church History*, translated by Arthur Cushman McGiffert in *Eusebius: Church History, Life of Constantine the Great, and Oration in Praise of Constantine* (*Nicene and Post-Nicene Fathers*, Series II, volume 1; 1890) | Public domain | Wikisource's page (https://en.wikisource.org/wiki/Nicene_and_Post-Nicene_Fathers:_Series_II/Volume_I/Church_History_of_Eusebius), and the volume's page | The same |

Things weighed when they were checked: both were published in the US over 130 years ago, so they're in the public domain there. Elsewhere it depends on when the translators died:
McGiffert and Robertson both died in the early 1930s, over 70 years ago (Wikisource's `{{PD/US|1915}}` gives 1915 as the year the last author died, which doesn't fit them).
As with the other Wikisource texts, its CC BY-SA 4.0 (or GFDL) notice in its exports is for its own work, not the text.
These pages aren't transcribed from scans on Wikisource (their text came from an earlier electronic edition), so they're less certain to match the printed books than the *Ante-Nicene Christian Library*'s.

Not used: McGiffert's prolegomena (over 70 pages on Eusebius's life and writings, at the start of the volume), and Robertson's introduction to the *Incarnation*.
Wikisource's other translation of Eusebius (Crusè's, *The Ecclesiastical History of Eusebius Pamphilus*) has only its first book.

## Augustine and Chrysostom (added 28 December 2026)

None is in the English starter set. Each was checked at its source on 28 December 2026.

| Work | Registry | Where its source says so | What it says |
| --- | --- | --- | --- |
| `AugustineConfessions` *The Confessions of St. Augustine*, translated by E. B. Pusey (died 1882; 1838) | Public domain | Project Gutenberg's page for eBook 3296 (https://www.gutenberg.org/ebooks/3296) | ‘Public domain in the USA’; credits Robert S. Munday (released 1 June 2002) |
| The ten `Chrysostom…` editions: his homilies on Matthew, John, Acts, Romans, 1 and 2 Corinthians, Galatians and Ephesians, Philippians to Thessalonians, Timothy to Philemon, and Hebrews (*Nicene and Post-Nicene Fathers*, Series I, volumes 10–14, 1886–1890: the Oxford *Library of the Fathers* translations, revised by M. B. Riddle, Philip Schaff, George B. Stevens, Talbot W. Chambers, Gross Alexander, John A. Broadus and Frederic Gardiner) | Public domain | Wikisource's pages for each set (e.g., https://en.wikisource.org/wiki/Nicene_and_Post-Nicene_Fathers:_Series_I/Volume_X/The_Homilies_of_St._John_Chrysostom; the registry's `source` for each) | Check each volume's page for its tag |

Things to weigh when they're checked: Pusey died in 1882, so his translation is in the public domain everywhere; Project Gutenberg's licence goes with its own files, as for the Apostolic Fathers, and the module has neither its header nor its licence.
The Chrysostom volumes were published in the US between 1886 and 1890, and the American revisers all died long ago (Schaff in 1893, Broadus in 1895), but check the latest of them.
As with the other Wikisource texts, its CC BY-SA 4.0 (or GFDL) notice in its exports is for its own work, not the text, and these pages aren't transcribed from scans there.

Not used: Gutenberg's other *Confessions* (eBook 77585, a Haldeman-Julius edition of Pusey's that may be abridged), and the editors' prefaces and introductions.
Wikisource lacks four of the homilies on Matthew (87–90), the last on John (88), and the fourth on First Corinthians.

## The books (62)

Every book's page on books.freely.giving gives CC0 (that's how the survey chose them; the five in `sources.toml` were checked by hand when they were added),
and every book's own notice, which is its `copyright` in the registry, dedicates it to the public domain (CC0, ‘public domain’, or ‘waived all copyright’).
Where a book quotes Bibles, its notice says which: most quote the BSB or the Reina-Valera 1909, which are public domain.

Three quote copyrighted translations by their publishers' permission: *The Mark of a True Disciple* and *Jude: A Theological Commentary* (CSB, ESV, NET, LEB, LSB, NLT, NASB)
and *The Dorean Principle* (ESV, NASB). Their notices are kept with them (‘Used by permission. All rights reserved.’), so those quotations are covered by
the publishers' own terms for quoting, not by CC0. See the question below.

## The models

| Model | Licence | Where | Copyright line used |
| --- | --- | --- | --- |
| bge-small-en-v1.5 | MIT | Its model card (`license: mit`); the code's LICENSE (https://github.com/FlagOpen/FlagEmbedding) | ‘Copyright (c) 2022 staoxiao’ |
| multilingual-e5-small | MIT | Its model card (`license: mit`); the code's LICENSE (https://github.com/microsoft/unilm) | ‘Copyright (c) Microsoft Corporation’ |

MIT requires its notice to go with every copy, so each model module now has the licence's full text (`module.licence_text`).
The model cards don't give a copyright line of their own, so the one from the code's repository is used.

## Questions, and what was decided

1. **The unfoldingWord® trademark.** *Decided (26 November 2026): the title stays ‘unfoldingWord® Hebrew Bible’.* The UHB's licence says that a modified copy
    mustn't use the unfoldingWord® name, but the words of the UHB are unchanged in its modules: they're only in another format, and the word tables, transliterations,
    and meanings that go with them are in modules of their own. Its attribution still says what was changed.
1. **Quoted copyrighted Bibles.** *Decided (26 November 2026): included.* The two Pritchard books and *The Dorean Principle* are passed on as their authors published them,
    with their notices, so their quotations stay under the publishers' terms for quoting.
1. **The thesaurus.** *Decided (26 November 2026): CC0, by Freely-Given.org.* It was written for Biblelastic (by Claude, in the session that added topic search),
    and copies nothing from elsewhere: it names entries' titles, but has none of their text.
1. **The OET's request** (its README): that the OET-RV or OET-LV used alone shouldn't be called the *Open English Translation*.
    *Decided (26 November 2026): fine as it is.* The app offers both together, and shows the Readers' Version alone at first, by its own name.
