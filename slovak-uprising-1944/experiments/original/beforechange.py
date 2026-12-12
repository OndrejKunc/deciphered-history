from pathlib import Path
long=Path("mzv-1944/long")
src=(long/"README.md").read_text()
if not (long/'exploration.md').exists():
 old="# Předběžné testy a kontrolní depeše 80279\n\nTyto testy zachycují stav před nalezením klíče z července 1943. [Obě dlouhé depeše jsou již rozluštěné](README.md). [Společné hledání](pair/README.md) doplňuje pokusy popsané níže.\n\n"+src[src.index('## Proč hledat'):]
 old=old[:old.index('Nejcennější další stopou')]+'Zkoušené sady nyní můžeme porovnat s [obnovenými tabulkami](readings.json). Pro 80263 i 80267 se skutečně použily jiné sady.\n\n'+old[old.index('## Reprodukce'):]
 (long/"exploration.md").write_text(old)
 (long/"README.md").write_text('# Bern a Stockholm o Benešovi a povstání, září 1944\n\n**Obě depeše jsou rozluštěné.** Ministerstvo nařizuje informovat domácí činitele a zahraniční zástupce. Vysvětluje jim povstání jako akci vyvolanou Benešovými agenty pro obnovu ČSR. Je to výklad Tisova režimu určený k šíření. Samotné obvinění z dokumentů ověřit nelze. Pod oběma šiframi je jméno Polyák.\n\n'+src[src.index('| Adresát'):src.index('Záhlaví čtu')])
p=long/'pair/README.md'
s=p.read_text()
s=s.replace('Pátrání po dálopisu','Pátrání po telegramu').replace('Při kontrole 12. prosince 2026 zůstávaly **80263 a 80267 otevřené**.', 'Toto je záznam prvních dvou cest k řešení. **[Obě depeše jsou nyní rozluštěné](../README.md).** Klíč pro Bern nakonec poskytla zpráva z roku 1943. Následně jsme mohli využít část jednoho textu ve druhém.').replace('Následně jsme mohli využít','Následně jsem mohl využít').replace('Tato hypotéza nemusí platit.', 'Čtení 80263 při počátku 3 tuto zúženou volbu vyvrací.').replace('U dlouhé dvojice nejdelší společný úsek nedává smysl.', 'Při tomto omezení na staré klíče u dlouhé dvojice nejdelší společný úsek nedává smysl.')
p.write_text(s)
