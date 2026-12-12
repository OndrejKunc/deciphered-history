# Deciphered History

[Česky](README.cs.md) · [Reproduce the results](#reproduce-the-results) · [Original publications](#original-publications)

A minister writes to Napoleon about dinner invitations. Halfway through a line, he switches to numbers. Ninety years later, a police telegram ends with a word we can translate, *“I request”*, followed by three numbers we still cannot read.

I’m Ondřej Kunc. I use AI to investigate historical ciphers and publish the evidence behind each reading. Here you can read the documents, see which words remain uncertain and run the checks yourself.

## Telegram 91 · Bratislava, 16 December 1944

> “Má to byť Skalica.” — “It is to be Skalica.”  
> Štefan Tiso, diary entry for 16 December 1944

That day, a telegram addressed to the Slovak prime minister arrived in Bratislava. A key recovered from a March message about Finland helped decipher a request about wooden huts, office supplies and petrol for a possible evacuation. **Only the diary names the town.** Whether the supplies were intended for Skalica remains open.

[Read the telegram in Slovak and English](telegram-91-1944/TELEGRAM.md) · [Trace the word EVAKUACIE](telegram-91-1944/) · [Check the sources](telegram-91-1944/SOURCES.md)

## Four dispatches during the Slovak National Uprising · September 1944

Two messages mention avenging the murder of President Jozef Tiso. He was alive. The Slovak Foreign Ministry was telling diplomats in Bern and Stockholm how to explain the uprising abroad. The messages record the ministry’s allegations about Edvard Beneš and Czech agents. Their truth is a separate historical question.

[Read all four dispatches](slovak-uprising-1944/DISPATCHES.md) · [How a 1943 key unlocked a 1944 message](slovak-uprising-1944/METHOD.md) · [Research files](slovak-uprising-1944/)

**A separate case from Bern, 7 August 1944.** A telegram orders a diplomat to take away a passport. A file number leads back to two earlier documents. [Follow the paper trail in Czech](slovak-uprising-1944/bern-august/).

## The Opava police telegram · 7 July 1904

Who was travelling through Silesia? A note on the back of the telegram led to a newspaper report about the Saxon crown prince and his children. The proposed reading fits parts of the route. The final request to the police remains a mystery.

[Explore the hypothesis](opava-telegram-1904/) · [Compare two readings of the same numbers](opava-telegram-1904/PERSONEN.md) · [Inspect all 52 groups](opava-telegram-1904/data/reading.tsv)

## A letter to Napoleon · 25 February 1814

After the dinner invitations come 465 groups of numbers. Building on Jean-Loko’s transcriptions and partial key, I reconstructed passages about a courier from Dijon and a cavalry regiment heading toward Chaumont. The reading is partial, and some digits still need checking against the manuscript.

[Read the French reconstruction and English summary](caulaincourt-1814/DISPATCH.md) · [Weigh the alternatives](caulaincourt-1814/WITNESS.md) · [Research files](caulaincourt-1814/)

## Reproduce the results

From the repository root, run any of these independent checks with Python 3.10 or later. Each command runs inside its own project directory.

```sh
(cd telegram-91-1944 && python3 reproduce.py)
(cd slovak-uprising-1944 && python3 reproduce.py)
(cd opava-telegram-1904 && python3 verify.py)
(cd caulaincourt-1814 && python3 verify.py)
```

The two 1944 projects also include key searches. See their [December](telegram-91-1944/METHOD.md) and [September](slovak-uprising-1944/METHOD.md) methods for compiler requirements and controls. The 1904 and 1814 checks test proposed readings and alternatives. A passing test alone cannot establish that a historical interpretation is correct.

## Original publications

The [import commit](https://github.com/OndrejKunc/deciphered-history/commit/bc67b93f1d7f13e134205f4ac5ab150f79ecaf82) joins all four histories. Its project folders match the original publications of [Telegram 91](https://github.com/OndrejKunc/telegram-91-1944/tree/68caa03f4be4b102ea6ee792fc29b473b7758856), [the uprising dispatches](https://github.com/OndrejKunc/slovak-uprising-1944/tree/cb187238ebcef919839187e33f2a8bf3c27d2497), [Opava](https://github.com/OndrejKunc/opava-telegram-1904/tree/104e7a87d2a07bb081b70cd7d8304178e96776b9) and [Caulaincourt](https://github.com/OndrejKunc/caulaincourt-1814/tree/65d23b4caf2e1527a20d0db7dd7cfa8a9ffb2df1) at the time of the move.

Found a different reading or another source? [Open an issue](https://github.com/OndrejKunc/deciphered-history/issues/new) with the document, the passage and your evidence.
