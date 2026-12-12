# Dopis pro Napoleona a opavský telegram

**Větší odborný potenciál má zatím dopis č. 131.** Opava je přesvědčivější v jedné užší otázce, která konkrétní historická událost asi odpovídá zprávě. Oba výsledky jsou dílčí. U žádného nemáme nezávislý úplný otevřený text cílové zprávy.

| Hledisko | Châtillon, 25. února 1814 | Opava, 7. července 1904 |
|---|---|---|
| Co bylo známo předem | Autor, adresát, datum, okolnosti kongresu i otevřená zmínka o odchodu rakouské stráže směrem na Langres | Úřady, datum, poznámka o vyřízení a čtyři německá slova |
| Co přidává rekonstrukce | Pravděpodobný způsob sběru zpráv, časová osa cesty místního informátora, zprávy o přesunech a očekávání v Langres | Pravděpodobná cesta saského korunního prince s dětmi přes Vrútky do Tater |
| Nezávislá opora | Zprávy o ústupu trénu a přípravě ubytování v Langres, různé dobové texty o stejných městech | Dobový tisk uvádí konkrétní cestu, rodinu, trasu a shodný den vyřízení |
| Co zůstává nejslabší | Přesné znění, dvě hodiny, jména, některé směry, funkce a počty. Chybí přímá kontrola fotografií. | Poslední tři skupiny po *ersuche*, přesný cíl a stále neověřená totožnost použitého klíče |
| Co by potvrdilo skutečný přínos | Shoda nového klíče s dalším dobovým rozluštěním, zejména s párem z blízkého data, nebo dochovaný koncept | Odpovídající úřední tabulka, další paralelní telegram nebo zpráva o vyřízení stejné věci |

## Proč nelze porovnávat procenta rozluštění

Znovu jsem ověřil [veřejnou verzi Opavy](https://github.com/OndrejKunc/opava-telegram-1904/tree/145bf56b29fdf26692499796dffe951bc6a510ca). Všech osm kontrol včetně reprodukce přepisů prošlo. Šest navržených slov pokrývá 30 z 52 číselných pozic. V jednom testu přežije 20 kombinací i po odebrání kontrolního telegramu z roku 1915. V č. 131 mají návrhy A a B 385 pozic ze 465, některé závisejí na společné hypotéze. Oba výpočty hodnotí odlišné věci.

Srovnatelnou vlastností je výskyt čísla v jiném textu s dochovaným překladem. Pro toto měření nepoužívám žádný navržený překlad ani preferované varianty A a B. Nejednoznačné pozice konsenzu nahradím mezerou. U každé zbývající pozice zjišťuji, zda se **její číslo** objevuje v kontrolním materiálu. Opakování téhož čísla v cíli se počítá po pozicích.

| Metrika | 1814 | 1904 |
|---|---:|---:|
| Pozice v cílové šifře | 465 | 52 |
| Použitelné pozice pro srovnání | 440 | 52 |
| Různá čísla v použitelných pozicích | 229 | 41 |
| Použitelné pozice v kontrolních zprávách | 1 379 | 28 |
| Cílové pozice s číslem přítomným v kontrolách | 357 (81,1 %) | 12 (23,1 %) |
| Různá čísla přítomná v obou částech | 170 | 8 |
| Pozice s opakováním jen uvnitř cíle | 42 | 12 |
| Pozice bez jakéhokoli opakování | 41 | 28 |

**Je to převážně výhoda objemu podkladů.** Z dopisů č. 130 a 170 jsem vybral všech 152 souvislých oken po 28 jednoznačných skupinách, stejně dlouhých jako celý kontrolní telegram z roku 1915. Medián byl 34 z 440 míst (7,7 %), maximum 50 (11,4 %). U Opavy je to 12 z 52 (23,1 %). Krátké srovnání v Opavě tedy nabízí poměrně hustou síť vazeb. Okna se překrývají, nejde o 152 nezávislých pokusů. Tento popis neměří spolehlivost překladů, shoda čísla sama nezaručuje ani shodu významu.

## Historické hodnocení

Nejzajímavější je zde rozdíl mezi tím, co se stalo, a tím, jak rychle o tom mohl francouzský vyjednavač získat zprávu. Pokud se čtení potvrdí, lze na jediném dokumentu oddělit informaci od vyjednavačů, odpověď vyslýchaného postiliona, cestu místního informátora i očekávání obyvatel. Zpráva o tom, že se v Langres chystal nocleh pro panovníky, není potvrzením jejich příjezdu. Nezjistil jsem novou mírovou podmínku, dosud neznámou bitvu ani důkaz, že tato zpráva ovlivnila Napoleonovo rozhodnutí.

V Opavě známe pravděpodobnou událost z novin. Nové by bylo její spojení s policejním telegramem, zejména pokud by se podařilo doložit konkrétní pokyn. Pro českého čtenáře je příběh přístupnější také proto, že [snímky původního telegramu byly zveřejněny](https://www.novinky.cz/clanek/veda-skoly-telegram-odeslany-policii-za-cisare-pana-nejde-precist-archivari-nerozlousknou-sifru-40546597). U Caulaincourta [veřejný výchozí projekt](https://cyphersolver.com/caulaincourt1814.html) dosud hlásí jen fragmenty. Úplný opis ani jistotu historického prvenství jsem nezískal.

[Historické prameny pro č. 131](PROOF.md) · [Nová kontrolní místa](ROUND3.md) · [Opavské novinové a archivní prameny](https://github.com/OndrejKunc/opava-telegram-1904/blob/145bf56b29fdf26692499796dffe951bc6a510ca/SOURCES.md) · [Protipříklady k Opavě](https://github.com/OndrejKunc/opava-telegram-1904/blob/145bf56b29fdf26692499796dffe951bc6a510ca/RESULTS.md)

## Opakování výpočtu

Otisky obou opavských datových souborů jsou v [samostatném protokolu](opava-check.txt). Je-li vedle složky tohoto projektu složka opava-telegram-1904 z uvedené revize, lze měření zopakovat takto.

```sh
python3 ../opava-telegram-1904/verify.py
python3 parallels.py --opava ../opava-telegram-1904/data
```
