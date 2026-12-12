# Telegram 91. Co chtěl Galvánek vědět o evakuaci

Na [telegramu](https://api.hcportal.eu/media/1313/75731655400902.jpg) pro předsedu vlády v Bratislavě je datum přijetí **16. prosince 1944**. V archivu ho vedou pod názvem *Nerozlúštiteľný telegram -opakovať*. Když jsem ho 12. prosince 2026 kontroloval, měl na [HCPortal](https://crypto.hcportal.eu/dashboard/cryptograms/471) stav *Not solved* a štítek *Unsolvable*.

S pomocí GPT-6.3 Astra se mi ho podařilo přečíst. Klíč jsem odvodil z březnové depeše o Finsku. Beze změny fungoval na listopadovou zprávu o převodu peněz. Pro prosincový telegram stačilo tři řádky klíče cyklicky posunout.

## Co stálo v telegramu

V hranatých závorkách je všech osm navržených oprav písmen. Doplnil jsem mezery, interpunkci a diakritiku.

> Prosím oz[n]ámiť, či a koľko možno doda[ť] zo Slov. drevených barakov a domcov len pre slov. účely event. evakuácie, najmä pre kan[c]elárie a úradníkov, ďalej textílie, bielizeň, obuv, konzerv[y], masť, potrav[i]ny, kanc. potre[b]y, benzín a iné potreby.
>
> Vec pokladajte za veľmi d[ô]vern[ú].

Teprve po rozluštění jsem se podíval do [deníku premiéra Štefana Tisa, tištěná s. 57, pravý sloupec](https://www.upn.gov.sk/publikacie_web/pamat-naroda/pamat-naroda-04-2006.pdf#page=55). Téhož dne si poznamenal, že vláda vybrala místo, kam se evakuuje v případě vojenského ohrožení Bratislavy.

> Má to byť Skalica.

**Skalici jmenuje pouze deník.** Z pramenů nelze určit, zda Galvánek zjišťoval možnosti dodávek právě pro ni, zda premiér depeši četl ani zda se dodávky uskutečnily. Nedohledal jsem starší veřejné čtení telegramu 91. Prvenství tím prokázat nelze.

## Jak zkontrolovat rozhodující slovo

Počítejte od prvního B ve skupině BMELV včetně přeškrtnuté dvanácté skupiny. Záhlaví 1225 vynechte. Písmena na místech 100, 25, 157, 98, 147, 136, 133, 174 a 30 dají **EVAKUACIE**. V celém úseku od 32. do 100. písmene otevřeného textu jsem nemusel změnit jediný znak.

![Devět znaků na šifrovém listu dává EVAKUACIE](trace.svg)

[Doslovný výsledek](literal.json) · [Překlad a rozpis oprav](TELEGRAM.md) · [Metoda](METHOD.md) · [Zdrojové dokumenty](SOURCES.md) · [English](README.md)

Z kořenové složky spusťte následující příkazy. První kontroluje všechna písmena tří zpráv s Pythonem 3.10+ bez připojení k síti. Druhý navíc obnoví klíč z březnové předlohy a vyžaduje g++ s C++17 a OpenMP.

```sh
python3 reproduce.py
python3 reproduce.py --recover
```
