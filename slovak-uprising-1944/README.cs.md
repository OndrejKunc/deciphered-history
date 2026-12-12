# Co hlásil Tisův režim o povstání do Bernu a Stockholmu

**Čtyři rozluštěné telegramy z 10. a 11. září 1944** · Slovenský národný archív, Bratislava, fond Ministerstvo zahraničných vecí, karton 42 · Vyhodnocení 12. prosince 2026

Slovenské ministerstvo zahraničí rozeslalo do obou zemí téměř stejný výklad Slovenského národního povstání. Ve [dvou delších depeších](long/README.md) připisuje vznik povstání Benešovým agentům a dává pokyn informovat místní činitele a cizí zástupce. V obou vychází bez oprav závěrečné **POKRACUJEM**. Následující kratší zprávy stejného dne a pro stejného adresáta na ně obsahově navazují.

| Adresa a datum | První část | Pravděpodobné pokračování |
|---|---|---|
| Bern · 10. září 1944 | [80263 · 435 písmen](long/README.md) | [80264 · 265 písmen](80264.txt) |
| Stockholm · 11. září 1944 | [80267 · 455 písmen](long/README.md) | [80268 · 280 písmen](80268.txt) |

**Všechny čtyři šifrové přepisy lze přesně obnovit z doslovných výstupů.** Celkem jde o 1 435 písmen těla a 20 znaků indikátorů. Zpětný převod používá písmena před čtenářskými úpravami. Jméno Beneš vyjde v Bernu přímo, ve Stockholmu vyžaduje opravu jediného znaku. Tvrzení ministerstva nelze zaměňovat za důkaz o jednání Edvarda Beneše. Zprávy jsou podepsány Polyák. Autorství samotného Tisa doloženo není.

- [Plné znění delších depeší a ověření proti diplomatické zprávě z Londýna](long/README.md)
- [Klíče a každá jednotlivá oprava dlouhých zpráv](long/doklad.md)
- [Přenos klíče z července 1943](long/bern/README.md) a [další rozluštěný telegram 80226 o odebrání diplomatického pasu](bern-august/README.md)

## Kratší depeše o údajné vraždě prezidenta

Ministerstvo v kratších zprávách tvrdilo, že čeští agenti namluvili části Slováků, že povstání je pomstou za vraždu prezidenta Tisa a zatčení vlády. **Obě zprávy připisují tuto historku agentům.** Pramen dokládá, jak režim události prezentoval. Pravdivost jeho tvrzení o agentech z telegramů ověřit nelze.

| Depeše | Snímek a přepis | Vyjmutá 9. skupina | Šířky tabulek | Ověřené tělo |
|---|---|---|---|---|
| [80268 · Stockholm](https://crypto.hcportal.eu/dashboard/cryptograms/415) | [snímek](https://api.hcportal.eu/media/1150/conversions/82991655400653-large.jpg) · [přepis](80268.txt) | KCRJT | 18, 19, 20 | 280/280 |
| [80264 · Bern](https://crypto.hcportal.eu/dashboard/cryptograms/411) | [snímek](https://api.hcportal.eu/media/1141/conversions/92821655400640-large.jpg) · [přepis](80264.txt) | GSBRK | 17, 19, 20 | 265/265 |

## Čtení ve slovenštině

Níže doplňuji diakritiku, mezery a interpunkci. Deset oprav písmen uvádím níže jednotlivě. Tučné části vyznačují rozdíly v textu. Zkratku „slov.“ ponechávám. Závěrečný pokyn madridské verze informovat Slováky v USA se v žádné z obou depeší nevyskytuje.

### Stockholm · 80268 · 11. září

> Na Slovensku niet vôbec čsl. alebo českých vojsk. Sú len tlupy záškodníkov a zavedení Slováci, ktorým českí agenti nahovorili, že ide o povstanie ako pomstu za zavraždenie prezidenta Tisu a zatknutie **slov. vlády**. Všetko obyvateľstvo Slovenska okrem **uvedených českých agentov** je za samostatnosť. Očistenie Slovenska sa dokončuje.

### Bern · 80264 · 10. září

> Na Slovensku niet vôbec čsl. alebo českých vojsk. Sú len tlupy záškodníkov a zavedení Slováci, ktorým českí agenti nahovorili, že ide o povstanie ako pomstu za zavraždenie prezidenta Tisu a zatknutie **vlády**. Všetko obyvateľstvo Slovenska okrem **spomenutých agentov** je za samostatnosť. Očistenie Slovenska sa dokončuje.

V Bernu zůstává dřívější zmínka „ktorým českí agenti nahovorili“. Rozdíl se týká až druhé zmínky. Z těchto dvou drobných změn nelze dovodit záměr psát odlišnou propagandu pro různé země.

## Nejsilnější kontrola

Při prvním hledání jsem použil delší hypotézy odvozené od [madridského čtení 80262 od Tomáše Pavuka](https://github.com/JOPPA5/hcsolve/blob/c084970ef5513674bc1a6d67efb4688cb1223919/ciphers/hcp-409/SOLUTION.md). Madrid byl šifrován strojem Kryha. Pro obě další zprávy jsem hledal nové klíče pro ruční trojitou sloupcovou transpozici. Ve Stockholmu už první čitelné řešení dalo UVEDENYCH místo očekávaného SPOMENUTYCH.

V následném testu jsem ponechal jen začátek madridské hypotézy po slovo **POVSTANIE** včetně. [Program pro hledání klíčů](recover.cpp) nedostává délky klíčů, pořadí sloupců ani pokračování textu. Pro obě depeše zkouší stejné dvě verze začátku, s X za VOJSK a bez něj. Dokáže získat tytéž klíče. Jde o zpětný test po objevu, nikoli o předem registrovaný slepý pokus. Při vývoji jsem zkoušel různé délky nápovědy i parametry.

| Při hledání pomocí začátku zprávy | Stockholm | Bern |
|---|---:|---:|
| Shoda s použitou nápovědou | 118/120 | 114/119 |
| Druhý nejvyšší počet shod v kontrolním běhu | 44 | 46 |
| Znaků po konci nápovědy | 160 | 146 |
| Shodný začátek obou pokračování | 46 | 46 |

Bez jakékoli opravy vyjde v obou případech přesně toto pokračování.

```text
AKOPOMSTUZAZAVRAZDENIEPREZIDENTATISUAZATKNUTIE
```

Hned poté Stockholm čte SLOVVLADY a Bern VLADY. TISU lze dohledat i ručně. Od prvního písmene šifry počítáme od jedné, včetně deváté pětice a bez čísla v záhlaví. Stockholmské T, I, S, U leží na pozicích **4, 92, 47, 148**, bernské na **128, 8, 177, 237**.

Zpětné zašifrování kontroluje pořadí a úplnost přepisu. Každá invertibilní permutace umožňuje zpětný převod. Přesvědčivým důkazem pro tyto konkrétní klíče je souvislá slovenština daleko za koncem nápovědy, dvě různé sady klíčů a společné i rozdílné pasáže.

## Přesný výstup a klíče

Čísla jsou pořadové hodnoty napsané **nad fyzickými sloupci zleva doprava**. Text zapisujte po řádcích, poslední řádek ponechte neúplný. Nejprve čtěte shora dolů sloupec označený 1, potom 2 atd. Výsledek přepište po řádcích do další tabulky. Po třetí vrstvě vložte původní pomocnou skupinu za čtyřicáté písmeno. Při čtení jděte opačně. Výstup `order` v C++ je inverzní zápis, tedy seznam fyzických sloupců v pořadí čtení. Obě notace číslují od jedné.

**Stockholm** · X odděluje věty. V koncovém XXX nelze rozlišit tečku od výplně bez dalšího předpokladu.

```text
5 8 11 18 16 14 2 1 9 6 13 17 12 4 10 3 15 7
5 2 16 15 12 19 18 14 13 7 4 17 11 9 1 6 3 10 8
5 2 13 18 15 1 9 7 17 12 19 6 20 10 4 3 11 8 16 14

NASLOVENSKUNIETVOBECCSLALABOCESKYCHVCJSKX
SULENTLUPYZASKODNIKOVAZAVEDENISLOVACIKTORYMCESKIAGENTINAHOVORILIZEIDEOPOVSTANIE
AKOPOMSTUZAZAVRAZDENIEPREZIDENTATISUAZATKNUTIESLOVVLADYX
VSETKOOBYVATELSTVOSLOVENSKAOKREMUVEDENYCHCESKYOHAGENTOVJEZASAMOSTATNOSTX
OCISTENIESLOVENSKASADOKONYUJEXXX
```

**Bern** · V těle není žádné X. Zalomení řádků u obou zpráv slouží ke snadnějšímu čtení.

```text
4 8 16 13 5 1 9 3 10 17 12 6 15 11 14 2 7
4 18 14 11 9 3 2 12 15 8 1 19 13 16 5 7 10 6 17
4 14 9 2 7 16 13 15 3 10 6 17 20 11 8 19 5 12 18 1

NASLOVENSKUNIETVOBEECSLALEBACESKYEHVOJSK
SULEMTLUPYZASKODNLKOVAZAVEDENISLOVACIKTORYMCESKIAGENTINAHOVORILIZEIDEOPOVSTANIE
AKOPOMSTUZAZAVRAZDENIEPREZIDENTATISUAZATKNUTIEVLADY
VSETKOOBYVATELSTVOSLOVENSKAOKREMSPOMENUTYCHAGENTOVJEZASAMOSTATNOST
OCISTENIESLOVENSKASADOKONUUJE
```

### Opravy jen v čtenářské verzi

Všechny pozice počítám od jedné. Pozice v šifře zahrnuje i pomocnou skupinu. Záměny mohou pocházet od písaře nebo z dnešního čtení snímku. U záměn C/O a C/E je opatrnost zvlášť důležitá. Zdrojové přepisy zůstávají beze změny.

| Telegram | Otevřený text | Šifra | Pětice | Doslova → čtení |
|---|---:|---:|---|---|
| 80268 | 26 | 48 | 10 RSAJH | ALABO → ALEBO |
| 80268 | 37 | 141 | 29 CSNEC | VCJSK → VOJSK |
| 80268 | 223 | 234 | 47 NCAOR | CESKYOH → CESKYCH |
| 80268 | 274 | 264 | 53 OLNYS | DOKONYUJE → DOKONCUJE |
| 80264 | 20 | 167 | 34 DEAKL | VOBEE → VOBEC |
| 80264 | 28 | 228 | 46 AIALY | ALEBA → ALEBO |
| 80264 | 34 | 195 | 39 NELKE | CESKYEH → CESKYCH |
| 80264 | 45 | 134 | 27 EIKMN | LEM → LEN |
| 80264 | 58 | 116 | 24 LESPB | ZASKODNLKOV → ZASKODNIKOV |
| 80264 | 262 | 187 | 38 IUVYR | DOKONUUJE → DOKONCUJE |

## Reprodukce

Z této složky stačí pro kontrolu obou řešení Python 3.9 nebo novější, bez dalších knihoven. Druhý příkaz vytvoří mapu všech 545 písmen. [Předpočítaná mapa](positions.csv) uvádí také původní skupinu, index ve skupině, opravu a příznak, zda je znak za koncem nápovědy.

```sh
python3 verify.py
python3 verify.py --csv > /tmp/positions.csv
diff positions.csv /tmp/positions.csv
```

Pro nové hledání klíčů z přepisů použijte C++17. OpenMP je volitelné. Kontrolní běh proběhl s GCC na x86-64. Pořadí slabých výsledků může záviset na numerice.

```sh
g++ -std=c++17 -O3 -march=native -fopenmp recover.cpp -o recover
./recover < 80268.txt
./recover < 80264.txt
python3 verify.py --solver ./recover
```

Poslední příkaz zopakuje obě hledání a zkontroluje nalezené permutace i doslovné výstupy. Soubor [verify.py](verify.py) obsahuje řešení a pro každý přepis kontrolní součet SHA-256 po normalizaci konců řádků. Nezávisle řadí indexy při šifrování a skládá sloupce při dešifrování. Prověřuje také všechna možná vyjmutí jedné pětice při pevném klíči.

## Jak jsem získal klíče

1. **Rámec zprávy.** V [srpnové 80226](https://github.com/JOPPA5/hcsolve/blob/main/ciphers/hcp-393/work/transcription.txt) je OTGSB osmá, v [zářijové 80259](https://crypto.hcportal.eu/dashboard/cryptograms/408) devátá. Ve druhém případě po vyjmutí OTGSB proti předloze chybí A a přebývají čtyři X. [Opakování 80266](https://crypto.hcportal.eu/dashboard/cryptograms/412) nepřináší jiný nezávislý klíč. Devátou pozici jsem proto otestoval u obou zářijových telegramů. Obecné pravidlo pro každý měsíc tím prokázáno není.
2. **Historický model.** E. Antal, P. Zajac a O. Grošek, [Diplomatic Ciphers Used by Slovak Attaché During the WW2](https://ep.liu.se/ecp/171/004/ecp2020_171_004.pdf), HistoCrypt 2020, s. 22–23 a obr. 5, popisují systémy R/XQ. Použil jsem tři sloupcové transpozice se stejnou první pořadovou hodnotou a šířkami 16 až 22 včetně. Obě těla jsou delší než uváděný limit 250 pro R. [Vojenská história](https://www.vhu.sk/data/att/178/20273.07b25c.pdf), s. 97, pozn. 17, dokládá změny parametrů. Matematický postup je reprodukovatelný. Přesný název varianty, úplná tabulka pomocných skupin ani způsob distribuce klíčů z něj neplynou.
3. **Prohledání.** Dvě přípravy textu × 5 929 možností šířek a společného začátku dávají 11 858 nastavení na depeši. Uvnitř každého nastavení jde o heuristiku. Pro každou vrstvu sleduji, který fyzický sloupec mohl být přečten jako kolikátý a kolik delších sloupců mu předcházelo. Tím je určen začátek úseku na výstupu. Dopředný a zpětný průchod sečtou váhy možných rozdělení, opakované převažování potlačí vícenásobné použití sloupce. Pravděpodobnosti písmen se přenášejí z obou konců přes prostřední vrstvu. Při předání zprávy se vynechá lokální příspěvek příjemce.
4. **Vyhodnocení.** V každé z 22 iterací sestavím z vah tři skutečné permutace a porovnám začátek dešifrovaného textu se zadanou nápovědou. Nejvyšší počet shod rozhoduje. Toto není vyčerpávající zkouška všech klíčů ani důkaz jejich matematické jednoznačnosti.

## Prameny a meze závěru

- [Obálka Stockholmu](https://api.hcportal.eu/media/1149/conversions/27061655400654-large.jpg) a [obálka Bernu](https://api.hcportal.eu/media/1140/conversions/44411655400642-large.jpg). Bern potvrzují obálka i adresa na telegramu přes nekonzistentní popis v katalogu. Záhlaví čtu jako 7285 a 3370. Druhé nelze mechanicky rozdělit na předponu a délku 270. Do výpočtu vstupují všechny viditelné pětice. [Původní tabulka četností](experiments/original/ref) vznikla z jiných pracovních přepisů.
- [Cyphersolver č. 5489](https://cyphersolver.com/solve/5489.html) seskupuje čtyři depeše. K 12. 12. 2026 ukazoval [registr HCPortal pro 8026](https://ai.hcportal.eu/register/?sort=&dir=asc&q=8026&agents=all&extent=all&size=10&page=1#register) pouze madridské řešení. To samo o sobě nezaručuje světové prvenství.
- Zprávy 80263 a 80267 se podařilo otevřít až po prvních experimentech s krátkou dvojicí. [Předběžné pokusy](long/exploration.md) a [testy obou depeší najednou](long/pair/README.md) ukazují, proč byl důležitý nález další sady klíčů.

Pro ověření této čtveřice z adresáře projektu stačí spustit obě kontroly. Bez parametru `--solver` se ověří známé klíče. Přepínač navíc provede jejich nové hledání podle popsaných nápověd.

```sh
g++ -std=c++17 -O3 -march=native -fopenmp recover.cpp -o /tmp/mzv-recover
python3 verify.py --solver /tmp/mzv-recover
python3 long/verify_long.py --solver /tmp/mzv-recover
python3 bern-august/verify_august.py
```
