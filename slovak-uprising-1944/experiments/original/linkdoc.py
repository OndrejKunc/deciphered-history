from pathlib import Path
p=Path("mzv-1944/README.md")
s=p.read_text()
s=s.replace("**Dva rozluštěné telegramy", "**Čtyři rozluštěné telegramy")
s=s.replace("Slovenské ministerstvo zahraničí rozeslalo do obou zemí téměř stejný výklad Slovenského národního povstání.", """Slovenské ministerstvo zahraničí rozeslalo do obou zemí téměř stejný výklad Slovenského národního povstání. Ve [dvou delších depeších](long/README.md) připisuje vznik povstání Benešovým agentům a dává pokyn informovat místní činitele a cizí zástupce. V obou vychází bez oprav závěrečné **POKRACUJEM**. Následující kratší zprávy stejného dne a pro stejného adresáta na ně obsahově navazují.

| Adresa a datum | První část | Pravděpodobné pokračování |
|---|---|---|
| Bern · 10. září 1944 | [80263 · 435 písmen](long/README.md) | [80264 · 265 písmen](80264.txt) |
| Stockholm · 11. září 1944 | [80267 · 455 písmen](long/README.md) | [80268 · 280 písmen](80268.txt) |

**Všechny čtyři šifrové přepisy lze přesně obnovit z doslovných výstupů.** Celkem jde o 1 435 písmen těla a 20 znaků indikátorů. Zpětný převod používá písmena před čtenářskými úpravami. Jméno Beneš vyjde v Bernu přímo, ve Stockholmu vyžaduje opravu jediného znaku. Tvrzení ministerstva nelze zaměňovat za důkaz o jednání Edvarda Beneše. Zprávy jsou podepsány Polyák. Autorství samotného Tisa doloženo není.

- [Plné znění delších depeší a ověření proti diplomatické zprávě z Londýna](long/README.md)
- [Klíče a každá jednotlivá oprava dlouhých zpráv](long/doklad.md)
- [Přenos klíče z července 1943](long/bern/README.md) a [další rozluštěný telegram 80226 o odebrání diplomatického pasu](bern-august/README.md)

## Kratší depeše o údajné vraždě prezidenta

Ministerstvo v kratších zprávách""")
s=s.replace("kratších zprávách Tvrdilo","kratších zprávách tvrdilo")
s=s.replace(" Pod oběma šifrovými texty je jméno Polyák. Autorství samotného Tisa doloženo není.","")
s=s[:s.index('- Delší [80263 do Bernu]')]+"""- Zprávy 80263 a 80267 se podařilo otevřít až po prvních experimentech s krátkou dvojicí. [Předběžné pokusy](long/exploration.md) a [testy obou depeší najednou](long/pair/README.md) ukazují, proč byl důležitý nález další sady klíčů.

Pro ověření této čtveřice z adresáře projektu stačí spustit obě kontroly. Bez parametru `--solver` se ověří známé klíče. Přepínač navíc provede jejich nové hledání podle popsaných nápověd.

```sh
g++ -std=c++17 -O3 -march=native -fopenmp recover.cpp -o /tmp/mzv-recover
python3 verify.py --solver /tmp/mzv-recover
python3 long/verify_long.py --solver /tmp/mzv-recover
python3 bern-august/verify_august.py
```
"""
p.write_text(s)
