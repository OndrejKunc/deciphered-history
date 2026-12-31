# Did the telegram count the entourage?

12 December 2026 · [Overview](README.md) · [Earlier reading](UPDATE.md) · [Historical sources](SOURCES.md#the-entourage-and-the-return-journey)

The proposed letters **PERSONEN** survive two further tests. The puzzle is where the word begins. In German, *Personen* means “people”. It can also end a longer word such as *Begleitpersonen*, “people accompanying someone”. In the second reading, the same number that might mean “eight” supplies the first part of that word.

## Two readings of the same numbers

The two passages below fit between the proposed *Kronprinz von Sachsen [mit fünf seiner?] Kinder* and *Ruttka* **nach** *Tatra-Füred* **ersuche** `016 546 475`. **Bold** words are visible on the form. Brackets enclose conjectures. Both examples borrow the place and time from the press and supply the inflection of *reis-* editorially.

**A. The party includes eight attendants**

> … **und** [acht Personen Gefolge] [am 9. Juli 1 Uhr 15] **morgens** [Oderberg durchreist via] Ruttka …

The prince travels through Oderberg with five of his children and eight people in his entourage. The local paper mentions *Familie und Gefolge*. The [spa register figures reported in the press](SOURCES.md#event-and-competing-interpretations) suggest a party of fourteen. That leaves eight others after subtracting the prince and five children, if everyone travelled together and the increase reflects only their party.

**B. The sender describes an intention to travel**

> … **und** [Begleitpersonen gedenkt] [am 9. Juli 1 Uhr 15] **morgens** [ab Oderberg zu reisen via] Ruttka …

The prince, with five of his children and accompanying persons, intends to travel from Oderberg via Ruttka. Here *gedenkt* supplies the finite verb and *zu reisen* the infinitive. [Period parallels](SOURCES.md#the-entourage-and-the-return-journey) attest the construction on other occasions. The wording gives no headcount for the entourage.

| Groups | A | B |
|---|---|---|
| `056` | acht | begleit |
| `836 607 679` | person · en · ge | person · en · ge |
| `109` | folge | denkt |
| `899 390` | oder · berg | ab · oderberg |
| `556 193 013` | durch · reis · via | zu · reis · via |

The [two complete example keys](src/entourage.py) each assign a distinct fragment to each of 57 distinct numbers across all 52 positions in 1904 and 28 in 1915. Only five entries change, all singletons. Both examples use the common stem *reis* for the 1915 forms *reist* and *Reise*. The four open words are outside the numerical key. To check for collisions all the way to the end, both examples use the same arbitrary completion *um sofortigen Bericht*. [Other endings fit](UPDATE.md).

**A useful test for another telegram** would be an independently glossed occurrence of `109`. These readings predict *folge* and *denkt* respectively. For `390` they predict *berg* and *Oderberg*. The [annotated transcript](data/reading.tsv) keeps A as a provisional example. The totals remain 30 positions in the main hypothesis, six provisional and 16 open.

## What follows from one G?

In the [1915 comparison](data/comparison.txt), the eleven groups between the two [proposed readings of *und*](src/word_order.py) are

```text
193 855 607 559 765 073 957 679 836 607 779
```

The working gloss is *reist gleichen Tags zurück verdächtige Personen überwachen*. The test also tries *gleichentags*. Each group represents a nonempty fragment within one word, in order, without fillers. Each number keeps its meaning. Different numbers may share a value in this test. The critical transcription is the repeated `607` in positions three and ten of this window. See [the photograph on page 53 and the gloss on page 54](https://www.archives.cz/web/resources/za_opava/poctete_si_ZAO_2025-26.pdf#page=53).

If `679` begins with G, the only G late enough in the gloss is in *verdächtige*. Only three groups follow. If `679` represented just G, those groups would have to be *e · Personen · überwachen*. That would make the second `607` the entire word *Personen*, impossible at its first occurrence. So `679` is GE.

The same repeat prevents the second `607` from starting *überwachen*. Its first occurrence cannot begin with Ü. This leaves `836 607` for *Personen* and `779` for *überwachen*. There are two ways to divide the noun, *Person · en* and *Persone · n*.

| Gloss | All divisions | Divisions with initial G at 679 | Different strings for 836 + 607 without G |
|---|---:|---:|---:|
| *gleichen Tags* | 538 | 32 | 11 |
| *gleichentags* | 845 | 32 | 35 |

The [placement test](src/rotation.py) also tries *Gefolge* anywhere between **und** and **morgens** in 1904. If the word overlaps the shared triple and `607` differs from N, it must start at numeric position 25, on `679`. It can end at positions 26–30. There are also 29 intervals with no overlap, where the triple cannot constrain it. *Geleit* and *Gepäck* work at 25–26 too.

These deductions depend on the exact gloss. Inserting a hypothetical *zu* before *überwachen* in the joined version permits *ge · Personen · zu · überwachen*. The insertion tests sensitivity to a change in wording. It is not a transcription of the crossed-out handwriting.

## Testing the letters without assuming G

In 1904 the three numbers occur in a different order, `836 607 679`. The [second test](src/entourage.py) tries this order against continuous passages of Austrian ministerial records. It leaves both outer edges open, allowing a match inside a word. At each internal group boundary it tries a space and no space. It does not require the surrounding sentence, a numeral, *Gefolge*, the marks on the photograph or an initial G.

The proposed *Sachsen* at groups 10–14 gives `607 = EN` and `904 = S` in both possible divisions. The proposed *Kronprinz* at groups 1–8 likewise yields `909 = N`, `897 = P` and `586 = R`. The table shows what happens when the test rules out a second code for each of those single letters anywhere in the 1915 window. For instance, *p · er · son · en* would need another P at `957`.

| Letters restricted to a single code, given EN | Possible triples | Triples found in the sample |
|---|---:|---:|
| None | 26 | 10 |
| N | 21 | 7 |
| N, S | 20 | 6 |
| N, S, P | 16 | 3 |
| N, S, P, R | 15 | **2** |

The two spellings of *gleichen Tags* yield the same sets. The final row has 186 divisions producing 15 distinct triples. Two triples occur in the sample, at nine places altogether.

| Fragments | Starting a word | Inside a word |
|---|---:|---:|
| person · en · e | 4 | 1 |
| person · en · ge | 2 | 2 |

All six word starts come from the earlier records. All three later matches are compounds, [*Militärpersonen*](https://github.com/oeaw-ministerratsprotokolle/mp-edition-data/blob/4f261cbd0e0651c5c1e9d3bfa1fffaa286a787d6/TEI/MRP-3-0-08-1-19140817-P-0013.xml), [*Zivilpersonen*](https://github.com/oeaw-ministerratsprotokolle/mp-edition-data/blob/4f261cbd0e0651c5c1e9d3bfa1fffaa286a787d6/TEI/MRP-3-0-08-1-19141030-P-0025.xml) and [*Einzelpersonen*](https://github.com/oeaw-ministerratsprotokolle/mp-edition-data/blob/4f261cbd0e0651c5c1e9d3bfa1fffaa286a787d6/TEI/MRP-3-0-08-1-19160405-P-0095.xml). The exact pair *Personen Gefolge* occurs zero times.

**Limits.** This is an exploratory test on a small sample of a different genre. The candidate reading was known beforehand. The choice of four restrictions followed inspection of the data. Relaxing any one brings back alternatives. For example, a second S admits the end of *Millionen* followed by S. Conversely, requiring a word start at `836` gives the same two triples without restricting any letters, but excludes compounds by design. A synthetic example, *Millionen persönlich*, admits *on · en · pers* even with all four restrictions. A larger corpus could change the result. The counts give no probability of a decipherment.

## The police request

The six groups immediately before **morgens** are distinct. If they contain the whole time, neither 1:14 nor 1:15 can be written digit by digit with one fixed code per digit. The digit 1 repeats. Giving the minute a single entry permits either time.

The [police district and railway route](SOURCES.md#the-entourage-and-the-return-journey) overlap beyond Oderberg, including Orlová, Doubrava and the former Karvinná. The station itself lay in Šunychl. The district list alone cannot establish who controlled the station.

The [departure reports](SOURCES.md#the-entourage-and-the-return-journey) place the prince's departure on **29 July** and that of the five children on **2 August**. That gap matters for a rumour that their mother might visit. On 3 August *Budapesti Napló* reported the children's departure. On 6 August the same paper ran a story about Saxon detectives watching the railway, still describing the prince's departure in the future tense. The story was already out of date. The French original and the deployment remain unverified.

The Opava instruction was dated **7 July** and compliance recorded on **9 July**. Nothing in the later story establishes what the Ostrava police were asked to do. **The three groups after *ersuche* remain unresolved.**

## Reproducing the passage counts

Run `python3 verify.py` from the repository root with Python 3.10 or later. This checks both example keys, both spellings of the gloss, the G test and the filtering of the [26 published counts](data/passages.tsv) offline. Each row gives the three fragments followed by the number of matches starting at a word boundary and the number starting inside a word.

To recompute those counts, download [the pinned ÖAW edition](https://github.com/oeaw-ministerratsprotokolle/mp-edition-data/tree/4f261cbd0e0651c5c1e9d3bfa1fffaa286a787d6) and pass its extracted TEI directory. The script prints all nine contexts with document identifiers, checks the normalized text digest and compares the full extract. It also checks the set of matches with a separate regular expression search.

```sh
python3 src/entourage.py /path/to/mp-edition-data/TEI
```

| Years | Files | Files with usable protocol text | Word tokens |
|---|---:|---:|---:|
| 1848–1853 | 94 | 94 | 116,987 |
| 1914–1916 | 120 | 60 | 69,600 |
| Total | 214 | 154 | 186,587 |

The early sample takes every tenth protocol starting with the first of 938 sorted filenames through `MRP-1-3-02-0-18531009-P-0165.xml`. The cutoff came from the first 1,000 directory entries, including other document types. The later sample covers protocol numbers 1–120 of series 3-0-08-1. The script reads protocol paragraphs, excludes notes and headings, lowercases the text and treats punctuation and digits as separators. Matches never cross paragraphs.
