# Předběžné testy a kontrolní depeše 80279

Tyto testy zachycují stav před nalezením klíče z července 1943. [Obě dlouhé depeše jsou již rozluštěné](README.md). [Společné hledání](pair/README.md) doplňuje pokusy popsané níže.

## Proč hledat společnou předlohu

Sloupcová transpozice zachovává počty písmen. Pro každé písmeno vezmu menší z obou počtů a sečtu je. Tím dostanu nejvyšší možný počet spárovaných písmen při libovolném přeskupení. Pořadí slov se tak úplně ztrácí.

| Srovnání | Spárovatelná písmena | Zbývá vlevo / vpravo | Podíl stejně blízkých nebo bližších náhodných rozdělení |
|---|---:|---:|---:|
| 80263 a 80267, celé přepisy | 428 | 12 / 32 | 0,00000731 |
| 80263 a 80267, bez 9. skupin | 422 | 13 / 33 | 0,00001529 |
| 80264 a 80268, známé varianty téhož sdělení, bez 9. skupin | 259 | 6 / 21 | 0,00000030 |
| 80263 a 80279, bez 9. skupin | 363 | 72 / 22 | 0,165 |
| 80267 a 80279, bez 9. skupin | 363 | 92 / 22 | 0,412 |

[analyze.py](analyze.py) spočítá přesný podíl při náhodném rozdělení spojených písmen do dvou textů původních délek. Pro písmeno s m výskyty přidělí k výskytů prvnímu textu, čemuž odpovídá C(m,k) možností. Výpočet postupně sčítá počty rozdělení podle obou přebytků. Malý příklad ověřuje proti úplnému výčtu.

Jako druhou kontrolu jsem použil 62 313 písmen současné slovenštiny z [UD Slovak-SNK, r2.15](https://github.com/UniversalDependencies/UD_Slovak-SNK/tree/r2.15). Ve spojených větách jsem každých 50 písmen začal výřez o délce 435 nebo 455. Z 1 510 441 dvojic, které se uvnitř každé dvojice nepřekrývaly, mělo jen 9 stejně blízké či bližší četnosti. Jednotlivé dvojice mezi sebou sdílejí části textů. Korpus se žánrem i dobou od diplomatických zpráv liší.

Ani jedno srovnání neudává pravděpodobnost společného původu. Obě depeše byly vybrané i podle tématu a data. Výsledek 422 neznamená, že známe 422 pozic textu. Při správném přepisu by samotné připsání dvaceti znaků k bernskému textu rozdíly nevysvětlilo.

## Kontrolní depeše 80279 do Stockholmu z 20. září

U [80279](https://crypto.hcportal.eu/dashboard/cryptograms/419) se zachoval [šifrogram](https://api.hcportal.eu/media/1161/conversions/99441655400669-large.jpg) i [dobový strojopis](https://api.hcportal.eu/media/1162/conversions/83361655400670-large.jpg). Její obsah už byl dostupný. Získal jsem trojici permutací pro [pracovní přepis](80279.txt). Tato depeše má záhlaví 8390 a pod textem podpis Polyák.

Pro kontrolu jsem upravil [předlohu](80279-reference.txt) na písmena bez mezer a diakritiky, za věty přidal X a zlomek 1/4 rozepsal JEDNA STVRTINA. Strojopis má CO JE NIE ANI, šifrogram dává CO NENI ANI. Obojí je zahrnuté v pokusu. Závěrečné XX je v předloze pracovní doplnění podle výsledku. Z původního průzkumu jsem znal celý strojopis i řešení, jde o zpětnou kontrolu.

Z 78 skupin vyjmu devátou SIMCR. Pořadové hodnoty nad fyzickými sloupci zleva doprava pro tři šifrovací kroky jsou

```text
3 6 8 10 13 15 11 18 2 17 20 4 1 9 7 5 14 12 16 19
3 10 18 15 19 6 7 12 11 14 17 5 9 13 8 16 4 1 2
3 8 10 1 16 14 18 12 4 2 7 9 17 11 15 13 5 6
```

[Program pro obnovu klíčů](../recover.cpp) dostal při opakovaném testu jen první tři věty. V 11 858 nastaveních šířek, společného počátku a obou variant textu vyhrála shoda 279/281. Další nejlepší výsledek měl 222 shod. **Všech 104 zbývajících znaků souhlasí** s normalizovaným pokračováním včetně oddělovače a koncového XX.

```text
SLOVACIODNICHPREBEHUJUKNAMX
NACELOMVYCHODNOMZAPADNOMSLOVENSKUACELOMNITRIANSKUBOLODZACIATKUAJEUPLNYPOKOJXX
```

Toto pokračování patří výhradně k 80279. Je to tvrzení odesílatele. Zpětné zašifrování doslovného výstupu vrací 385 znaků a po vložení SIMCR celý přepis. Nezávislou kontrolu klíčů poskytuje zejména čitelné pokračování.

| Pozice v otevřeném textu | Skupina a písmeno v šifře | Doslova | Ve čtenářské úpravě |
|---:|---|---|---|
| 6 | 50, druhé | ZPRAVM | ZPRAVA |
| 280 | 40, páté | VOJSR | VOJSK |

Při zvětšení snímku po získání klíčů jsem změnil čtení skupin 37 z CMBOP na CMBBP, 50 z TMMAA na TMMEA a 66 z VODIZ na VOCIZ. V 50. skupině se překrývá několik úhozů. Čtení TAMEA by odstranilo první odchylku, proto ponechávám i obtížnější čtení s M. Program nevkládá žádnou opravu do šifry podle předlohy. Při prvním hledání s předběžným přepisem pomohlo i lokální dolaďování pořadí sloupců pomocí skóre slovenštiny. Závěrečný test ze tří vět ho nepotřebuje.

## Pokusy o čtení 80263 a 80267

Stejný začátek jako u 80279 dopadl u 80263 nejlépe 54/281 a u 80267 nejlépe 56/281. Již před porovnáním pořadí chybějí do přesné kopie tří vět nejméně tři B v Bernu a čtyři B ve Stockholmu. Zkrácené varianty a odlišná příprava textu zůstávají možné.

[scan.cpp](scan.cpp) zkouší přenos klíčů. Označení 1 až 3 patří jednotlivým vrstvám 80268, 4 až 6 vrstvám 80264 a 7 až 9 vrstvám 80279. Zápis 7@3 znamená, že sedmou tabulku natočím tak, aby její třetí čtený sloupec byl fyzicky první. Pořadí ve výsledcích je šifrovací. Program řadí kandidáty podle součtu vyhlazených logaritmických skóre slovenských trojic písmen děleného odmocninou počtu trojic.

| Test | Vyhodnocení pro Bern | Vyhodnocení pro Stockholm | Nejlepší skóre Bern / Stockholm |
|---|---:|---:|---:|
| mix · všechny tři vrstvy z devíti známých, nezávislé posuny, i s opakováním | 4 913 000 | 4 913 000 | −4,082 / −4,231 |
| flex · dvě známé vrstvy, jednu hledám, všechny se společným počátkem | 72 352 800 | 72 352 800 | −0,786 / −1,040 |
| frame · šest pořadí každé sady, nezávislé posuny, vyjmutí libovolné skupiny i celý text | 10 754 760 | 11 238 120 | −4,152 / −4,270 |
| split · po odebrání 9. skupiny také dělení zprávy na části | 76 370 880 | 81 204 480 | 0,748 / 0,776 |

Testy mix a flex obnovily na každé ze tří kontrol přesně její doslovné znění. Skóre kontrol dosáhlo 8,314 až 9,700. Hodnoty skóre slouží pouze k řazení, zvlášť u různě dlouhých úseků. V nejlepší dvojici výsledků split šlo o úseky dlouhé jen 85 a 98 písmen. Ani tam nevyšla souvislá slovenština.

V testu flex se hledá šířka 16 až 22 a pořadí volné vrstvy na kterékoli ze tří pozic. Pro každé nastavení se provede 2 400 kroků simulovaného žíhání. Počty vyhodnocení zahrnují opakování. V testu split zkouším obě strany každého řezu ponechávajícího alespoň 85 znaků na každé straně a střídavé bloky délek 1 až 50. Používám šest pořadí každé původní sady s nezávislými posuny. Výsledky nevylučují nové klíče, jiné postupy ani poškození textu. Při průzkumném hledání tří úplně neznámých permutací bez předlohy algoritmus selhával i na uměle zašifrovaném příkladu.

Zkoušené sady nyní můžeme porovnat s [obnovenými tabulkami](readings.json). Pro 80263 i 80267 se skutečně použily jiné sady.

## Reprodukce

Z adresáře tohoto dokumentu lze spustit základní kontrolu s Pythonem 3.9 nebo novějším. Porovnání počtů i přepočet klíčů 80279 fungují bez stahování korpusu.

```sh
python3 analyze.py
g++ -std=c++17 -O3 -march=native -fopenmp ../recover.cpp -o /tmp/mzv-recover
python3 analyze.py --solver /tmp/mzv-recover
python3 ../verify.py --solver /tmp/mzv-recover
```

Pro jazykové skóre a porovnání úryvků se používá vývojová sada [UD Slovak-SNK](https://github.com/UniversalDependencies/UD_Slovak-SNK/blob/r2.15/README.md). Skript kontroluje SHA-256 souboru. Přepínač `--text` navíc vytiskne i nečitelné vítěze.

```sh
curl -fsSL https://raw.githubusercontent.com/UniversalDependencies/UD_Slovak-SNK/r2.15/sk_snk-ud-dev.conllu -o /tmp/sk_snk-ud-dev.conllu
g++ -std=c++17 -O3 -march=native -fopenmp scan.cpp -o /tmp/mzv-scan
python3 analyze.py --scan /tmp/mzv-scan --corpus /tmp/sk_snk-ud-dev.conllu
```
