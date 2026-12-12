# Telegram 91 · The evacuation question

A wartime telegram addressed to the prime minister in Bratislava ends with a request for secrecy. The [archive catalogue entry on HCPortal](https://crypto.hcportal.eu/dashboard/cryptograms/471) carries the title *Nerozlúštiteľný telegram -opakovať* — “Indecipherable telegram. Repeat.”

I used **GPT-6.3 Astra** to help decipher it. The key came from a March 1944 message about Finland. Nine months later, the same three rows of numbers, rotated by a different amount, revealed a question about **wooden huts, small houses and a possible evacuation**.

Then I looked up the day the telegram reached Bratislava in Prime Minister Štefan Tiso’s diary.

> **Má to byť Skalica.**  
> *It is to be Skalica.*

[The full telegram in Slovak and English](TELEGRAM.md) · [How I recovered the key](METHOD.md) · [Sources](SOURCES.md) · [Česky](README.cs.md)

## Two documents dated 16 December 1944

The [telegram](https://api.hcportal.eu/media/1313/75731655400902.jpg), signed **GALVANEK 91**, asks how much accommodation could be supplied, particularly for offices and officials. Its list runs from underwear and shoes to lard, office supplies and petrol. The receiving stamp reads **16 XII 1944**.

In his [diary entry for that day](https://www.upn.gov.sk/publikacie_web/pamat-naroda/pamat-naroda-04-2006.pdf#page=55), Štefan Tiso recorded that the government had chosen Skalica as the place to evacuate to if Bratislava came under military threat.

**The name Skalica appears only in the diary.** The date and subject coincide. Neither source establishes that these supplies were destined for Skalica, that the prime minister read this telegram or that anything was delivered. I found the diary entry after deciphering the message.

## Check the word that matters

The word **EVAKUACIE** (*of an evacuation*) came through without changing any letters. On the [original sheet](https://api.hcportal.eu/media/1313/75731655400902.jpg), start at the B in BMELV. Count from one, skip the heading 1225 and include the five crossed-out letters. Read positions **100, 25, 157, 98, 147, 136, 133, 174, 30** in that order. The same nine characters are present in my first transcription.

[![Telegram 91 regrouped into five lines. The nine highlighted letters spell EVAKUACIE in the order shown below the grid.](trace.svg)](TELEGRAM.md)

I have marked all **eight proposed letter changes** in the [reading edition](TELEGRAM.md). The [literal output](literal.json) retains the damage. At the time I checked it, HCPortal listed the telegram as “Not solved” and tagged it “Unsolvable”. Its [catalogue record](catalogue.json) links to a single cipher sheet. I cannot establish who else may have read it.

## Reproduce the result

Run from the root with Python 3.10 or later. The first command uses only the standard library and runs offline. The second also builds the C++17 search program with g++ and OpenMP, then recovers the key from the March sheet.

```sh
python3 reproduce.py
python3 reproduce.py --recover
```

The check maps every letter of all three messages back to its place on the sheet. The stronger evidence is that the March key also reads a November payment instruction and the December telegram. No words from Telegram 91 were supplied to the key search.

- [Transcription](91.txt) · [Three rows of ranks](key.json) · [All 700 body letters](positions.tsv)
- [The 900 settings for the Berlin rows](ranking.tsv) · [Comparison with nine other sets of keys](comparison.tsv) · [Run the tests](METHOD.md#reproduction)
- [Related project on four telegrams from the Slovak National Uprising](https://github.com/OndrejKunc/slovak-uprising-1944)

Research by Ondřej Kunc with GPT-6.3 Astra. The documents are held by the Slovak National Archive in Bratislava and made available through HCPortal.
