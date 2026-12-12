# A partial decipherment of a coded letter to Napoleon, 1814

On 25 February 1814, Armand de Caulaincourt wrote to Napoleon from the peace talks at Châtillon-sur-Seine. His letter begins in French. Midway through a line, the words stop. The next **465 groups of numbers** fill the body of the dispatch. French resumes for the closing and signature.

The letter survives in the French National Archives without an accompanying decipherment. Jean-Loko used other letters with surviving decipherments to build a partial key. It yielded scattered words and syllables. Cyphersolver, the project that published the transcriptions and key, lists the letter as unsolved. [Original research and partial key](https://cyphersolver.com/caulaincourt1814.html)

## What the letter looks like

**The last sentence in plain French** reads, “Les Lords Cathcart et Aberdeen ont envoyé des invitations pour Dîner chez eux Demain et après Demain.” Lords Cathcart and Aberdeen had sent invitations to dine at their homes the next day and the day after.

**The code starts on the same line.** Reading A gives `36 744 415` for the first three groups. The fourth is hard to read and may be 164 or 264. Later in the letter, the two transcriptions agree on all six numbers in this passage. [Transcription A](inputs/n131_reading_A.txt) · [Transcription B](inputs/n131_reading_B.txt)

```text
996  200  30  1048  140  751
```

**My reading of those six groups** is *dit n’avoir rien ouï*, or **“says he heard nothing.”** The earlier key already suggested pieces of the phrase. The words around it suggest who was speaking. An Austrian courier had arrived from Dijon, and the rider who handled the post horses apparently had little news to give.

## What I could read in the coded report

Using the published key, repeated sequences and other letters with known readings, I reconstructed passages about how Caulaincourt gathered news of troop movements during the peace talks. These are selected passages in English. Each row comes from a different part of the cipher.

| Groups | Proposed reading in English | Evidence and limits |
|---|---|---|
| 114–149 | An Austrian courier arrived from Dijon. The rider says he heard nothing. | Six groups support the reply. The ending of the French word for the rider, *postillon*, can be recovered from other letters. The opening *po* is inferred. |
| 151–183 | A local man reached Langres yesterday at noon and left this morning. | The groups for *hier à* (“yesterday at”) recur in another letter with a surviving decipherment. The rest of the itinerary depends on the surrounding words. |
| 246–269 | A regiment of heavy cavalry was heading from Langres toward Chaumont. | The town names recur elsewhere. Two of the 24 groups require choosing between conflicting readings of the digits. |
| 408–423 | People in Langres expected the Austrian emperor to visit. | Another coded letter helps identify the imperial title. The local National Guard commander later recalled that lodgings were being prepared for the Austrian and Russian emperors. Both stayed in Chaumont on that occasion. [His account](https://histo52.blogspot.com/2010/04/souvenirs-dun-notable-langrois-en-1814.html) |

The letter identifies Langres in its plain French opening. The reconstruction adds the reported direction of a particular regiment and the expectation of an imperial visit. Gaps remain throughout, including six groups at the end. The French reconstruction marks uncertain words and supplied letters. [French reconstruction and English paraphrase](DISPATCH.md) · [Evidence and alternative readings](WITNESS.md) · [All 465 positions](positions.tsv) · [Česky](README.cs.md)

## Six numbers you can check

The sequence is on folio 891, line 4, positions 143–148. Both transcriptions agree on all six numbers. A number may stand for part of a word or a whole word. Several numbers can have the same reading.

| Group | Proposed reading | Check in a different letter |
|---:|:---|:---|
| 996 | dit | No. 130, f884 L03, between *me* and *il*. Also in *on dit que* in no. 170. |
| 200 | n | Starts *n’aurait* and lies inside *vinssent*. Of the possible prefixes, only N occurs there. |
| 30 | avoir | No. 170, f971v L10, in *sans avoir rien conclu*. |
| 1048 | rien | The next group in that same phrase. Both words have pencil glosses. |
| 140 | ou | No. 170, f972r L09, between *empêcher* and *faciliter*. |
| 751 | i / j | Starts *j’en* as well as *j’apprends*. The reading *ouï* assumes interchangeable I and J. |

The French has editorial accents, punctuation and word breaks. The next group might give *dire*. It is left out of the excerpt because its evidence is weaker.

## Who was questioned?

Four groups following an unknown number suggest *[po]–s–ti–l–lon*. Searching two French word lists independently for words ending in **stillon** gives a useful cross-check.

| Word list | All matches after normalization |
|---|---|
| Cyphersolver historical lexicon | castillon, chastillon, postillon |
| French Hunspell | croustillon, postillon |

Only **postillon** occurs in both. The surrounding groups suggest an Austrian courier, *le … que j’ai fait* and *dit n’avoir rien ouï*. That context makes a postilion a much better fit than a place name. The verb *interroger* is an inference. [See the alternative readings and assumptions](WITNESS.md).

## How to reproduce it

With Python 3.10 or later, run from this directory. No packages or network access are needed.

```sh
python3 verify.py
```

This checks input hashes, both transcriptions, repeated sequences, alternative word divisions and saved dictionary results. It regenerates three tables in place and compares them and the run log with the checked-in copies. [Full dictionary and place-name tests](WITNESS.md#repeat-the-searches) use separately downloaded, hash-checked files. The program tests the proposed reconstruction. It does not generate a complete translation from scratch.

## What remains open

Of 465 positions, 296 have preferred readings, 89 have probable readings, 30 are tentative, 21 may separate sections and 29 remain unassigned, including six closing groups. These are editorial judgments. A cluster of words can depend on one choice. **There is no measured percentage of correct plaintext.** Four readings go beyond the published consensus. The [position table](positions.tsv) flags them individually.

Particularly useful checks would be photographs of f891v L10 g1 and f892 L05 g12, a draft of this dispatch, or additional cipher/decipherment pairs from the same file. [Predictions to test](WITNESS.md#what-could-change-the-reading) are recorded before such material is examined.

## Source and credit

Archives nationales, France, **AF/IV/1676, plaquette 4/III, no. 131, ff. 890–892**. The archival reference and transcriptions come from [Cyphersolver, target 534](https://cyphersolver.com/caulaincourt1814.html). Jean-Loko photographed the microfilm and prepared the original transcriptions and key with AI assistance. The source also credits Brice Dudout for the inventory lead. Dan Bourdeau published the [source project](https://github.com/dbourdeau/cyphersolver/tree/1f1043b44cc8b5e884761d85e8624d37d9851eda/targets/caulaincourt1814). The copied materials retain the [upstream MIT notice](inputs/LICENSE).

The source project already supplied a partial key and isolated readings. This AI-assisted follow-up proposes connected readings and tests them against dispatches 130 and 170 and the contemporary decipherment 171. The two readings of the photographs share the same source. The photographs themselves were unavailable for inspection. No complete decipherment or priority claim is made.

[Original notes](inputs/NOTES.md) · [Reconstruction by line](lines.md) · [Code concordance](concordance.tsv) · [Test log](verification.txt)
