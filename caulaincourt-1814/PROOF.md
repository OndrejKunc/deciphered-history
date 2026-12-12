# Co už lze u dopisu č. 131 ověřit

[Novější opravy, včetně alternativy pro 495](ROUND3.md)

Druhý průchod, 10. prosince 2026. [Francouzské čtení a český výklad](READING.md) · [Přepis po skupinách](lines.md) · [Výpočet](audit.py) · [Výsledky](verification.txt)

**Nejpevnější výsledek se týká písmene R.** Vyplývá ze tří úseků jiného dopisu. Ověření vůbec nepotřebuje předpokládat, že v č. 131 jsou slova *autour* či *charrettes*. Dvojice *équipages* a *pièces* je slibná, ale závisí na sporné číslici. Kód pro navazující podstatné jméno nemáme potvrzený.

## 1. Které předpoklady jsou potřeba pro R

Máme [dvě](inputs/n170_reading_A.txt) [čtení](inputs/n170_reading_B.txt) č. 170 a [dobové rozluštění č. 171](inputs/n171_plain_for_alignment.txt). Zvolil jsem následující hranice slov. V těchto třech úsecích se oba přepisy čísel shodují. Dobové rozluštění dává souvislý text. **Hranice mezi skupinami a slovy určuji já.** Číslice ze snímků jsem přímo nekontroloval.

| Č. 170 | Skupiny | Č. 171 | Slovo v kontrolním textu |
|---|---|---|---|
| f973r L02 g12 až f973v L01 g4 | 740 319 **621** 806 1102 245 | f976v L16 | l’armistice |
| f969v L02 g9–12 | **621** 280 509 116 | f974 L11 | rompue |
| f973v L01 g6–9 | **449** 280 509 1200 | f976v L16 | rompues |

Předpokládám, že stejná čísla v těchto oknech označují stejné neprázdné řetězce písmen. Odstraním apostrof a diakritiku. Ve slově *rompue* musí 621 začínat na R. V *larmistice* je jediné R a po něm následuje M. V *rompue* následuje O. **Společná část tedy může být jen R.** Skupina 280 pak začíná na O. Jediné O ve slově *rompues* je druhé, takže před ním opět zbývá právě R pro 449. Pod 449 se v přepisu A navíc uvádí tužkové „R“.

Program vyzkoušel bez dosazení dalších hodnot všech 72 slučitelných dělení po 1–4 písmenech a všech 90 po 1–8 písmenech. R vyšlo pokaždé pro obě čísla. Tyto počty měří počet dělení stejných tří slov. Nepředstavují nezávislá svědectví. V č. 130 f884v P04 má g4 výslovně *pu* pod 509. S tímto dodatečným čtením vychází 280 = OM a 1200 = ES.

- Č. 170 f970r L07 g7–10 má další 621 280 509, tentokrát s koncovým 351. V č. 171 f974v L09 je opět *rompue*. Staré přiřazení 621 ke konci *négociation* bylo chybné. Lokální glosa „neg..“ s otazníkem je v rozporu s novým dělením.
- Č. 170 f970r L04 g6–9 dovoluje čtení *affirme*. Ve f970r L12 je *amour* s tužkovým „r“, ale A uvádí 621 a B 671. Proto tu druhou kontrolu základní důkaz nepotřebuje.
- V č. 131 tím dostávají samostatnou oporu **r** v *route* (79), *autour* (304), *charrettes* (396) i obě koncovky *-rc* (344–345 a 435–436). Samotná koncovka neurčuje jméno obce.

## 2. Autour de la ville a Langres

V č. 170 f969r L01 je 916 na místě *lu*. U f969v L09 vychází 916 835 639 pro *lutte*, zatímco f971r L13 až L14 dává 800 751 140 639 pro *ajouté*. Po odečtení *lu* zbývá *tte*. Nejdelší společná koncovka s *ajoute* je *te*, kratší možnost je *e*. Přidáme-li 781 či 81, 775, 835, 679 pro dobový zápis *regrète* (f970r L01), 835 nemůže být TT. Všech 12 přípustných dělení dává T a 639 = TE. Četba 781 = RE potom dává 775 = GRÈ. Přepis A připouští 781 i 81, B má 81. Nejde o úplné potvrzení koncovky *-gres*. Zejména závěrečné s není v *regrète*.

Číslo 366 předchází 101 v *de la paix* (f969r L08, f971v L08 a f972r L09) i 916 v *de la lutte* (f969v L09). V posledním z uvedených výskytů u slova *paix* je u dvojice zaznamenána i nejistá glosa. Číslo 101 pro *paix* samostatně potvrzuje č. 130 f884 L09. U 305 tedy není třeba vkládat další předložku bez číselné opory.

| Pozice | Čísla | Čtení | Omezení |
|---|---|---|---|
| 301–306 | 66 835 140 621 366 552 | au · t · ou · r · de la · ville | 66 je v *4 au soir* a *au nom de*. 140 se vrací v *journaux*. 552 jako *ville* vychází z pozic 97, 155 a 306 v cílovém dopise. |
| 395–399 | 988 621 781 835 286 | cha · r · re · t · tes | Části CHA a TES navazují na *Chaumont* a *redoutes*. Viz [test šesti slov](EVIDENCE.md). |
| 27–29 a dalších osm míst | např. 16 200 775 | La · n · gres | Tři užití 775 v č. 170 u *j’ai* zůstávají v konfliktu. V jiném *j’ai pu* stojí 735 509. Záměna 3/7 je možná, žádnou z těchto číslic jsem neopravoval. |

## 3. Společná neznámá v obou větách

| Pozice | Číselný podklad | Pracovní čtení |
|---|---|---|
| 65–72 | 909 **935** 1094 496 657 18 886 **1067** | quelques · é · qui · pa · ge[s] · et · de l’ · […] |
| 309–314 | 355 **607 nebo 667** **935** 953 730 **1067** | […] · pi · è · ces · d’ · […] |

V [přepisu A](inputs/n131_reading_A.txt) na f891v L10 g1 je výslovně 667 nebo 607. [Přepis B](inputs/n131_reading_B.txt) má 667 a jeho shoda s první možností A vede ke konsenzu 667. Pro test vybírám 607 pouze jako alternativu. 935 je v přepisu A č. 170 f970v L13 g17 s glosou *e* před *épuiserait*, ale připouští i rozdělení 93 + 5. Vyhledávání hodnotu E předem nevyžaduje.

**Jak spolu slova souvisejí.** Čtu 1094 jako *qui*, srovnej č. 170 f971r L02 g7 i č. 171 f975 L11. Obě slova spojuje 935. Pro hledání používám tvary bez diakritiky, první slovo bez gramaticky doplněného množného s. Testuji všechna dělení následujících kontrolních slov.

| Hodnota | Kontrolní slova | Co přesně přidávají |
|---|---|---|
| 607 | *opinion* v č. 130 f884v L04 a *capitale* v č. 170 f971r L06 | Při výběru 607 v B proti 609 v A zbývá I, P nebo PI. Přípisy v č. 130 jsou místy posunuté. |
| 667 | *faisant* v č. 130 f884 L07 | Dvě skupiny 667 409 dávají při limitu čtyř písmen FAI nebo FAIS. |
| 496 | *occupation* v č. 170 f971r L06 | Návrh dělení na 945 496 670 před 366. Bez tohoto omezení je výběr výrazně širší. |
| 657 | *exige* v č. 170 f971v L07 | Zbývá E, GE nebo IGE. |
| 953 | *indices* v č. 130 f884v L10 a *sacrifices* v č. 170 f970r L09–10 | Možné konce jsou S, ES, CES, ICES. Přípis pod 953 v č. 130 je prázdný, zarovnání je hypotéza. |

U *affirme* (828 251 621 606) předchází 251 písmenu R, musí tedy končit I. V *sacrifices* (663 495 251 953) je po I možné *fices* či *ces*. V *indices* připadá z těchto dvou v úvahu pouze *ces*. Všech 21 dělení této trojice při limitu čtyř písmen dává 953 = CES. **Současně žádné z nich nepřipouští 495 = A.** Snižuji proto hodnocení 26, 338 a 388, kde se podle věty nabízelo *a* či *à*. Globálně konzistentní klíč ještě nemáme.

### Kolik řešení přežije změnu předpokladů

Počítám různé kombinace slov, čísla na pozici 310 a jejich rozdělení. U každého řádku platí stejná hodnota 935 na obou místech. [Zdroje slovníků a jejich kontrolní součty](EVIDENCE.md) zůstávají stejné.

| Varianta testu | Historický seznam | Hunspell |
|---|---:|---:|
| 1–4 písmena, 496 volné, bez vazby přes 251 | 108 | 63 |
| Pouze přidání vazby přes 251 | 16 | 16 |
| Pouze přidání *occupation* | 7 | 2 |
| Přidání obou podmínek | **1** | **1** |
| Obě podmínky, limit 8 písmen i v kontrolních slovech | 3 | 6 |
| Limit 8 a navíc 409 také v *disant* | 3 | 3 |
| Navíc 657 z *passage* a 959 z *Bassano* | 1 | 1 |

Při čtyřech písmenech vycházejí s oběma podmínkami **équipage a pièces**, včetně 935 = E a 496 = PA. Delší skupiny dovolují také *équipe* či *équité*. Moderní slovník připustí i *fèces* pro 667, pokud by 409 v *faisant* znamenalo AISANT. To vylučuje *disant* (649 409). Poslední řádek tabulky vyžaduje přečíst 1031 959 657 jako *passage* bez koncového s, ačkoli u 657 v č. 130 f884 P05 jsou jen dvě tečky. Nelze jej brát jako jistotu. Jde o zpětné zkoušky hypotézy, nikoli odhad pravděpodobnosti.

**Proč právě dělostřelectvo?** V č. 170 se 886 opakovaně hodí pro *de l’* před *Empereur, Angleterre, armistice, armée, occasion* a *Allemagne*. U posledního se v A uvádí glosa „del“. U *funestes conséquences* tato hodnota naopak nesedí. V č. 131 tedy vychází *et de l’[…] / pièces d’[…]*. Oba výskyty 1067 může doplnit *artillerie*. Jde o úsudek ze dvou vazeb. Slovníkový výpočet 1067 vůbec neřeší. Skupina 355 před *pièces* nemá potvrzenou hodnotu.

## 4. Jak dopis končí

Posledních sedm skupin č. 131 je **572 1040 656 999** 582 **183 502**. Konec hlavního šifrovaného textu č. 170 před otevřeným závěrem a odděleným dodatkem je **572 656 1040** 476 **999** 587 370 893 **183 502**. V A se u f972v L08 popisuje vodorovná čára a absence glos. 572 stojí též po *ce matin* na konci dodatku a v č. 130 f884 L10 po *raisonnable*. Tam se na konci řádku objevuje 999 nad výplňovou čarou.

Program prošel 459 × 1 331 dvojic oken. Ve sporných blocích konsenzu počítá jednu pozici na blok a vynechává nejednoznačné hodnoty. Porovnává množiny různých čísel bez ohledu na pořadí. **Jediná dvojice se šesti společnými hodnotami vyšla právě v těchto dvou závěrech.** Délky oken jsou zvoleny po prohlédnutí dat. Nelze z toho odvozovat statistickou významnost ani tvrdit, že každá ze šesti značek je prázdná. Na 112 a 187 navrhuji obdobné předěly. Na 282 je funkce 572 nejasná.

## 5. Kde lze hledat nezávislý doklad

- [Vzpomínky Jeana Christopha Delecey de Changey](https://histo52.blogspot.com/2010/04/souvenirs-dun-notable-langrois-en-1814.html) uvádějí u 23. února pohyb trénu a následně přípravu ubytování pro oba císaře v Langres. Podle autora zůstali v Chaumontu. Pozdější vzpomínky podporují výklad očekávání v závěru dopisu, nikoli trasu konkrétního povozu.
- [Maurice Weil, kapitola XI, 25. února, poznámky 13–16](https://www.napoleon-series.org/military-info/battles/1814/Weil/Volume2/c_Weil11f.html) popisuje plánovaný ústup přes Chaumont na Langres a zmiňuje Montigny-sur-Aube i Arc-en-Barrois. Směr ústupu je opačný k přesunu jednotlivého pluku hlášenému za předchozí den. Není to doklad pohybu téhož pluku.
- [Inventář francouzských diplomatických archivů, 53MD/671](https://fr.scribd.com/document/789417936/6662658f-d52c-4aef-aa5e-29b49720e302) obsahuje politickou korespondenci vévody z Vicenzy k Châtillonu, 244 folií včetně konceptů a opisů. Z popisu nevyplývá, zda obsahuje tento konkrétní dopis.
- Rozhodující obrazové kontroly jsou f891v L10 g1 na IMG_2689 a IMG_2690 pro 607/667, f890v v přepisu A L10 g2 pro 926/916 a L08 g2 pro 588/568, dále f892 L05 g6 pro 967/267 na IMG_2692. Pro č. 170 by pomohly snímky IMG_2708 a IMG_2713–2714 u 775/735. Žádný z nich nebyl veřejně přiložen k [výchozímu projektu](https://cyphersolver.com/caulaincourt1814.html).

Kontrolní program hlásí znakem + přítomnost zvolené číslice mezi možnostmi přepisu a znakem − její nepřítomnost. U č. 130 se kontroluje jen sloučený přepis. Program ověřuje přítomnost jednotlivých úseků na obou stranách a zkouší dělení. Správnost ručního zarovnání nedokáže zaručit.
