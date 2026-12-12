# Evidence and credits

[Overview](README.md) · [Telegram 91](TELEGRAM.md) · [Method](METHOD.md)

## Archival documents

Slovak National Archive in Bratislava, Ministry of Foreign Affairs (MZV), box 42. The links go to HCPortal. The images remain with the source. [documents.json](documents.json) gives the transcriptions, the specific image URLs used and the SHA-256 digests of the downloaded JPEGs.

| HCPortal | Cipher sheet | Other evidence |
|---|---|---|
| [353](https://crypto.hcportal.eu/dashboard/cryptograms/353) | [80120, 3 March 1944](https://api.hcportal.eu/media/984/94071655400392.jpg) | [Draft on relations with Finland](https://api.hcportal.eu/media/985/conversions/12951655400393-large.jpg) |
| [458](https://crypto.hcportal.eu/dashboard/cryptograms/458) | [80363, 11 November 1944](https://api.hcportal.eu/media/1274/73351655400838.jpg) | [Draft on the transfer of funds](https://api.hcportal.eu/media/1275/conversions/43431655400840-large.jpg) |
| [471](https://crypto.hcportal.eu/dashboard/cryptograms/471) | [91, received 16 December 1944](https://api.hcportal.eu/media/1313/75731655400902.jpg) | [Catalogue API](https://api.hcportal.eu/api/cryptograms/471) · [Selected fields at time of research](catalogue.json) |

I checked the record for 471 on 12 December 2026. The field “Not solved” and the tag “Unsolvable” describe the state of the catalogue at that time. The archival title suggests a request to repeat the message. It does not show whether a repeat reached its destination or anyone read it later. The service strip includes “15 1215”. The 16th is the date of receipt in Bratislava. I make no claim about the precise sending time.

Some descriptive fields are inconsistent. The March catalogue description mentions 1940 while the record date, archival number and sheet point to 1944. The December record gives MZV Bratislava as recipient while the form explicitly addresses the prime minister. I have retained both attributions.

## Historical context

- Matej Medvecký and Martin Holak, [*Denník Dr. Štefana Tisu*](https://www.upn.gov.sk/publikacie_web/pamat-naroda/pamat-naroda-04-2006.pdf#page=55), *Pamäť národa* 4/2006, printed p. 57, PDF p. 55, right column, 16 December 1944. The entry names Skalica as the government’s intended evacuation point if Bratislava was threatened. The introductory essay identifies Štefan Tiso as the prime minister. President Jozef Tiso held a different office.
- [Slovak National Archive, inventory of the National Court](https://www.minv.sk/swift_data/source/verejna_sprava/slovensky_narodny_archiv/archivne_pomocky/Narodny_sud_%281910%29_1945-1947_%281975%29-inventar.pdf#page=92), entry for Bohdan Galvánek. The signature line on the telegram gives the surname only.

## Cryptanalysis

- Eugen Antal, Pavol Zajac and Otokar Grošek, [HistoCrypt 2020, pp. 22–23](https://ep.liu.se/ecp/171/004/ecp2020_171_004.pdf#page=2), on the three columnar transpositions and indicator rules in Slovak diplomatic systems.
- Eugen Antal, Otokar Grošek and Pavol Zajac, [*Prehľad šifier používaných na Slovensku počas druhej svetovej vojny, 2. časť – diplomatické šifry*](https://www.vhu.sk/data/att/178/20273.07b25c.pdf), *Vojenská história* 3/2020, pp. 95–108.
- My earlier [Slovak uprising telegrams](https://github.com/OndrejKunc/slovak-uprising-1944/blob/main/METHOD.md) and [C++ solver](https://github.com/OndrejKunc/slovak-uprising-1944/blob/main/recover.cpp). This version accepts two explicit prefixes and sets aside group 3 for the March sheet.
- [Universal Dependencies, Slovak-SNK r2.15](https://github.com/UniversalDependencies/UD_Slovak-SNK/tree/r2.15), training split only, for the optional language ranking. The corpus is distributed separately by its maintainers.
- The [nine comparison sets](controls.json) are keyed by HCPortal record number. They came from earlier research on [410](https://crypto.hcportal.eu/dashboard/cryptograms/410), [411](https://crypto.hcportal.eu/dashboard/cryptograms/411), [414](https://crypto.hcportal.eu/dashboard/cryptograms/414), [415](https://crypto.hcportal.eu/dashboard/cryptograms/415), [419](https://crypto.hcportal.eu/dashboard/cryptograms/419), [283](https://crypto.hcportal.eu/dashboard/cryptograms/283), [376](https://crypto.hcportal.eu/dashboard/cryptograms/376), [461](https://crypto.hcportal.eu/dashboard/cryptograms/461) and [474](https://crypto.hcportal.eu/dashboard/cryptograms/474). They are supplied as fixed baselines. This project recovers the new Berlin rows.

I looked for a previous reading by archive number, name and phrases from the decryption, including a check of the [hcsolve public tree](https://github.com/JOPPA5/hcsolve/tree/48e850e25723f701fed87fd7fec1f8c95861aee6/ciphers). I did not locate one. This search cannot establish priority.
