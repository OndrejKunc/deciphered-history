# Bern a Stockholm o Benešovi a povstání, září 1944

**Obě depeše jsou rozluštěné.** Ministerstvo nařizuje informovat domácí činitele a zahraniční zástupce. Vysvětluje jim povstání jako akci vyvolanou Benešovými agenty pro obnovu ČSR. Je to výklad Tisova režimu určený k šíření. Samotné obvinění z dokumentů ověřit nelze. Pod oběma šiframi je jméno Polyák.

| Adresát | Záznam | Originál | Přepis | 9. pětice | Délka se skupinou a bez ní |
|---|---|---|---|---|---:|
| Bern, 10. 9. 1944 | [80263](https://crypto.hcportal.eu/dashboard/cryptograms/410) | [obálka](https://api.hcportal.eu/media/1138/conversions/56461655400639-large.jpg) · [šifra](https://api.hcportal.eu/media/1139/conversions/68451655400638-large.jpg) | [80263.txt](80263.txt) | HIUAO | 440 / 435 |
| Stockholm, 11. 9. 1944 | [80267](https://crypto.hcportal.eu/dashboard/cryptograms/414) | [obálka](https://api.hcportal.eu/media/1147/conversions/68521655400652-large.jpg) · [šifra](https://api.hcportal.eu/media/1148/conversions/46031655400650-large.jpg) | [80267.txt](80267.txt) | QDBNZ | 460 / 455 |

Záhlaví čtu jako 1440 a 6460. Přepisy pětipísmenných skupin jsou beze změn oproti verzi před rozluštěním. Jejich kontrolní součty jsou v [analyze.py](analyze.py). Nejsou v nich adresy, podpisy ani číselné hlavičky. Devátou skupinu v Bernu lze na průklepu číst i jako HLUAO. Na otevřený text to nemá vliv, protože při dešifrování se tato skupina vyjímá.

**Oba telegramy končí doslova POKRACUJEM.** [Čísla 80264 a 80268](../README.cs.md) vždy následují hned po těchto zprávách pro stejnou adresu téhož dne. Začínají popřením přítomnosti československých nebo českých vojsk na Slovensku. Datum, adresa, číslování a obsah silně podporují čtení obou dvojic jako prvních a druhých částí jednoho sdělení. Slovo POKRACUJEM samo číslo dalšího telegramu neudává.

## Čtenářské znění

Doplňuji mezery, interpunkci a diakritiku. TRI JEDNA přepisuji jako 31. U každé zprávy opravuji šestnáct písmen. Podrobnosti jsou v [tabulce každého znaku](positions.csv) a v [doslovném výstupu s opravami](doklad.md). Ponechávám i některé neobvyklé dobové tvary a nejasnosti. Níže je vždy přepis toho, co sděluje ministerstvo.

### Bern · 80263 · 10. září 1944

> Reuter 31. august hlási. Čsl. vláda Londýn žiadala pomoc spojencov pre čsl. jednotky na Slovensku a že české vojská na Slovensku sú v spojení s čsl. londýnskou vládou.
>
> Informuj domácich činiteľov a cudzích zástupcov, že obnovenie ČSR nemá skoro zástancov ani na strane anglo-USA, ani ruskej.
>
> **Beneš**, aby dokázal, že slov. národ nie je spokojný so svojím samostatným štátom, o ktorého prosperite aj spojenci majú presné zprávy, musel svojimi agentmi bezpodmienečno vyvolať u nás záškodnícke hnutie za obnovu ČSR.
>
> **Pokračujem.**

### Stockholm · 80267 · 11. září 1944

> Reuter 31. august hlásil. Československá vláda Londýn žiadala pomoc spojencov pre čsl. jednotky na Slovensku. Že na Slovensku sú české vojská a že sú v spojení s čsl. londýnskou vládou.
>
> Informuj domácich činiteľov a cudzích zástupcov, že obnovenie ČSR nemá skoro zástancov ani na strane anglo-USA, ani ruskej.
>
> **[B]eneš**, aby dokázal, že slov. národ nie je spokojný so svojím samostatným štátom, o ktorého prosperite aj spojenci majú presné zprávy, musel svojimi agentemi bezpodmienečne vyvolať u nás záškodnícke hnutie za obnovenie ČSR.
>
> **Pokračujem.**

### Co je přímo v šifrách

- **BENES** je v Bernu bez jediné opravy na pozicích 245–249. Písmena pocházejí z pozic 332, 398, 296, 393 a 412 v původním přepisu včetně indikátoru. Ve Stockholmu vychází na pozicích 262–266 **TENES**. Oprava T na B vychází z bernské verze. Stockholmské T je třetí znak 19. pětice RETUB.
- **INFORMUJ**, **ZASKODNICKEHNUTIE** a **POKRACUJEM** vyjdou celé bez oprav na obou adresách. Bern má na konci OBNOVU, Stockholm OBNOVENIE. V prvním odstavci Stockholm rozepisuje ČESKOSLOVENSKÁ a mění slovosled.
- V Bernu vychází ANGLONSA, ve Stockholmu ANGLOUSA. Zápis „anglo-USA“ je navržené členění druhé varianty. Formu BEZPODMIENECNO v Bernu a AGENTEMI ve Stockholmu ponechávám, protějšky mají BEZPODMIENECNE a AGENTMI. U Stockholmu čtu R po VLADOU jako oddělovač X podle Bernu. Příčinu každé jednotlivé odchylky nedokážeme určit. Některé vznikly možná už při šifrování, jiné při čtení průklepu.
- Podle úvodu jde o reakci na zprávu připisovanou agentuře Reuter k 31. srpnu. [Americký diplomatický telegram z Londýna z 31. srpna 1944, FRUS III, dok. 462](https://history.state.gov/historicaldocuments/frus1944v03/d462) nezávisle zaznamenává, že Jan Masaryk požádal o americkou podporu povstání a zmínil obdobný postup u britské a sovětské vlády. Dokládá tuto žádost. Sdělení agentury v přesném znění jsem neověřil. Tvrzení o Benešově úmyslu pochází z části následující po pokynu INFORMUJ.

## Rekonstrukce klíčů

### Bern nebylo nutné odhadovat podle obsahu

Zjištění, že se [bernské tabulky používaly opakovaně](../bern-august/README.md), umožnilo hledat v jiném ročníku. U [75211 z 19. července 1943](bern/README.md) je vedle šifry uložen i otevřený text. Získal jsem z něj tři permutace o šířkách **21, 20, 19**. Po otočení každého řádku z počátku **2** na **3** vyšlo všech 435 písmen 80263. Neměnil jsem žádné jednotlivé sloupce a pro tuto zprávu jsem nezadal žádnou nápovědu z roku 1944.

### Stockholm lze otevřít bez zadání jména

Při objevu jsem zkoušel různě dlouhé a posunuté části bernského čtení. Přímý přenos celého textu od začátku nevyšel. Pomohla třetí věta oddělená X, přesněji pasáž začínající BENES. Při prvním úspěchu jsem posunul čtenářsky upravený úsek délky 180 o **17 písmen** dále do Stockholmu a zkoušel počátek 4. V tomto běhu vyšlo přímo 119 shod ze 180. Na místě, kde bernská verze má AGENTMI, vychází ve Stockholmu AGENTEMI. Vložené E posouvá zbytek srovnání. Výsledkem byla čitelná zpráva včetně odlišně formulovaného úvodu.

Při následném testu jsem ponechal jen část **neupraveného** Bernu za jménem, od pozice 250 do 357 nebo do 364. Do Stockholmu jsem ji umístil od pozice 267. Pořadí sloupců, šířky a počátek si program hledá sám. Jde o zpětný test se známým posunem, vybraný po průzkumu více variant.

| Hledání | Zadaná nápověda u vítěze | Shody | Druhý výsledek | Šířky | Počátek |
|---|---|---:|---:|---|---:|
| 75211 | Strojopis z roku 1943 | 127/166 | 52 | 21, 20, 19 | 2 |
| 80263 | Bez nápovědy, přenos 75211 | — | — | 21, 20, 19 | 3 |
| 80267 | 108 písmen z 80263 | 100/108 | 37 | 19, 18, 20 | 4 |

Na každé ze dvou hledání připadají dvě nápovědy a 5 929 možností šířek a počátku. Uvnitř každé možnosti program vybírá permutace heuristicky. Druhý výsledek je počet shod dalšího kandidáta z tohoto běhu. Chybějící znaky se do skóre nezapočítají.

Ve Stockholmu je **347 písmen mimo vítěznou nápovědu**, včetně úvodní zprávy o Londýně a závěrečného slova. Zde jsou porovnávané úseky před opravami v pořadí Bern, Stockholm.

```text
ABYDOKAZALZESLOVNARODNIEJESPOKOJNYSOSVOYIMSAMOSTATNVMSTATOMOKTOREHOPROSPERITEAJSPOJENCIMAJUPRESNTZPRAVYMNSEL
ABYDOKAZALZESLOVNARODNIEJASPOKOJNYSOSVOJIMSAMOSTETNYMSTETOMOKTOREHOPROSPERITEAJSPOJENCIMAJUPRESNEZPZAVYMUSEL
```

[Tabulky, doslovné výstupy a všech 32 úprav](doklad.md) jsou čitelné i bez spouštění programů. Nejsilnější kontrolou je přenos mezi roky a čitelnost nezadaných pasáží. Zpětné zašifrování navíc ověřuje správnost zápisu klíčů a převodů. Samo o sobě by fungovalo s jakoukoli platnou permutací. Výsledek neprokazuje světové prvenství.

## Ověření

Z adresáře tohoto dokumentu lze spustit [kontrolu](verify_long.py) pomocí Pythonu 3.9 nebo novějšího bez dalších balíčků. Druhý běh také znovu vyhledá klíče. [Bernské](80263.txt) a [stockholmské skupiny](80267.txt) se čtou s kontrolou SHA-256. Každý zpětný převod používá doslovná písmena. Po vrácení devátých pětic vyjde 440/440 a 460/460 znaků.

```sh
python3 verify_long.py --csv /tmp/positions.csv
cmp positions.csv /tmp/positions.csv
g++ -std=c++17 -O3 -march=native -fopenmp ../recover.cpp -o /tmp/mzv-recover
python3 verify_long.py --solver /tmp/mzv-recover
python3 ../verify.py --solver /tmp/mzv-recover
```

Dřívější [statistická analýza včetně kontroly 80279](exploration.md) i [hledání třetího adresáta a společné luštění](pair/README.md) zachycují, které cesty před objevem klíčů selhaly. [Strojově čitelná data](readings.json) používají pořadová čísla sloupců zleva doprava v pořadí šifrování.
