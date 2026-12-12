# Jak čtení ověřit

## Původ a hranice rekonstrukce

Výchozí [veřejná zpráva](https://cyphersolver.com/caulaincourt1814.html) a [soubory v konkrétní revizi](https://github.com/dbourdeau/cyphersolver/tree/1f1043b44cc8b5e884761d85e8624d37d9851eda/targets/caulaincourt1814) připisují návštěvu archivu, fotografie a počáteční práci na přepisech Jean-Loko. Původní postup používá dvě čtení fotografií pomocí modelů. Převzaté soubory v [inputs](inputs) mají [licenci MIT](inputs/LICENSE), autor projektu Dan Bourdeau. Místní kopie mají normalizovaný konec souboru. Kontrolní součty v [SHA256SUMS](SHA256SUMS) platí pro tyto kopie.

Národní archiv v Pierrefitte, fond AF/IV/1676, [4/III](https://francearchives.gouv.fr/fr/facomponent/e569b2a3fc98fb7877fd81b7baa734e5dffb3e3b) a [4/IV](https://francearchives.gouv.fr/fr/facomponent/2525313c4d5b264d1ce379b54b7aa72ee171b009). Inventář vyžadoval JavaScript a cookies. Identifikace pochází z přepisu nadepsaného a podepsaného dopisu a z popisu návštěvy. Chybí samostatná kontrola filmu či fotografií. Příjemce vychází z oslovení, závěru a archivního popisu. Č. 130 je jiný dopis stejného dne, č. 171 je dobové rozluštění č. 170 z 6. března. Právě odtud pocházejí kontrolní místa.

## Co se podařilo zopakovat

1. Oddělit v přepisu A jen oddíl CHIFFRE a první stranu posunout o jeden řádek proti B. Průnik variant, při prázdném průniku jejich sjednocení, vyhoví publikovanému konsenzu na 49 řádcích. Na pozici 1 je společné 36, ponechávám i 16 z B. Na 166 je shodné číslo 242, ale sporné podtržení. Kontrola neměří přesnost vůči originálu.
2. V čistém pracovním adresáři jsem znovu spustil původní aligner_multi.py podle [NOTES](inputs/NOTES.md). Výsledná tabulka souhlasila bajt po bajtu, zarovnání se po normalizaci koncového prázdného místa shodovalo také. Původní dechiffrer.py dal přiložený zkušební text. Lokální check.py počítá přímo z uložené tabulky 581 položek, z toho 108 nad prahem původní metody, 132 přímých zásahů a 140 při výběru variant. Pro nové čtení nepřebírám mechanicky vítězný překlad.
3. Proti č. 130 a 170 hledám v č. 131 všechny shodné trojice a čtveřice bez alternativ. Řádky lze překročit, nejasné skupiny a hranici dokumentů nikoli. Trojice dávají čtyři shody a čtveřice jednu. Zahrnuje to překrývající se okna i opakování. V 10 000 náhodných promícháních jednoznačných pozic č. 131 při zachování četností a míst s nejasným čtením nedosáhla žádná směs ani jednoho z příslušných počtů. To podporuje společné užívání kódových sekvencí. Test nerozlišuje správnost navržených slov a nepředstavuje pravděpodobnost omylu rekonstrukce.
4. Výsledky [lexikálního testu](lexical.py) jsou podmíněné zvolenými hranicemi slov a částmi klíče. Test následoval až po prvním čtení. Jde o zpětnou kontrolu s alternativami.

## Kontrolní místa

| Pozice v č. 131 | Čísla | Opora a omezení |
|---|---|---|
| 33–34 a 40–41 | 400 868 a 730 609 | Č. 130 f884v L12 má porte sur, f884 L03 má d’après. Na pozici 34 je také možnost 866. |
| 47–49 | 838 252 929 | Č. 170 f973r L02 má 838 788 929 pro chez les plénipotentiaires, přičemž 252 je les v č. 130 f884 L03. Alternativa k 838 je 638. |
| 98–101 | 245 881 150 829 | Č. 170 f973v L03, závěr P. S. v č. 171 f976v L18. Po expédié je ce matin. Následující 572 v č. 170 nemá v tomto místě č. 131 protějšek. |
| 168–170, 238–240, 319–320 | 419 758 800 | Č. 170 f971v L12 má před 10 1064 právě 419 758 800. Č. 171 f976 L01 obsahuje d’Hier à 10 Heures. V č. 131 je táž trojice dvakrát, potřetí jen první dvojice. Číslo 10 na příslušných místech č. 131 není. |
| 145–146 a 151–152 | 30 1048 a 904 73 | Č. 170 f971v L10 má avoir rien. Č. 130 f884 L02 ukazuje une lettre particulière. Přenáším kořen particulier, nikoli nutně jeho slovní druh. Pozice v přepisu č. 130 byly editorem opraveny. |
| 179 | 512 či 517 | V č. 130 f884v L07 je 574 512 1167 uvnitř départiront. To upřednostňuje 512 pro parti. |
| 206–210, 247–249 | 459 275, 539 977 900, 693 977 900 | Plusieurs odpovídá č. 130 f884 L04 i č. 170 f972v L05. Výklad régiment se vrací se dvěma čísly pro ré. Na 248 je také 377. |
| 251–257 | 930 28 751 659 707 894 758 | C jako v du-c v č. 130, u jako v Cha-u-mont a d-u, i/j jako v Di-j-on, ra jako v ra-p-porte, s jako v konci apprends v č. 170, si jako v Lu-si-gny a er jako v hi-er. Další s za er není přepsané. |
| 291–295 | 264 454 1151 844 298 | 454 dává l’on i koncovku -lon, srovnej se-lon lui v č. 130 f884v L02 a č. 170 f970r L10. V č. 170 f971r L03 se 844 vyskytuje uvnitř détruire. Čtení stru vyžaduje s navíc, případně jinou variantu. Samotné construire zůstává návrhem. |
| 400–402 | 363 740 475 | V č. 170 f970v L04 je 363 740 13 před repasser le Rhin u slov qu’elle allait. Paralela podporuje allaient, ale hranice před allait může být jiná. |
| 438–458 | 877 814 963 911 … 613 453 … | L’in-ten-dant odpovídá kontextu, přitom 911 v č. 170 často znamená dans. Výklad úřední funkce je slabší než armée autrichienne. 613 453 se objevuje u císaře v č. 170 f969v L10, přesné rozdělení titulu je nejisté. |

## Zkouška šesti slov stejným klíčem

Známé části jsou níže malými písmeny. Každé velké písmeno představuje jednu neznámou číselnou skupinu o 1–4 písmenech. Stejná proměnná musí mít stejnou hodnotu všude. Vyžaduji, aby každé celé slovo existovalo v testovaném seznamu. Pro 368 volím 1102. Předpoklady zahrnují i obě různá čísla pro l a pro ou.

| Začátek | Vzor | Zvolené čtení |
|---|---|---|
| 132 | X · s · ti · l · Y | po · s · ti · l · lon |
| 367 | Z · ti · l · Y | Châ · ti · l · lon |
| 35 | Z · u · mo · N | Cha · u · mo · nt |
| 297 | re · d · ou · B | re · d · ou · tes |
| 301 | au · F · ou · G | au · t · ou · r |
| 395 | Z · G · re · F · B | cha · r · re · t · tes |

Poslední slovo nemá po dosazení prvních pěti žádnou volnou skupinu. V obou slovnících vychází Z = cha, G = r, F = t. Varianta au-dessous u pozice 301 vypadala zpočátku přirozeně. V kombinaci s druhým místem by ale vedla ke slovu cha-s-re-des-tes. Autour poskytuje čitelný výsledek na obou místech.

V historickém seznamu vychází 48 šestic, ve druhém 16. Průnik má osm šestic lišících se jen koncovými s. První slovník dovoluje také Castillon a Chastillon na pozici 132, druhý croustillon. Předchozí le a přítomnost kurýra mluví pro postillon. Zjednodušené přidávání s tvoří i gramaticky nesmyslné varianty, například chatillons. Nulový výsledek pro cuirassier v historickém seznamu ukazuje omezené pokrytí. Ve druhém seznamu vzoru c…i…ssier odpovídá pouze cuirassier.

Vstupy pro úplný přepočet jsou [historický seznam Cyphersolver](https://github.com/dbourdeau/cyphersolver/blob/1f1043b44cc8b5e884761d85e8624d37d9851eda/lang/lexicons/fr.json.gz) a [francouzský Hunspell](https://github.com/wooorm/dictionaries/blob/fadba1a77fe04d4a0a0a63d3934fc0cdfee825c2/dictionaries/fr/index.dic). Lexical.py kontroluje SHA-256, u prvního souboru po dekompresi. Základ tvoří 43 518 a 74 550 různých hesel. Ke každému nekončícímu na s se připustí i varianta s koncovým s. Pro rychlý běh jsou uloženy jen kandidátní řetězce, u posledního okna jen úspěšné průniky. Úplný test z originálů lze spustit po jejich stažení.

```sh
python3 lexical.py --full fr.json.gz index.dic
```

## Druhý průchod

V [novém rozboru](PROOF.md) jsou opravy čtení 621 a 366, zkouška variant 607/667, doložení koncovky dopisu a odkazy na historické prameny. [Francouzské a české čtení](READING.md) probírá zbylé mezery po úsecích.

V [positions.tsv](positions.tsv) zůstávají ve sloupci candidates původní možnosti konsenzu a ve sloupcích reading_A a reading_B číselné varianty jednotlivých přepisů. Hodnota 1 ve sloupci outside_consensus označuje čtyři výslovné odchylky návrhu selected. U těchto řádků se staré automatické hodnocení vztahuje k vybranému číslu. Souhrn výchozího algoritmu se nadále počítá z původního konsenzu. Předěly a spoléhání na kontext jsou editorský úsudek.

Soubor [pair_candidates.json](pair_candidates.json) obsahuje výběry slov z obou slovníků pro dva délkové limity. V paměti se spojí přes společnou hodnotu 935. Při úplném běhu se zkontrolují celá vstupní data vůči uloženým otiskům a znovu vytvořené výběry se porovnají s uloženými. Spouštěj bez vypnutí příkazů assert.

```sh
python3 audit.py --full fr.json.gz index.dic
```

Největší hodnotu pro nezávislou zkoušku by měly fotografie konkrétních sporných pozic, koncept č. 131 a další páry ze stejného kartonu, zvláště 128/129 a 136/137. Pro slepé ověření lze předem zaznamenat předpovědi 621 a 449 = R, 835 = T, 366 = DE LA, 607 = PI, 935 = E, 496 = PA, 953 = CES. U 1067 je *artillerie* výrazně slabší předpověď. Všechny kolize by bylo třeba zaznamenat vedle správných zásahů.


## Třetí průchod

[Podrobný výklad](ROUND3.md) ukazuje podmínky, za nichž vychází jednotlivá čtení. Doplňuji také obě původní čtení č. 130 ze stejné revize jako ostatní archivní přepisy. Obsahují možnosti mimo konsenzus u 23, *cette* i *supposition*. V dopise č. 131 pracuje třetí průchod mimo konsenzus na 4, 55, 73 a 310. Další varianty se pouze testují.

[Parallels.py](parallels.py) se při výpočtu dělení řídí tvary v č. 171, případně výslovně uvedenými hypotézami. Označení exact v kódu znamená shodu s prostým číslem konsenzu, které je mezi možnostmi obou čtení. [Výběry pro rychlý běh](title_candidates.json) jsou rozdělené podle slovníků, dále na výsledky pro *intendant*, sloveso před *croire* a rodinu *trans-*. U širokých výběrů nad dvacet kandidátů pro funkci úředníka je uložen jen počet. Úplná zkouška od začátku včetně obou slovníků a srovnání s druhým projektem je možná takto.

```sh
python3 parallels.py --full fr.json.gz index.dic --opava ../opava-telegram-1904/data
```

[Verze opavských dat a interpretace čísel](COMPARISON.md). Adresář s nimi je volitelný. Výstup navíc je v [opava-check.txt](opava-check.txt). Výchozí protokol lze porovnat přes verify.py bez Opavy. Nedoložené překlady nepočítám jako rozluštěné jen proto, že vyhovují tvaru věty.
