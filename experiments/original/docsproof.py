from pathlib import Path
import json,re,csv,textwrap,unicodedata,difflib
L=Path('mzv-1944/long')
data=json.loads((L/'readings.json').read_text())
reader=(L/'README.md').read_text()
q=reader.split('## Čtenářské znění')[1].split('### Co je přímo')[0].split('### ')[1:]
def un(s):return re.sub(r'[^a-z]','',unicodedata.normalize("NFD",s.lower()).encode('ascii','ignore').decode())
doc=['# Kontrola přepisu, klíčů a čtenářských oprav\n',
'Ke [čtenářskému znění](README.md) uvádím tři řádky pořadových čísel nad fyzickými sloupci zleva doprava. Při šifrování se řádky použijí shora dolů. Při dešifrování se začíná posledním. V doslovném výstupu mají řádky po 60 písmenech, poslední může být kratší. Na pozice se počítá od jedničky. Čísla pětic zahrnují indikátor, číselné záhlaví vynechávají.\n']
for num,city,v in zip(('80263','80267'),('Bern','Stockholm'),q):
 d=data[num];s=d["literal"];t=d["edited"]
 stripped=un(''.join(i for i in v.splitlines() if i.startswith('>')).replace("31.","tri jedna"))
 assert stripped==t.replace('x',''),list(difflib.ndiff([stripped],[t.replace('x','')]))
 print('OK',num,len(s),len(t))
 assert (s[249:357] if num=='80263' else s[266:374]).upper() in reader
 doc+=['## '+city+' · '+num+'\n','### Klíče\n','```text','\n'.join(' '.join(map(str,k)) for k in d['ranks']),'```\n','### Doslovný výstup\n','```text',textwrap.fill(s.upper(),60),'```\n','### Jednotlivé zásahy\n','| Pozice v textu | Pozice v šifře | Pětice a znak | Doslova | Úprava | Okolí před úpravou |','|---:|---:|---|---|---|---|']
 groups=(L/(num+'.txt')).read_text().split()
 for row in csv.DictReader((L/'positions.csv').read_text().splitlines()):
  if row['number']!=num or row['literal']==row['edited']:continue
  p,g,l=map(int,[row[x] for x in ('plain_pos','group','letter')])
  assert groups[g-1][l-1]==s[p-1]
  pos=str(g)+'.'+str(l)+' · '+groups[g-1].upper()
  cut=s[max(0,p-7):p-1]+'**'+s[p-1]+'**'+s[p:p+6]
  doc.append('| '+' | '.join([str(p),row['source_pos'],pos,s[p-1].upper(),t[p-1].upper(),cut.upper()])+' |')
 doc+=['']
doc+=['[Všech 890 pozic](positions.csv) · [Data v JSON](readings.json) · [Ověřovací program](verify_long.py)\n']
(L/'doklad.md').write_text('\n'.join(doc))
