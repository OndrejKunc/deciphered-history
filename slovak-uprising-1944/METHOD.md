# How the four messages opened

[Overview](README.md) · [Slovak readings and English translations](DISPATCHES.md) · [Research archive](experiments/README.md)

I started with four sheets of five-letter groups. GPT-6.3 Astra helped me explore the archive, test readings, write the search programs, and check their output. The evidence below consists of the transcribed groups, explicit permutations, comparisons with other documents and reproducible tests. A language model is unnecessary to run them.

## 1. Separate the indicator from the letters

I transcribed the groups without headings, addresses or signatures. Other documents offered a clue. The group OTGSB appears eighth in [August 80226](bern-august/README.md) and ninth in [September 80259](https://crypto.hcportal.eu/dashboard/cryptograms/408). I tried the ninth group on each September target. All four decryptions work with that group set aside. The four indicators are copied back for verification. Their complete lookup table remains unknown.

| Message | Heading as read | Indicator | Body | Widths, in encryption order | Leftmost rank | Letter edits |
|---|---|---|---:|---|---:|---:|
| [80263](long/80263.txt) | 1440 | HIUAO | 435 | 21, 20, 19 | 3 | 16 |
| [80264](80264.txt) | 3370 | GSBRK | 265 | 17, 19, 20 | 4 | 6 |
| [80267](long/80267.txt) | 6460 | QDBNZ | 455 | 19, 18, 20 | 4 | 16 |
| [80268](80268.txt) | 7285 | KCRJT | 280 | 18, 19, 20 | 5 | 4 |

The second letter of HIUAO may be L on the carbon copy. It falls outside the transposition. The Bern heading 3370 does not fit a simple prefix followed by the number of visible letters, 270. I retained every visible group. See the [four covers and cipher sheets](DISPATCHES.md).

## 2. Model the hand cipher

[Antal, Zajac and Grošek, HistoCrypt 2020, pp. 22–23](https://ep.liu.se/ecp/171/004/ecp2020_171_004.pdf) describe Slovak diplomatic systems R and XQ. I tested three successive columnar transpositions with widths 16 through 22 and a shared first rank. Our messages exceed the stated 250-letter limit for R. Parameters could change, as discussed in [Vojenská história, p. 97, note 17](https://www.vhu.sk/data/att/178/20273.07b25c.pdf). The precise variant and key distribution remain open questions.

Write the text across rows, leaving the last one short. Above each column is a rank. Read down the column ranked 1, then 2, and so on. Repeat with the next two keys. To reverse the procedure, start with the third key. A grid of 435 letters with 21 columns has 20 full rows and 15 extra letters. The first 15 columns each take 21 letters, the others 20. The ranks tell us which piece of the ciphertext to put in each column.

The tables in [verify.py](verify.py) and [readings.json](long/readings.json) list ranks from left to right. The C++ output lists physical columns in readout order. These are inverse permutations, both one-based in the published output.

### Finding a key from a partial guess

[recover.cpp](recover.cpp) considers all 5,929 combinations of three widths and the shared first rank for each clue. Two clues give 11,858 trials per search. Within a trial, the search is approximate.

1. For a width w and body length n, set h to the integer part of n/w. After k columns, of which t were long, the next segment starts at zero-based offset k × h + t. This gives all possible starts without guessing a full permutation.
2. Score each possible column placement from the letter probabilities on its two sides. A forward and backward pass sums over paths that use exactly the right number of long columns. Six balancing passes discourage repeated assignments of a physical column.
3. Pass letter probabilities between the three layers from both ends. Remove the receiving position's own contribution when sending information back. Unknowns use smoothed frequencies of available letters. A question mark supplies no known letter.
4. In each of 22 rounds, convert the weights into three permutations, decrypt, and count exact matches to the supplied letters. Keep the highest score. The next score below is the runner-up among trial winners in the recorded run. It is not a probability or a proof of uniqueness.

## 3. Start with the short pair

[Tomáš Pavuk's Madrid solution, 80262](https://github.com/JOPPA5/hcsolve/blob/c084970ef5513674bc1a6d67efb4688cb1223919/ciphers/hcp-409/SOLUTION.md) suggested what the two shorter telegrams might say. Madrid used a Kryha machine. Its wording was useful even though the other destinations used different ciphers. I first tried longer variants of that text. Stockholm gave UVEDENYCH where I had expected SPOMENUTYCH.

For a repeatable, shorter test I stopped at POVSTANIE (“uprising”) and tried both the presence and absence of an X after VOJSK. The next **46 letters** match in the two results without any correction.

```text
AKOPOMSTUZAZAVRAZDENIEPREZIDENTATISUAZATKNUTIE
```

The next letters differ. Stockholm has SLOVVLADY and Bern has VLADY. For an independent check, the letters TISU come from positions 4, 92, 47, 148 in Stockholm and 128, 8, 177, 237 in Bern. The [short-message table](positions.csv) includes every source index. I had already seen the longer Madrid wording when I designed this test.

## 4. Two unsuccessful routes to the longer pair

I looked for a parallel version sent to a third address, including Madrid. The [catalogue search](long/pair/README.md) left gaps at 80260 and 80261. Nothing established what those documents contained. The long pair had unusually similar letter counts. At most 422 letters could be matched after removing the indicators. [The exact calculation and corpus check](long/exploration.md) support investigating shared wording, without locating any particular word.

I also tried solving both messages together. Comparing rotations and layer orders of three known sets of tables gave a longest common run of 107 letters in the short control pair and only 13 unintelligible letters in the long pair. Simulated annealing and exchanging letter probabilities between the two messages worked on some controls. Neither recovered the long pair. See [algorithms, controls and commands](long/pair/README.md) and [recorded output](experiments/paired-results.txt). A separate [Stockholm control, 80279](long/exploration.md), had a surviving typescript.

## 5. Find a Bern key in a different year

A rotated version of the short Bern key opened [7 August 1944, 80226](bern-august/README.md), giving DIPLOMATICKY PAS ODOBER (“take away the diplomatic passport”). The same tables also worked on [9 September 1943, 75261](long/bern/README.md), whose surviving manuscript refers to a car and bicycle tyres. That was a reason to look for earlier Bern traffic with the same leading heading digit as 1440.

[19 July 1943, 75211](https://crypto.hcportal.eu/dashboard/cryptograms/289) had heading 1175, a [cipher sheet](https://api.hcportal.eu/media/800/conversions/93641655399374-large.jpg) and a [typescript](https://api.hcportal.eu/media/801/conversions/40121655399375-large.jpg). I removed its seventh group OTGSB. The exploratory search varied abbreviations, separators, offsets and the parts left unknown. One successful attempt left out the first 23 positions and shifted the last stretch. It recovered three rows of ranks beginning with 2. The [detailed account](long/bern/README.md) records the source reading changed on enlargement and the two later [normalisations](long/bern/check.py).

For **80263**, I kept the order of the three rows and tried each common first rank from 1 to 19. Rotating each row until 3 stood at the left yielded the entire text. No 1944 plaintext was supplied. Only this rotation ends with POKRACUJEM, a check chosen after reading it. The [verifier](long/verify_long.py) puts the July indicator in slot nine for the search program's interface only. Its check of the actual July source restores slot seven.

## 6. Align Stockholm inside the message

The opening sentences differed. A direct alignment from the start failed. I tried moving sections of the Bern reading. A 180-letter edited passage starting at BENES, shifted forward **17 positions** with first rank 4, produced a readable Stockholm message. The score was 119/180. Stockholm's AGENTEMI adds an E relative to Bern's AGENTMI and shifts the rest of the comparison.

I then repeated the search using only the raw Bern letters **after** the name. The two clues ran from position 250 through 357 or 364, aligned at Stockholm position 267. The program searched widths and first ranks afresh. With the winning clue, 347 positions were outside the hint, including the opening, TENES and POKRACUJEM. This test uses the displacement found during exploration. All reduced-clue tests are retrospective.

| Search in the repeat run | Winning matches | Next score | Source of clue |
|---|---:|---:|---|
| 80268 | 118/120 | 44 | Madrid with X |
| 80264 | 114/119 | 46 | Madrid without X |
| 75211 | 127/166 | 52 | July typescript |
| 80267 | 100/108 | 37 | Raw Bern passage |

## 7. Check the publication

```sh
python3 reproduce.py
python3 reproduce.py --recover --verbose
```

The first command checks source hashes, known keys, the transfer to 80263, control documents and literal output. It regenerates the [short](positions.csv) and [long](long/positions.csv) CSVs and uses their mappings to reassemble the four source strings. It also checks the Slovak edition against the edited letters after removing accents, separators and padding and expanding 31. Indexing starts at one, including indicators in source coordinates. In the short table the editorial column is blank for unchanged letters. The last column flags positions **outside** the short clue. In the long table the edited column is always populated and its last column flags positions **inside** the winning Stockholm clue.

The second command also recompiles and runs the four searches above. The solver receives the groups and clues. The Python drivers compare the resulting keys and text against the published answers. A separate [replay](experiments/README.md) uses the original prototypes and the longer clues. Compiler arithmetic can affect heuristic rankings.

Re-encryption is possible with any invertible permutation. The cross-year transfer, readable passages outside the guesses, exact common phrases and specific differences between destinations are much more informative. The [reading edition](DISPATCHES.md) distinguishes the ministry's allegations from the independently documented request for Allied help. The causes of individual discrepancies remain uncertain.
