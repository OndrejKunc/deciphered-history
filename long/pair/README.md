# Pátrání po telegramu pro třetí adresu a společné luštění

Toto je záznam prvních dvou cest k řešení. **[Obě depeše jsou nyní rozluštěné](../README.md).** Klíč pro Bern nakonec poskytla zpráva z roku 1943. Následně jsem mohl využít část jednoho textu ve druhém. Následující pokusy dokážou ve vybraných případech využít podobnost textů. Krátká dvojice 80264 a 80268 slouží jako kontrola, protože už známe její klíče a přesný výstup včetně chyb.

## Další adresát

V [katalogu HCPortal](https://crypto.hcportal.eu/dashboard/cryptograms) jsem při filtru data `1944.09` našel 22 záznamů, položky 404 až 424 a 490. Mezi nimi ani při samostatném hledání čísel 8026 nebyly 80260 a 80261. Tato mezera zůstává nevysvětlená. Nelze z ní vyvozovat, co tyto dvě položky obsahovaly nebo komu patřily.

| Madridská stopa | Výsledek porovnání |
|---|---|
| [80256](https://crypto.hcportal.eu/dashboard/cryptograms/406) | Rozpočet |
| [80262](https://crypto.hcportal.eu/dashboard/cryptograms/409) | [Čtení Tomáše Pavuka](https://github.com/JOPPA5/hcsolve/blob/main/ciphers/hcp-409/SOLUTION.md) se osvědčilo jako předloha krátké dvojice |
| [80269](https://api.hcportal.eu/media/1153/conversions/55371655400658-large.jpg) | Pokyny k jednání se zámořskými Slováky |
| [80286](https://crypto.hcportal.eu/dashboard/cryptograms/423) | Odpověď na žádost o subvenci |

[Bernská 80266](https://api.hcportal.eu/media/1143/conversions/77971655400643-large.jpg) opakuje [80259](https://api.hcportal.eu/media/1134/conversions/58651655400631-large.jpg) o švýcarské ochraně zájmů v Rumunsku, Bulharsku a Finsku. [80281 z 21. září](https://api.hcportal.eu/media/1168/conversions/68871655400679-large.jpg) zmiňuje vydávání bulletinu. Odtud by se mohl dochovat další text, souvislost s našimi dvěma depešemi doložena není. [Inventář osobního fondu J. M. Kirschbauma](https://www.minv.sk/swift_data/source/verejna_sprava/slovensky_narodny_archiv/archivne_pomocky/Jozef_Marian_Kirschbaum_1913-2000-inventar.pdf#page=16) popisuje vyčlenění 0,5 běžného metru písemností bernského vyslanectví. Konkrétní čísla 80263 a 80267 tím nedokládá.

U Stockholmu dalo hledání přes všechna pole při zapnutých plných filtrech na výraz `Stock` deset položek MZV, všechny z roku 1944. U Bernu vedlo rozšíření hledání do roku 1943 k [ověření opakovaného použití klíče](../bern/README.md). Dalším výsledkem je samostatné [čtení 80226](../../bern-august/README.md). Katalog nepokrývá nutně celý dochovaný fond.

## Hledání shod ve všech otočeních známých klíčů

[match.cpp](match.cpp) vezme vždy jednu ze tří sad klíčů z 80264, 80268 a 80279, zkusí všech šest pořadí vrstev a nezávislá otočení každé vrstvy. Pro každou stranu vyjde 120 840 možností. Každý dvanáctipísmenný úsek zapíše přesně jako číslo v soustavě o základu 26. Po seřazení hledá shodné úseky a prodlouží je až po první odlišný znak. Tím porovná obsah 14 602 305 600 možných dvojic bez vyhodnocování každé zvlášť.

| Dvojice | Shodné dvanáctice včetně překryvů | Samostatné úseky | Nejdelší shoda |
|---|---:|---:|---:|
| Kontrola | 693 | 87 | 107 písmen |
| Dlouhé depeše | 11 | 9 | 13 písmen |

U kontroly se obě správné sady vyskytovaly mezi zkoušenými klíči. Bez zadání obsahu zvítězilo jejich správné pořadí a natočení. Úsek začíná na 59. a 60. místě. Při tomto omezení na staré klíče u dlouhé dvojice nejdelší společný úsek nedává smysl. Tato zkouška nic neříká o klíčích mimo vymezený soubor.

## Hledání neznámých klíčů

[joint.cpp](joint.cpp) mění sloupce šesti tabulek simulovaným žíháním a pravidelně zarovnává obě čtení s možností mezer. Současně hodnotí slovenštinu. Kontrola se skrytou jednou vrstvou na každé straně při 128 startech a 12 000 krocích obnovila všech 545 písmen. Při ponechání jen známých šířek stejný postup selhal i na této kontrole.

Na dlouhé dvojici jsem vyzkoušel pět režimů, každý s 1 536 starty po 28 000 krocích. Nejdelší přesné souvislé shody v zarovnání vítězných kandidátů byly v pořadí režimů 4, 3, 3, 4 a 5 znaků.

1. Náhodná výchozí sada známých tabulek, náhodný společný počátek pro každou zprávu.
2. Náhodné šířky 16 až 22 a náhodná pořadí.
3. Šířky z krátké dvojice a náhodná pořadí.
4. Výchozí klíče z krátké dvojice s jednou nahrazenou vrstvou na každé straně.
5. Náhodné šířky a omezený počátek pro Bern. Hodnoty 8, 11 a 21 vycházejí z hypotézy společné převodní tabulky pro GSBRK, OTGSB a HIUAO při prvních dvou počátcích 4 a 2. Písmeno O na konci by muselo značit dvojku. Čtení 80263 při počátku 3 tuto zúženou volbu vyvrací. Postup převodu popisují [Antal, Zajac a Grošek, str. 22–23](https://ep.liu.se/ecp/171/004/ecp2020_171_004.pdf).

## Sdílení pravděpodobností písmen mezi dvěma depešemi

[bridge.cpp](bridge.cpp) pracuje s hypotézou o šířkách, počátcích a zarovnání společné pasáže. Využívá stejné vrstvy jako [samostatný program](../../recover.cpp). Během 35 kol si obě strany posílají odhady jednotlivých písmen. Váha 0,75 znamená, že druhá strana přispívá třemi čtvrtinami k odhadu v neznámé části zarovnaného úseku. Váha nula obě hledání oddělí.

Na krátké dvojici jsem zadal správné šířky, počátky, posun o jeden znak a prvních 100 a 101 písmen připravených z Madridu. Vazba sahala do 165. bernského znaku. Samostatně vyšel přesně Bern a jen 26 správných pozic Stockholmu. Po propojení souhlasilo všech 265 i 280 pozic. Jde o zpětnou kontrolu.

Na syntetických dvojicích délky 435 a 455 jsem do druhého textu vložil za pozici 300 dvacet znaků. Každou kopii jsem na devíti místech poškodil záměnou písmene. Algoritmus dostal správné šířky, společné počátky a zarovnání. Tabulka udává počet dokonale obnovených dvojic včetně chyb ve 25 stejných případech pro každou variantu. Úryvky jsou ze stejného korpusu jako jazykový vzorek, tento test pravděpodobností jazykový model nepoužívá.

| Zadaný začátek na každé straně | Odděleně | Propojeně |
|---:|---:|---:|
| 0 | 0 | 0 |
| 80 | 0 | 4 |
| 100 | 0 | 9 |
| 120 | 3 | 12 |
| 140 | 9 | 19 |
| 160 | 12 | 21 |
| 185 | 16 | 22 |
| 210 | 21 | 22 |

U 80263 a 80267 jsem zkusil čtyři hypotézy. Jednu bez nápovědy, jednu s počátkem 80262 a dvě s úryvky 80279. Každá používá 1 260 kombinací šířek a počátků, celkem 5 040. Žádná neposkytla čitelné pokračování. Úspěšnost umělých pokusů nelze přepočítat na pravděpodobnost rozluštění těchto zpráv.

## Reprodukce

Z tohoto adresáře, s Pythonem 3.9 nebo novějším a g++ s OpenMP. Pro porovnání dvanáctic je vhodné mít alespoň 3 GB volné paměti. Volba `--only bridge` spustí jen poslední metodu, `--text` přidá i nečitelné výsledky. Bez `--full` se vynechají delší výpočty na cílovém páru u druhé a třetí metody. U heuristik závisí číselné výsledky také na překladu a aritmetice počítače.

```sh
curl -fsSL https://raw.githubusercontent.com/UniversalDependencies/UD_Slovak-SNK/r2.15/sk_snk-ud-dev.conllu -o /tmp/sk_snk-ud-dev.conllu
for f in match joint bridge
do
  g++ -std=c++17 -O3 -march=native -Wall -Wextra -fopenmp "$f.cpp" -o "/tmp/$f"
done
python3 run.py --bin-dir /tmp --corpus /tmp/sk_snk-ud-dev.conllu --full --text
```
