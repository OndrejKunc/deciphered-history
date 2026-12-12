# Can the other dispatches predict these words?

[Proposed reading](DISPATCH.md) · [Calculation](witness.py) · [Run log](verification.txt) · [Input files](inputs)

**Fourth pass, 11 December 2026.** The 25 February letter is no. 131. No. 130 has an interlinear reading. No. 170 is a second coded letter, for which no. 171 supplies a contemporary decipherment. A and B label two transcriptions of the same photographs. In the position table A, B and C instead denote editorial strength.

## What was excluded

The word-division test uses 26 selected alignments from the other letters. No. 131 contributes no proposed plaintext to these equations. Each group consumes at least one letter, repeated numbers must have the same value inside this test, accents and punctuation are removed, and J is treated as I. No maximum length is imposed here. The script checks whether each chosen window occurs in its cited source. The alignment between the two windows is an editorial choice.

There are **360 ways** to divide these control words consistently. These are alternative segmentations of the same data. The windows were selected after reading the target, so the test is retrospective. The controls deliberately cover particular words. A single literal key is known to fail elsewhere, for example on 575 in *évitant*.

| No. 131 | Result shared by all 360 divisions | Residual uncertainty |
|---|---|---|
| 133–136 | 1041 · 1102 · 740 · 454 → S · TI · L · LON | 505 before these is free. The two word lists independently suggest *postillon*. |
| 247–249 | 693 · 977 · 900 → RE · GI · MENT | Requires 977 in B at 248. A has 377. |
| 251–257 | C · ? · I · R or RA · S · SI · IER, ER or R | Only *cuirassier* fits the modern list, no match in the historical one. Singular versus plural remains editorial. |
| 143–148 | DIT · N · AVOIR · RIEN · OU · I | N and I come from the 26 equations. Four whole units come from additional aligned controls below. |

### How the suffix emerges

The same number appears in *rompue* and *l’armistice*. It must begin *rompue* and occur inside *l’armistice*, so it gives R. The end of *remis* must also follow R in *l’armistice*, giving MIS. The start of *ce matin* must end *l’armistice*, giving CE. This leaves TI between MIS and CE. The three groups at the start of *l’armistice* must now be L, A, R.

For LON compare *se rapproche*, *selon* and *prolongation*. The end of *selon* has to be inside *prolongation* and its beginning must start *se rapproche*. Only SE–LON works. The S before TI is constrained by *vinssent* and *s’est*. Exact folios, group indices and the variant membership of every digit appear in the [log](verification.txt). A plus sign means the chosen number occurs among the transcription’s options.

### Deliberately break a premise

- Removing *selon* leaves 27 possible values for 454. It is the only control in this subset tying the end of *selon* to the middle of *prolongation*.
- Switching 821 to 891 in the second *Floret* allows E, LORE, ORE and RE for 693.
- In *imaginé*, replacing 17 by 12 or dropping the 17 = NE anchor allows G, GI and GIN at 977.
- Using the other reading of target 248 breaks the RE–GI–MENT demonstration. The previous occurrence on 208–210 still contains 977.

## Four short checks on the courier

| Target | Independent material |
|---|---|
| 120–123 | 1064 at f971v L12 in *10 heures*, 904 with the gloss *un* at f970v L07, 811 glossed *courrier* at f973r L01, 453 for *Autrichiens* at f971r L08. The adjective is singularized for the target. |
| 131, 137–139 | 302 in no. 130 f884 L01, 264 in f884 L05, 735 at f972r L06 and 56 at f971r L08 support *le … que j’ai fait*. |
| 143–148 | 996 in no. 130 f884 L03 and no. 170 f973r L02. The adjacent 30 and 1048 both have direct glosses at f971v L10. Group 140 between *empêcher* and *faciliter* is aligned to *ou*. The N and J/I follow from the split model. The six target numbers are unambiguous. |
| 149 | The proposal *dire* uses one variant at f969v L02 for *dit* and an inflection change. The short excerpt stops at 148. |

## A new link between interrogation and an official

Positions 140 and 439 both have **814**. Can we recover both words together without entering either of them as a required dictionary word?

Try 657 = GE, an ending suggested by *exige* and a singularized *passage*. Require the first word and its version with an extra R to occur in both word lists, since *fait* may introduce an infinitive. Read 877 as an elided L before the second word, so the next word must begin with a vowel or H. For 911, often *dans*, allow DAN plus at most one letter. These assumptions are restrictive.

| Assumptions | Matches in the intersection |
|---|---|
| 943 at 440, N as in Langres, at most four letters per group | **INTE–RRO–GE / INTE–N–DANT** |
| As above, allowing eight letters | The same pair |
| Drop the vowel or H requirement | Also FORGE / FONDANT |
| Use consensus 963 instead and leave its value free, up to four letters | 22 segmentations involving nine first words |

Only A offers 943. The [line reading](lines.md) retains consensus 963 and the possible split INT–ERRO–GE / INT–EN–DANT. The 943 test is a separate branch. The phrase *fait interroger* supplies the final R grammatically. This makes the interpretation worth testing on the image, without proving either word.

## A new group and two tempting mistakes

**237** is 878. The [A transcription](inputs/n170_reading_A.txt) of f971v L13 records a pencil note read as *a* or *af* under group 14. The number is 878 in A and 878 or 898 in B. Across the line break, 878 796 264 664 fits *a dit qu’ici* in no. 171 f976 L03. The target reads *[a] hier à […] heures […] un régiment…*. An auxiliary is plausible. The exact action is missing. In particular 839 aligns with *pensé* in another passage, weakening the proposed *soir*. The alternative *vu passer* has no secure key.

**426–427.** Under 307 = LE as in *le Rhin* and *le combat*, 53 307 cannot literally encode *personne*. The place or phrase after *de sa* stays open.

**15–18.** With TO–N–…–RE only Tonnerre fits the specified modern French list. But 808 would give TOR under one alternative reading of *tort* and 150 = T. Dropping TO leaves 84 entries under the four-letter limit, including Vannaire. No assignment has been made. At 333–335, a prefix of one to four letters plus OUL yields Lercoul, Risoul, Toul and Vesoul. A modern list excludes many historical names, older spellings and short forms.

## A missing S

For 293–295, choose 844 from A. Eight control alignments admit 4,175 segmentations and ten distinct combinations for 1151, 844, 298 and 1141. The last two numbers are tested as endings of a finite verb and an infinitive, by analogy with *allait* and *détruire*. Insert one letter at any point in the shared stem, searching all 26 letters. Require both forms. Only **construit / construire** survives in the historical lexicon. No literal pair works there. The modern list has the infinitive only. Without 574 = DE, *conduit / conduire* also works in the historical list. This is a proposed repair to the spelling. The cipher text is preserved.

## Repeat the searches

Run the following using [the historical list](https://github.com/dbourdeau/cyphersolver/blob/1f1043b44cc8b5e884761d85e8624d37d9851eda/lang/lexicons/fr.json.gz), [French Hunspell](https://github.com/wooorm/dictionaries/blob/fadba1a77fe04d4a0a0a63d3934fc0cdfee825c2/dictionaries/fr/index.dic) and [the commune list](https://github.com/datagouv/decoupage-administratif/blob/07692a7498b21076ad643554bcd4ae228c36e74d/sources/communes.csv). The scripts check hashes. For the Gazetteer, only TYPECOM=COM rows are counted, using NCC without spaces. The lists are normalized and an S variant is added to entries that do not end in S. Hunspell stems are used without generating all inflections.

```sh
python3 lexical.py --full fr.json.gz index.dic
python3 audit.py --full fr.json.gz index.dic
python3 parallels.py --full fr.json.gz index.dic
python3 witness.py --full fr.json.gz index.dic --communes communes.csv
```

The offline run uses saved search results. The full run repeats the searches and compares their output to that cache. The older evidence notes are available in Czech for [the initial alignment](EVIDENCE.md), [word pairs and the closing groups](PROOF.md) and [time expressions, alternatives and contradictions](ROUND3.md).

## What could change the reading

1. Check 977 versus 377 on f891v L03, 844 versus 644 on f891v L08 and 943 versus 963 on f892 L05. A clear 963 would remove the strongest version of the paired-word argument.
2. Test 505 = PO, 814 = INT or INTE, 430 = ERRO or RRO, 878 = A, and 298 = IT on an additional contemporary pair, such as 128/129 or 136/137, before tuning these assignments. Record failures and uncertainty as well as successes.
3. Compare a surviving draft or independently deciphered copy with this text. A historical parallel can support the setting while leaving the exact words unresolved.
