import sys, os, re, textwrap, pathlib
sys.path.insert(0,"mzv-1944")
from verify import *
from reportlab.pdfgen.canvas import Canvas
from reportlab.lib.colors import HexColor
from reportlab.lib.pagesizes import A4
from reportlab.pdfbase import pdfmetrics as fm
from reportlab.pdfbase.ttfonts import TTFont
from reportlab.lib.styles import ParagraphStyle
from reportlab.platypus import Paragraph
fonts='/usr/share/fonts/truetype/'
for name, path in [('S','artifacts/inter/Inter_400Regular'),('B','artifacts/inter/Inter_700Bold'),('T','artifacts/merriweather/Merriweather_700Bold'),('R','artifacts/merriweather/Merriweather_400Regular'),('M','dejavu/DejaVuSansMono'),('MB','dejavu/DejaVuSansMono-Bold')]:
 fm.registerFont(TTFont(name,fonts+path+'.ttf'))
fm.registerFontFamily('R', normal='R',bold='T')
fm.registerFontFamily('S', normal='S',bold='B')
W,H=A4;left=42;right=W-left;span=W-84
paper='#fcfaf4';ink='#172c32';dark='#153f46';teal='#006b63';tan='#e7e4d9';light='#e1efea';dim='#4c6062';red='#923618';rose='#f8e6db'
c=Canvas('output/pdf/Bern-Stockholm-1944.pdf',pagesize=A4)
c.setTitle('Co Tisův režim hlásil o povstání do Bernu a Stockholmu')
c.setAuthor('Historické šifry')
def box(x,t,w,h,fill):
 c.setFillColor(HexColor(fill));c.rect(x,H-t-h,w,h,fill=1,stroke=0)
def txt(x,t,s,font='S',size=10,col=ink,align='l'):
 c.setFillColor(HexColor(col));c.setFont(font,size)
 fn=dict(l=c.drawString,r=c.drawRightString,c=c.drawCentredString)[align]
 fn(x,H-t,s)
def line(y,col=tan):box(left,y,span,.8,col)
def para(x,t,s,w=span,f='S',size=10.6,lead=15,col=ink):
 p=Paragraph(s,ParagraphStyle('p',fontName=f,fontSize=size,leading=lead,textColor=HexColor(col),splitLongWords=False))
 _,h=p.wrap(w,H)
 p.drawOn(c,x,H-t-h)
 return t+h
def link(x,t,label,url):
 txt(x,t,label,'B',9,teal);width=fm.stringWidth(label,'B',9)
 box(x,t+2,width,.45,teal);c.linkURL(url,(x,H-t-4,x+width,H-t+11),relative=0,thickness=0)
 return x+width+19
def page(n,small):
 box(0,0,W,H,paper);box(left,28,21,3,teal)
 txt(left+29,33,'HISTORICKÉ ŠIFRY     /     ZÁŘÍ 1944','B',8.4,teal)
 txt(right,33,small,'B',8.4,dim,'r');line(45)
 line(792);txt(left,810,'Slovenský národný archív, Bratislava   /   MZV, karton 42','S',8.5,dim)
 txt(right,810,'12. 12. 2026      •      '+str(n)+' / 3','B',8.5,dim,'r')
def h2(t,s):txt(left,t,s,'B',11.4,teal)
def mark(s):return re.sub(r'\*\*(.*?)\*\*',r'<font color="#006b63"><b>\1</b></font>',s)
md=(HERE/'README.md').read_text()
texts=re.findall("^> (.+)$",md,re.M)
scans=['https://api.hcportal.eu/media/1150/conversions/82991655400653-large.jpg','https://api.hcportal.eu/media/1141/conversions/92821655400640-large.jpg']
page(1,'ROZLUŠTĚNÉ DEPEŠE     /     80268 A 80264')
txt(left,84,'Co Tisův režim hlásil o povstání','T',26,dark)
txt(left,118,'do Bernu a Stockholmu','T',26,dark)
y=para(left,137,'Slovenské ministerstvo zahraničí poslalo dvěma zahraničním zastoupením téměř stejnou zprávu. Tvrdilo, že čeští agenti namluvili části Slováků, že povstání je pomstou za vraždu prezidenta Tisa a zatčení vlády. Obě depeše nesou podpis Polyák.',size=11.2,lead=16)
print('intro',y)
box(left,202,span,50,light)
para(left+12,211,'<b>Obě depeše zachycují propagandu režimu.</b> Ministerstvo v nich líčí údajnou pověst o Tisově vraždě. Z telegramů nelze ověřit, zda čeští agenti takovou pověst skutečně šířili.',span-24,size=10.25,lead=14.5,col=dark)
for i,(city,no,date) in enumerate([('Stockholm','80268','11. září 1944'),('Bern','80264','10. září 1944')]):
 t=283+i*170
 h2(t,city+'    /    '+no);txt(right,t,date,'B',9.5,dim,'r')
 line(t+9)
 y=para(left,t+21,mark(texts[i]),f='R',size=12.8,lead=19.5)
 print(city,y)
t=602
para(left,t,'Zeleně jsou vyznačeny rozdíly mezi verzemi. Ve čtenářské rekonstrukci jsou doplněny mezery, diakritika a interpunkce. Další strany ukazují všech deset oprav písmen i původní čtení.',size=9.4,lead=13.7,col=dim)
line(647);h2(670,'Jak lze výsledek ověřit')
y=para(left,682,'Při prvním hledání pomohla delší pasáž z madridské depeše, kterou rozluštil Tomáš Pavuk. Při opakovaném hledání dostal program jen začátek po slovo „povstanie“. Se dvěma různými sadami klíčů pak v obou zprávách přečetl dalších <b>46 shodných písmen</b> včetně slov „zavraždenie prezidenta Tisu a zatknutie“.',size=10.3,lead=14.9)
print('control',y)
x=link(left,766,'Madrid 80262 · T. Pavuk','https://github.com/JOPPA5/hcsolve/blob/main/ciphers/hcp-409/SOLUTION.md')
x=link(x,766,'Dobový postup · HistoCrypt 2020','https://ep.liu.se/ecp/171/004/ecp2020_171_004.pdf')
link(x,766,'Katalog · č. 5489','https://cyphersolver.com/solve/5489.html')
c.showPage()
for i,((num,d),city,date,hcp) in enumerate(zip(CASES.items(),['Stockholm','Bern'],['11. září 1944','10. září 1944'],[415,411])):
 page(i+2,'OVĚŘENÍ    /    '+num)
 txt(left,83,city+'   /   '+num,'T',23.5,dark);txt(right,83,date,'B',10.5,dim,'r')
 raw=(HERE/(num+'.txt')).read_text();plain=d['literal'].upper();marker=d['marker'].upper()
 y=para(left,99,'Čísla vlevo označují první písmeno řádku. Při luštění vynechte hnědě označenou devátou pětici <b>'+marker+'</b>. Čtyři písmena na zeleném pozadí dávají v pořadí uvedeném níže jméno <b>TISU</b>.',size=10.2,lead=14.4)
 print('instructions',num,y)
 h2(156,'Šifrový text ze snímku');txt(right,156,str(len(plain)+5)+' znaků včetně pomocné skupiny','S',9,dim,'r')
 box(left,168,span,140,'#efede5')
 dx=9.44;start=left+41
 for row,groups in enumerate(raw.upper().splitlines()):
  t=185+row*16
  txt(left+30,t,str(40*row+1),'M',8.5,dim,'r')
  for col,char in enumerate(groups):
   if char==' ':continue
   idx=40*row+col-col//6+1
   x=start+col*dx;cl=ink;f='M'
   if 41<=idx<=45:box(x-1.6,t-10.6,dx,13.8,'#e7d4be');cl=red;f='MB'
   if idx in d['tisu']:box(x-1.6,t-10.6,dx,13.8,teal);cl='#ffffff';f='MB'
   txt(x,t,char,f,11,cl)
 txt(left,327,'TISU','MB',11,teal)
 for j,(a,index) in enumerate(zip('TISU',d['tisu'])):
  assert ''.join(raw.split()).upper()[index-1]==a
  txt(left+61+j*85,327,a+'  '+str(index),'MB',10.25,dark)
 link(right-88,327,'Archivní snímek',scans[i])
 h2(360,'Tři klíče pro sloupcovou transpozici')
 y=para(left,371,'Klíče očíslují sloupce zleva doprava. Zapište text po řádcích, poslední řádek nedoplňujte. Čtěte sloupce shora dolů v pořadí od 1 a postup opakujte s dalším klíčem. Při luštění postupujte opačně od klíče III.',size=10.2,lead=14.4)
 print('key',y)
 for j,k in enumerate(d['ranks']):
  t=423+17*j;txt(left,t,['I','II','III'][j],'B',9,teal)
  for col,v in enumerate(k):txt(start+col*23,t,str(v),'M',10.2,ink,'c')
 line(472)
 h2(496,'Doslovné čtení');txt(right,496,str(len(plain))+' transponovaných písmen','S',9,dim,'r')
 textbegin=left+35
 for row,seg in enumerate(textwrap.wrap(plain,56)):
  t=519+row*17
  txt(left+25,t,str(row*56+1),'M',8.5,dim,'r')
  for j,a in enumerate(seg):
   idx=row*56+j+1;x=textbegin+j*8.46;col=ink;f='M'
   if idx in d['edits']:
    box(x-1,t-10,8.46,13,rose);col=red;f='MB'
   if plain.index('TISU')<idx<=plain.index('TISU')+4:col=teal;f='MB'
   txt(x,t,a,f,10.6,col)
 changes='    '.join(str(q)+' '+plain[q-1]+'→'+b.upper() for q,b in d['edits'].items())
 txt(left,616,'Opravy ve čtenářské verzi podle pozice v otevřeném textu','B',9.3,red)
 txt(left,636,changes,'M',9.7,red)
 line(654)
 a=plain.index('AKOPOMSTU')
 note=['Ve Stockholmu slouží X jako oddělovač vět, na konci je i výplň.','V Bernu nejsou oddělovače X. V záhlaví lze číst 3370, na listu je 54 pětic.'][i]
 para(left,670,'<b>Kontrola klíčů</b><br/>Z '+str(a)+' zadaných písmen se shodovalo '+str([118,114][i])+'. Zbývajících '+str(len(plain)-a)+' znaků bylo při opakovaném hledání skryto. Po opětovném zašifrování doslovného výstupu se shodovalo všech '+str(len(plain))+' písmen šifry. Pomocná pětice se vkládá zvlášť. '+note,size=10.1,lead=14.7)
 x=link(left,764,'HCPortal · '+str(hcp),'https://crypto.hcportal.eu/dashboard/cryptograms/'+str(hcp))
 link(x,764,'Obálka spisu',['https://api.hcportal.eu/media/1149/conversions/27061655400654-large.jpg','https://api.hcportal.eu/media/1140/conversions/44411655400642-large.jpg'][i])
 c.showPage()
c.save()
