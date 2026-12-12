# Jak se podařilo otevřít Bern 80263

## První vodítko poskytla jiná sada tabulek

[Krátká bernská zpráva 80264](../../README.cs.md) z 10. září 1944 má záhlaví čtené jako 3370 a počátek 4. Přenos jejích tří tabulek na [80226 ze 7. srpna](../../bern-august/README.md) se záhlavím 3100 vyšel po otočení na počátek 2. Začínají-li oba číselné údaje trojkou, má smysl hledat tutéž sadu i ve starších zprávách. Zbytek záhlaví 3370 neodpovídá přesně počtu viditelných znaků. Spoléhám proto na čitelný výsledek přenosu.

U [75261 z 9. září 1943](https://crypto.hcportal.eu/dashboard/cryptograms/311) čtu 395. Z [přepisu](75261.txt) [šifrového listu](https://api.hcportal.eu/media/865/conversions/52561655399453-large.jpg) odstraním devátou skupinu OTGSB. Použiji všechny tři klíče pro 80226 bez jakékoli změny. Vyjde

```text
MACHPOSLEAUTODOVIEDNEXKIRSCHBAUMDENESTEKURRERSKOUPOSTOU
BICYKLOVEPNEUMATIKYPREMACHOVHOSYNAN
```

[Dochovaný rukopis](https://api.hcportal.eu/media/866/conversions/46721655399455-large.jpg) skutečně mluví o autě do Vídně a pneumatikách pro Machova syna. Doslovný výstup obsahuje DENESTE a KURRERSKOU, podle smyslu DONESTE a KURIERSKOU. Závěrečné N může být výplň. Obsah tohoto telegramu už byl veřejně dostupný. Kontrola dokládá použitelnost daných tabulek napříč roky.

## Druhou sadu jsem získal ze zprávy 75211

Pro cílový Bern 1440 jsem proto hledal bernské záhlaví začínající jedničkou. Našel jsem [75211 z 19. července 1943](https://crypto.hcportal.eu/dashboard/cryptograms/289) se záhlavím 1175, [šifrovým listem](https://api.hcportal.eu/media/800/conversions/93641655399374-large.jpg) a [dobovým strojopisem](https://api.hcportal.eu/media/801/conversions/40121655399375-large.jpg). Po vyjmutí sedmé pětice OTGSB zbude ze [175 znaků](75211.txt) celkem 170.

Strojopis pojednává o jednání s mužem označeným ve strojopisu jako „Boerlom“ a chystané delegaci do Berlína. Při průzkumu jsem zkoušel různé zápisy oslovení, zkratek a teček, váhy písmen i posuny částí textu. První úspěch nastal při vynechání prvních 23 pozic z nápovědy a posunu posledního úseku. Program doplnil mimo jiné POLYAKOVI X MIN X NAR X OBR X a konec STOP. Přímý převod všech teček na X nefungoval.

Při následné kontrole jsem vyzkoušel 32 variant s [programem na hledání klíčů](../../recover.cpp). Stačí i dvojice v [clues()](check.py). Vychází z dobového strojopisu, po DELEGACIA vynechává oddělovač a po TEL zkouší obě možnosti. Program nedostává pořadí sloupců, šířky ani společný počátek. Lepší z variant má 127 shod ze 166 písmen. Druhý nejlepší výsledek z 11 858 nastavení měl 52 shod. Počet shod se týká přímého srovnání s připravenou nápovědou. Stačí chybějící písmeno a celé následující slovo se porovnává v nesprávné poloze.

Výsledek z šifry, jen se zalomením řádků

```text
POLYAKOVIXMINXNARXOBRXMAPONUKYZBERLINAX
POICHPRESKUMANIASIZADVATYZDNEPOJDEDOBERLINADELEGACIAX
PREJEDNAJVECSBOERLOMTAKABYONNATELXPOZIANIESASESIELSNASOUDELEGACIOUVBERLINESTOP
```

U skupiny 11 jsem při zvětšení změnil ANIYE na ENIYE. Varianta A by dala SASASIEL místo SASESIEL. Strojopis má „sa sišiel“. Šifra navíc obsahuje POZIANIE místo POZIADANIE. Čísla nad fyzickými sloupci ve směru šifrování vyšla takto

```text
2 19 13 14 8 12 1 4 17 15 21 20 3 6 7 9 10 18 16 11 5
2 3 10 13 18 15 11 16 12 4 9 6 14 17 19 1 7 5 8 20
2 1 5 7 12 16 19 4 14 10 8 17 13 18 15 3 6 9 11
```

## Zkouška na cílovém telegramu

U [80263](../80263.txt) jsem odložil devátou skupinu HIUAO. Pro každý společný počátek od 1 do 19 jsem cyklicky otočil všechny tři řádky, aby dané číslo leželo v každém řádku vlevo. Pořadí tabulek zůstalo stejné. Při počátku **3** vyšlo [souvislé čtení celé depeše](../README.md). Je to jediná z 19 rotací končící slovem POKRACUJEM. Tuto podmínku používám zpětně ke kontrole výběru.

Není potřeba znát jedinou větu ze září 1944, aby se dalo zopakovat otevření Bernu. Předpoklad, že HIUAO a OTGSB nutně používají společnou neměnnou převodní tabulku pro všechna čísla klíčů, by vedl k chybě. Rozhodla zkouška všech společných počátků.

[Ověřovací skript](../verify_long.py) kontroluje přepisy pomocí SHA-256, tabulky, doslovné výstupy a zpětné zašifrování. S přepínačem `--solver` se klíče pro 75211 a 80267 počítají znovu jen z přepisů a dvou nápověd na zprávu. Vstup programu očekává technickou skupinu na devátém místě, proto do něj po oddělení sedmé skupiny v 75211 vložím tuto skupinu na deváté místo. Pořadí 170 písmen těla se přitom nemění. Kontrola originálu ji vždy vrací na sedmé místo.
