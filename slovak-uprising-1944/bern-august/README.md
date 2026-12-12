# Bern 80226 · pokyn odebrat diplomatický pas

Dne 7. srpna 1944 odeslalo slovenské ministerstvo zahraničí do Bernu telegram s označením „Vaše 21“ a podpisem Polyák. [HCPortal 393](https://crypto.hcportal.eu/dashboard/cryptograms/393) uváděl při kontrole 12. prosince 2026 stav „Not solved“. To nevylučuje dřívější čtení jinde. [Průklep ze Slovenského národního archivu](https://api.hcportal.eu/media/1094/conversions/59011655400569-large.jpg) je v kartonu 42 fondu MZV.

## Čtení

Čtenářská úprava s číslem zapsaným číslicemi a doplněným písmenem v hranatých závorkách zní

> Moju úpravu číslo 80216 oznám a diplomatický pas odober. Tý[m] je vybavené i Vaše dva dva.

Číslo 80216 je v šifře vypsáno slovy. Závěrečné „dva dva“ lze číst jako odkaz na číslo 22. Označení „Vaše 21“ před šifrou, „Vaše dva dva“ uvnitř zprávy a níže uvedený bratislavský spis **80222** je třeba rozlišovat. Totožnost dokumentu „Vaše 22“ z těchto materiálů neznáme.

Doslovný výstup z [pracovního přepisu](80226.txt) před opravami, se zalomením u X

```text
NOJUUPRAVUCISLOOSENDESIATTISICDVCSTOSOSTNASTOZNAMADIPLOMATICKYPASODOBERX
TYJEVYBAVENEIVASEDVADVA
```

**DIPLOMATICKY PAS ODOBER** vychází bez jediné opravy otevřeného textu. Ve čtenářské verzi měním čtyři písmena a po TY doplňuji chybějící M. Přesná příčina odchylek je nejasná. U vybledlého průklepu mohou být problematické zejména znaky M/N a C/E/O.

| Pozice v otevřeném textu | Skupina a znak šifry | Doslova | Úprava |
|---:|---|---|---|
| 1 | 2.3 | NOJU | MOJU |
| 19 | 7.1 | OSENDESIAT | OSEMDESIAT |
| 33 | 5.2 | DVCSTO | DVESTO |
| 38 | 19.5 | SOSTNAST | SESTNAST |
| za 74 | bez odpovídajícího úhozu | TY JE | TÝ[M] JE |

## Nezávislé ověření obsahu

Po získání čtení jsem podle čísla spisu dohledal dva dřívější listy. [Strojopis 80216 z 3. srpna](https://api.hcportal.eu/media/1080/conversions/90091655400548-large.jpg) obsahuje tvar „Grébertovi“. Ministerstvo žádá výměnu diplomatického pasu za obyčejný. [Strojopis 80222 z 5. srpna](https://api.hcportal.eu/media/1092/conversions/77281655400566-large.jpg) přímo odkazuje na 80216 a urguje vyřízení s písemnou zprávou. Zároveň odkaz na 80216 stojí na [šifrovém listu 80222](https://api.hcportal.eu/media/1091/conversions/71101655400564-large.jpg) v otevřeném záhlaví. Jméno v samotné 80226 není. Dokumenty dokládají pokyn, jeho provedení zůstává otevřené.

## Jak se podařilo zprávu přečíst

Výchozím bodem byl [přepis Tomáše Pavuka](https://github.com/JOPPA5/hcsolve/blob/main/ciphers/hcp-393/work/transcription.txt). Zkusil jsem, zda se stejné číslo před délkou zprávy v záhlavích 3100 a 3370 pojí se stejnou sadou tabulek. Vzal jsem beze změny pořadí tři [zářijové bernské klíče pro 80264](../README.cs.md) o šířkách 17, 19, 20. Každý řádek pořadových hodnot jsem cyklicky otočil tak, aby vlevo stála 2 místo 4. Tomu odpovídá čtení OTGSB jako 23456 při GSBRK = 45678. Systém popisují [Antal, Zajac a Grošek, s. 22–23](https://ep.liu.se/ecp/171/004/ecp2020_171_004.pdf). O této konkrétní dvojici telegramů studie nerozhoduje.

V srpnu jsem vyňal osmou skupinu OTGSB. Zbývajících 95 písmen se dešifruje přes tři tabulky v opačném pořadí. Klíče v pořadí pro šifrování vypadají takto

```text
2 7 4 8 16 13 5 1 9 3 10 17 12 6 15 11 14
2 12 15 8 1 19 13 16 5 7 10 6 17 4 18 14 11 9 3
2 7 16 13 15 3 10 6 17 20 11 8 19 5 12 18 1 4 14 9
```

Už při prvním pokusu s veřejným přepisem vyšlo PASODOBER. Teprve poté jsem znovu četl zvětšený průklep. U následujících skupin je proto třeba počítat s vlivem znalosti výsledku.

| Pětice | 9 | 10 | 16 | 17 | 18 | 19 | 20 |
|---|---|---|---|---|---|---|---|
| Původní přepis | OLKDO | ONULA | TEOOO | CBPWY | AITTE | YVXAO | IMSII |
| Nové čtení | OLRDO | ONDLA | TEEOO | CBPVY | AIITE | YVSAO | DMSII |

[Ověřovací skript](verify_august.py) porovnává oba přepisy. Z každého po dešifrování a opětovném zašifrování dostane všech 100 znaků včetně OTGSB. Zkouší také 20 pozic vyjmuté skupiny a všech 17 společných počátků tabulek. Samotné PASODOBER se v obou přepisech objevuje při počátku 2 pro vyjmutí skupin 5 až 10. U přesné polohy 8 rozhoduje indikátor, čitelnost okolí a shoda s dalšími písemnostmi. Zpětný převod sám správnost nedokazuje.

```sh
python3 verify_august.py
```

Přenos klíče mezi 7. srpnem a 10. zářím je konkrétně prokázaný v této dvojici. Zda šlo o obecné pravidlo pro všechna vyslanectví a čísla, zatím nevíme. U [dalšího přenosu do září 1943](../long/bern/README.md) shoda vyšla také. U [obou dlouhých zářijových depeší](../long/README.md) se podařilo obnovit další dvě sady.
