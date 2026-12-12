# Four encrypted telegrams from the Slovak National Uprising

On 10 September 1944, the Slovak Foreign Ministry sent two coded telegrams to Bern. The next day, it sent two more to Stockholm. I used **GPT-6.3 Astra** to help decipher all four.

The first two messages I could read began in the middle of an argument. They denied that Czechoslovak or Czech troops were in Slovakia and described a rumour that President Jozef Tiso had been murdered. What had the ministry told its diplomats just before that?

The answer came from a telegram filed **fourteen months earlier**. With the column keys recovered from that document, I could read the longer Bern message without guessing a single word of its contents. It gave me a way into Stockholm, too. Both longer messages end with the same ten letters.

> **POKRACUJEM**  
> *Pokračujem.* — *I continue.*

[Read all four in Slovak and English](DISPATCHES.md) · [How I found the keys](METHOD.md) · [Česky](README.cs.md) · [Scripts and experiments](experiments/README.md)

## What the ministry wanted diplomats to say

The longer telegrams instruct diplomats to tell local officials and foreign representatives that restoring Czechoslovakia had almost no support among the Western Allies or the Soviets. They blame Edvard Beneš and his agents for provoking what the ministry calls a “sabotage movement” to make Slovaks appear dissatisfied with their independent state.

The likely continuations claim that Czech agents had persuaded some Slovaks that the uprising was revenge for Tiso's supposed murder and the arrest of the government. The messages document the regime's account. They establish neither that the agents spread the story nor that Beneš directed the uprising. The documents bear the name **Polyák**. I have no evidence that Tiso wrote them personally.

| Destination | Date in 1944 | First telegram | Likely continuation | Body letters |
|---|---|---|---|---:|
| Bern | 10 September | [80263](https://crypto.hcportal.eu/dashboard/cryptograms/410) | [80264](https://crypto.hcportal.eu/dashboard/cryptograms/411) | 435 + 265 |
| Stockholm | 11 September | [80267](https://crypto.hcportal.eu/dashboard/cryptograms/414) | [80268](https://crypto.hcportal.eu/dashboard/cryptograms/415) | 455 + 280 |

In each city, the date, consecutive numbers and subject matter support the pairing. The word *Pokračujem* does not specify which message follows.

## Check the most consequential name

Open [the Bern scan](https://api.hcportal.eu/media/1139/conversions/68451655400638-large.jpg) or [the five-letter groups](long/80263.txt). Count from one, keeping the ninth group and skipping the numerical heading. These five positions spell **BENES** without a single correction.

| Plaintext position | Ciphertext position | Group | Letter in group | Result |
|---:|---:|---:|---:|:---:|
| 245 | 332 | 67 | 2 | B |
| 246 | 398 | 80 | 3 | E |
| 247 | 296 | 60 | 1 | N |
| 248 | 393 | 79 | 3 | E |
| 249 | 412 | 83 | 2 | S |

Stockholm gives **TENES**. I print **[B]eneš** there because of the parallel Bern passage. The original T is still visible in the [letter-by-letter record](long/positions.csv). Both versions yield `INFORMUJ` (“inform”), `ZASKODNICKEHNUTIE` (“sabotage movement”) and `POKRACUJEM` exactly.

## Reproduce the result

Run from the root of this project. The first command works offline with Python 3.9+ and the standard library. The second also builds the search program with a C++17 compiler and OpenMP, then rediscovers the keys from the documented clues.

```sh
python3 reproduce.py
python3 reproduce.py --recover
```

The check regenerates both letter tables, reverses the three transpositions and puts each set-aside indicator back in its original place. It accounts for **1,435 body letters and 20 indicator letters**. The **42 proposed letter changes** in the reading edition play no part in this round trip. Re-encryption checks transcription and implementation. The stronger evidence is what appears outside the supplied clues and what a key from 1943 does to a different message in 1944.

- [Method, failed attempts, controls and limits](METHOD.md) · [recorded verification](experiments/verification.txt)
- [Short messages, literal text and keys](README.cs.md) · [position table](positions.csv) · [Python verifier](verify.py)
- [Long messages](long/README.md) · [keys and amendments](long/doklad.md) · [machine-readable readings](long/readings.json) · [position table](long/positions.csv)
- [The 1943 key transfer](long/bern/README.md) · [a separate August passport instruction](bern-august/README.md) · [original research code](experiments/original)

## Sources and credit

The documents are held by the **Slovenský národný archív**, Bratislava, Ministry of Foreign Affairs collection, box 42. The [transcripts and translations](DISPATCHES.md) link to the scans hosted by HCPortal. [Cyphersolver 5489](https://cyphersolver.com/solve/5489.html) grouped the four cryptograms.

[Tomáš Pavuk's solution of the Madrid telegram](https://github.com/JOPPA5/hcsolve/blob/c084970ef5513674bc1a6d67efb4688cb1223919/ciphers/hcp-409/SOLUTION.md) supplied the opening clue for the short messages. Madrid used a Kryha machine. For Bern and Stockholm I followed the hand cipher described by [E. Antal, P. Zajac and O. Grošek](https://ep.liu.se/ecp/171/004/ecp2020_171_004.pdf), HistoCrypt 2020, pp. 22–23. The four results here can be tested independently. I make no claim of historical priority.
