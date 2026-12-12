# How the March key opened Telegram 91

[Overview](README.md) · [Reading edition](TELEGRAM.md) · [Primary sources](SOURCES.md)

## Follow the five-letter group

Three sheets from the Berlin correspondence share a numerical heading that reads as 1 followed by the number of visible letters. On the first two, the group XPZOM appears in the position corresponding to the month. That suggested setting aside the crossed-out twelfth group in December.

| HCP | Date in 1944 | Heading | Indicator | Body | First rank |
|---|---|---:|---|---:|---:|
| [353](https://crypto.hcportal.eu/dashboard/cryptograms/353) | 3 March | 1275 | 3 · XPZOM | 270 | 4 |
| [458](https://crypto.hcportal.eu/dashboard/cryptograms/458) | 11 November | 1215 | 11 · XPZOM | 210 | 4 |
| [471](https://crypto.hcportal.eu/dashboard/cryptograms/471) | 16 December | 1225 | 12 · MZ?NS | 220 | 5 |

The first digit and month are clues for these sheets. I have no general lookup table for the indicators. The model follows the three successive irregular columnar transpositions described in [the literature on Slovak systems R and XQ](SOURCES.md). The precise designation of the system on these sheets remains open.

## Recover the three rows from March

The March draft instructs the legation on what to do if Slovakia broke off relations with Finland. I removed accents, spaces, the address and the signature, and represented STOP by X. The normalized draft had seven surplus letters, E N S K Y C H. The cipher body had three surplus Xs. Abbreviating SLOVENSKYCH to SLOVX and adding XX at the end reconciles the counts. Matching counts alone cannot determine a permutation.

My first searches assumed the three widths were different. That ruled out the answer. When I allowed two widths to coincide, I found **20, 21, 20** with all three rows starting at rank 4. I initially used the whole adjusted March text. Later I tested how much of it the search actually needed.

The [reproduction](reproduce.py) feeds the [solver](recover.cpp) just the March groups and two alternative prefixes of the unabridged normalized draft, 167 and 174 letters long. Both stop before the abbreviation. The longer one matches **174 of 174** letters. The next **96 letters** agree with the adjusted draft, including SLOVX and the final XX. This shorter test is retrospective. I knew the March draft and the November control when designing it. No words from December or the diary enter the solver.

The solver tries widths 16 through 22 in all three layers and every possible shared first rank. That gives 5,929 configurations per prefix. Within each one the search is approximate.

1. For a body of length N and width w, a column has either floor(N/w) or one more letter. The leftmost N mod w columns are long.
2. After k columns, of which t were long, the next segment begins at zero-based offset k × floor(N/w) + t. This bounds the possible alignments.
3. Forward and backward passes weigh paths through the possible segment lengths. Repeated balancing discourages assigning the same physical column twice. The layers pass letter probabilities between the known prefix and the ciphertext.
4. Each round projects the weights onto three actual permutations. The solver decrypts and counts exact matches against the supplied prefix. The reported runner-up can be the same key with the shorter prefix.

## Apply the rows to two other messages

[Key values](key.json) are ranks over physical columns from left to right. The C++ program prints the inverse, physical columns in readout order. To encrypt, write across rows, leave the last row short and read down columns in ascending rank. Repeat for the next two keys. To decrypt, fill the columns in rank order, read across and reverse the order of the three layers.

**November.** Without changing any row, HCP 458 yields POUKAZALOCESNBTRIJEDNAOKTOBER, VIEDENVAVRA and OVYPLATEPODAJTESEMZPRAVU. The longer draft concerns the same transfer of money. There are differences and damaged words, including TRISTOTISIO. See the [complete uncorrected result](literal.json).

**December.** Rotate each March row to bring the entry 5 to the left edge, keeping all other entries in cyclic order. For example, rank 5 is in position 15 of the first row, 8 of the second and 11 of the third. The amount of rotation differs across rows. Do not increment the entries. Keep the order of the layers unchanged.

The [position table](positions.tsv) maps the 700 body letters to the sheets. Re-encryption reinserts the three indicators exactly as transcribed, including the unknown sign. Reversibility checks the implementation. The evidence for the key is the coherent reading across different documents.

## What else I tried

Earlier keys from Bern, Stockholm and the Vatican failed to yield a coherent reading of Telegram 91. A broad preliminary search with the new Berlin rows and a three-letter score selected the correct starting rank but dropped group 14. It already revealed the huts and the evacuation. Omitting the visibly crossed-out group 12 restored words including MOZNO, LEN and BIELIZEN. Two other damaged Galvánek telegrams, [453](https://crypto.hcportal.eu/dashboard/cryptograms/453) and [473](https://crypto.hcportal.eu/dashboard/cryptograms/473), remain open in my work.

I then ran a separate language check on the **first** December transcript, before correcting AECVV. [rank.py](rank.py) counts sequences of up to five letters in the training split of UD Slovak-SNK. It joins sentences with X, removes accents and spaces, and backs off to shorter contexts with smoothing weights 6, 40, 15, 6, 6. The score is a sum of log conditional probabilities over 216 overlapping windows. It uses no candidate words from this telegram.

| Comparison | Settings | Best log score |
|---|---:|---:|
| Berlin rows, original order, 20 common starts × 45 possible omissions | 900 | −643.8183 |
| Best other omission with the same rows and order, group 11 | — | −664.0345 |
| Best other starting rank in the same order | — | −952.3106 |
| Best of the nine earlier sets across all six orders | 44,010 | −916.1376 |

The [expanded check](comparison.tsv) tries all six layer orders for each of ten sets of rows, every shared starting rank and all 45 omissions. In 49,410 settings, the highest score still belongs to the March rows in their original order, starting at rank 5 with group 12 removed. The [900-setting test](ranking.tsv) is a subset. Higher scores are better. This is a comparison made after decipherment, not a probability that the text is correct.

## Reproduction

From the repository root, use Python 3.10+ without optimization. The default tests never download anything or modify the recorded results.

```sh
python3 reproduce.py
python3 trace.py
sha256sum -c SHA256SUMS
```

For a fresh key search use g++ with C++17 and OpenMP. The wrapper compiles in a temporary directory. The heuristic uses floating point, so compiler, CPU and rounding differences may affect intermediate rankings.

```sh
OMP_NUM_THREADS=6 python3 reproduce.py --recover
```

For the optional ranking, download the pinned training file. The script checks its SHA-256 before use. The second command checks the 900 settings and the broader comparison together.

```sh
curl -fsSL https://raw.githubusercontent.com/UniversalDependencies/UD_Slovak-SNK/r2.15/sk_snk-ud-train.conllu -o sk_snk-ud-train.conllu
python3 rank.py sk_snk-ud-train.conllu --compare
```

The `--write` switches on the Python programs regenerate their own output files. Use them only when intentionally changing the published tables or diagram.
