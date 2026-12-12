from aug import *
trials=[]
for x in [part[0][:-5]+'x',part[0][:-5]+'',part[0][:-5].replace('oznamte','oznam')+'x',part[0][:-5].replace('ministerstvo','mzv')+'x','']:
 for q in ['x','']:
  for r in ['x','']:
   for u in ['x','']:
    y=part[2]+q+part[3]+r+part[4]+u
    if len(x)+len(y)>215:continue
    for v in [y,y.replace('vymente','vymen')]:
     a=x+v.rjust(215-len(x),'?')
     trials.append(a)
for x in ['oznamtepisomne','oznampisomne','pisomneoznamte','pisomneoznam']:
 for v in ['ministerstvo','mzv','ministerstvo'.replace('ministerstvo','min')]:
  for q in ['x','']:
   for r in ['x','']:
    a=x+part[0][14:-5].replace('ministerstvo',v)+q+part[2]+r+part[3]
    if len(a)<=215:trials.append(a.ljust(215,'?'))
for x in dict.fromkeys(trials):print(x,s)
