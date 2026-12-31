# Koho se týkal opavský telegram z roku 1904?

[English](README.md) · [Česky o dalších případech](../README.cs.md)

V sobotu 9. července 1904 ve čtvrt na dvě ráno odjel z Bohumína saský korunní princ s rodinou a doprovodem. Téhož dne zaznamenal úředník v Moravské Ostravě na rub šifrovaného telegramu, že příkazu bylo vyhověno. **Souvisely ty dvě události?**

Myslím, že telegram mohl ohlašovat cestu **prince Fridricha Augusta s dětmi přes Vrútky do Starého Smokovce**. Cestu dokládají dobové noviny. Spojení s telegramem je zatím hypotéza.

## Dvě data na jednom listu

V [článku o výstavě Zemského archivu v Opavě](https://www.novinky.cz/clanek/veda-skoly-telegram-odeslany-policii-za-cisare-pana-nejde-precist-archivari-nerozlousknou-sifru-40546597) padla otázka, jestli by s pátráním po obsahu telegramu mohla pomoci umělá inteligence. Zkusil jsem to.

Na [líci telegramu](https://www.archives.cz/web/resources/za_opava/poctete_si_ZAO_2025-26.pdf#page=51) je datum **7. července 1904**. Slezský zemský prezident tehdy z Opavy napsal představenému policejního ředitelství v Moravské Ostravě. Telegram obsahuje 52 trojčíslí a čtyři německá slova. *Und* znamená „a“, *morgens* „ráno“, *nach* „do“ a *ersuche* „žádám“.

Pro hledání v novinách bylo důležitější druhé datum. Na [rubu](https://www.archives.cz/web/resources/za_opava/poctete_si_ZAO_2025-26.pdf#page=52) je u poznámky o vyřízení **9. července**. Co se v těch dnech na Ostravsku dělo?

## Tři řádky v ostravských novinách

AI prošla 60 stran dvou německy psaných ostravských listů z 5. až 14. července. K drobné zprávě ji přivedlo slovo *Kronprinz* (korunní princ). Při hledání podle názvu Saska by se zpráva dala snadno přehlédnout. V [automatickém přepisu](https://kramerius.msvk.cz/search/api/client/v7.0/items/uuid:4d963475-55d2-11e4-9db2-001b63bd97ba/ocr/text) je místo *Sachsen* chybně *Kachfen*.

V deníku [Ostrauer Tagblatt z 9. července 1904, č. 154, s. 2](https://kramerius.msvk.cz/search/api/client/v7.0/items/uuid:4d963475-55d2-11e4-9db2-001b63bd97ba/image) stačí najít prostřední sloupec a první zprávu pod nadpisem *Tagesneuigkeiten*.

> Saský korunní princ s rodinou a doprovodem odjel dnes v 1.15 ráno z Bohumína přes Vrútky do Starého Smokovce.

V překladu jsou dnešní názvy míst. V originále stojí *Oderberg*, [*Ruttka*](https://adatbank.sk/lexikon/vrutky/) a *Schmecks*.

## Pět dětí a baron von Rochwitz

[Debreczeni Független Ujság z 11. července](https://epa.oszk.hu/05500/05563/00214/pdf/EPA05563_debreczeni_fuggetlen_ujsag_1904_190.pdf#page=1) otiskl na titulní straně vlevo zprávu z Popradu. Podle ní tam Fridrich August přijel v sobotu v osm ráno zvláštním vlakem s pěti dětmi a doprovodem. Po snídani pokračoval kočárem do [Starého Smokovce (*Ó-Tátrafüred*)](https://csemadok.sk/telepulesek/otatrafured-stary-smokovec/).

[Tarnowitzer Kreis- und Stadt-Blatt z 13. července](https://sbc.org.pl/Content/969395/PDF/MH-IV13294-1904-0084.pdf#page=3) uvádí na třetí straně PDF vlevo dole oba názvy vedle sebe, *Schmecks (Tátra-Füred)*. Přidává i podrobnost, že princ cestoval pod jménem barona von Rochwitz. Se třemi syny a dvěma dcerami se ubytoval v Grand Hotelu.

## Jak cesta zapadá do telegramu

Noviny nabídly jméno cestujícího i trasu. AI pak porovnala údaje z tisku s telegramem. Navrhla mimo jiné čtení *Kronprinz von Sachsen* (saský korunní princ), *Kinder* (děti) a *Ruttka* (Vrútky). Tyto výrazy do sebe zapadají i tam, kde se v různých slovech opakují stejná trojčíslí.

Těchto pět slov spolu s méně jistým názvem cíle *Tatra-Füred* pokrývá **30 z 52 trojčíslí**. V [přehledu celé zprávy](data/reading.tsv) má dalších šest pozic předběžný výklad a šestnáct zůstává otevřených.

K další kontrole posloužil [telegram z roku 1915](https://www.archives.cz/web/resources/za_opava/poctete_si_ZAO_2025-26.pdf#page=53) o návštěvě německého císaře v Těšíně. Na jeho [rubu](https://www.archives.cz/web/resources/za_opava/poctete_si_ZAO_2025-26.pdf#page=54) se dochoval německý přepis. Zprávy ale dělí jedenáct let a každou odeslal jiný úřad. Není jisté, zda oba úřady používaly stejnou kódovací knihu.

## Co zůstává nejisté

- **Noviny byly vodítkem už při hledání.** Shoda s nimi proto sama o sobě nepotvrzuje správnost navrženého čtení. Princovo jméno, čas odjezdu z Bohumína i počet dětí pocházejí z tisku.
- **Počet lidí v doprovodu je nejistý.** Jedno čtení mluví o osmi lidech. [Jiné možné čtení](PERSONEN.md) počet vůbec neuvádí.
- **Žádost policii zůstává neznámá.** Za slovem *ersuche* jsou poslední tři trojčíslí. Z poznámky na rubu se dá vyčíst, že úřad žádosti vyhověl. Měla policie podat hlášení, dohlédnout na průjezd vlaku, nebo udělat něco jiného?

## Kde hledat dál

Nejvíc by pomohl další dobový záznam, který by přímo spojil policejní spis s cestou prince. Mohl by to být třeba zápis o telegramu v podacím protokolu nebo policejní hlášení z července 1904. Pokud o takovém prameni víte nebo máte jiný výklad, budu rád za [zprávu s odkazem](https://github.com/OndrejKunc/deciphered-history/issues/new).

### Archivní odkaz

Zemský archiv v Opavě, fond Policejní ředitelství Moravská Ostrava, sign. 5971, karton 116. Srovnávací telegram z roku 1915 má sign. 1159, karton 163. [Výstava *Počtete si?*, s. 51–54](https://www.archives.cz/web/resources/za_opava/poctete_si_ZAO_2025-26.pdf#page=51).

### Jak jsem použil AI

Při tomto krátkém pokusu jsem použil dva modely. GPT-6.2 Astra vyhledal dobové zprávy, navrhl možná čtení a připravil první testy. GPT-6.3 Astra se k pramenům vrátil a prověřil i jiné výklady. Podrobnosti jsou v [anglickém rozboru](README.md) a [soupisu pramenů](SOURCES.md).
