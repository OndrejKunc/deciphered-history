"""Cross-check selected words using 130 and 170/171 only to constrain the splits.
Retrospective test. The windows are human hypotheses, chosen after seeing 131.
No target readings or grades are read from units.txt or positions.tsv.
"""
import argparse, csv, hashlib, json, re
from pathlib import Path
from check import ROOT, IN, read, norm
from parallels import frame, exact, variants, options, distinct, words, tokens
from audit import raw

def aligned(rows):
    out=[]
    for r,j,ns,t,s in rows:
        key=frame(r,j,ns,t,s)
        out.append((key,norm(s).replace("j","i")))
    return out

def control():
    return aligned([
      ('f969v L02',9,[621,280,509,116],'f974 L11','rompue'),
      ('f973r L02',12,[740,319,621,806,1102,245],'f976v L16',"l'armistice"),
      ('f970r L03',6,[781,806],'f974v L05','remis'),
      ('f973v L03',2,[245,881,150,829],'f976v L18','ce matin'),
      ('f969r L01',2,[821,781,150],'f974 L02','Floret'),
      ('f972r L05',12,[821,693,150],'f976 L09','Floret'),
      ('f970r L06',1,[718,659,575,556,457],'f974v L07','se rapproche'),
      ('f970r L10',5,[718,454],'f974v L12','selon'),
      ('f969v L09',2,[556,454,1054],'f974 L16','prolongation'),
      ('f970r L05',8,[633,437],'f974v L07','terme'),
      ('f971r L08',6,[116,1175,633],'f975 L17','éviter'),
      ('f971r L08',13,[1175,200,1041,461],'f975 L17','vinssent'),
      ('f970v L02',9,[1041,3],'f974v L17',"s'est"),
      ('f972r L01',2,[200,1009,747],'f976 L04',"n'aurait"),
      ('f970r L05',7,[1009],'f974v L07','au'),
      ('f970v L07',14,[450,800,977,17],'f975 L02','imaginé'),
      ('f884 L02',1,[800],'f884 T02','à'),
      ('f971v L04',11,[17],'f975v L09','ne'),
      ('f973r L01',3,[900],'f976v L14','ment'),
      ('f972v L01',5,[633,606,707],'f976v L01','termes'),
      ('f973r L01',10,[751,467,525,1101,730,707],'f976v L14',"j'apprends"),
      ('f972v L07',3,[751,84],'f976v L06',"j'en"),
      ('f971v L12',7,[419,758],'f976 L01','hier'),
      ('f973r L01',4,[45],'f976v L14','du'),
      ('f884 L01',3,[45,930],'f884 T01','duc'),
      ('f884 L09',11,[894],'f884 T09','si')])

def project(sols,start,ns):
    fields=[]
    for i,n in enumerate(ns,start):
        assert n in tokens[i-1][2], (i,n)
        fields.append(sorted({s.get(n,'?') for s in sols}))
    print(start,ns,fields)
    return fields

def courier(sols):
    more=aligned([
      ('f971v L12',11,[1064],'f976 L01','heures'),
      ('f970v L07',12,[904],'f975 L02','un moyen'),
      ('f973r L01',9,[811],'f976v L14','courrier'),
      ('f971r L08',1,[453],'f975 L16','autrichiens'),
      ('f884 L03',3,[996],'f884 T03','dit'),
      ('f973r L02',7,[996],'f976v L15','dit'),
      ('f971v L10',4,[30],'f975v L17','avoir'),
      ('f971v L10',5,[1048],'f975v L17','rien'),
      ('f972r L09',3,[140],'f976 L13','empêcher ou faciliter'),
      ('f884 L01',2,[302],'f884 T01','le'),
      ('f884 L05',8,[264],'f884 T05','que'),
      ('f972r L06',11,[735],'f976 L10',"j'ai"),
      ('f971r L08',4,[56],'f975 L17','fait')])
    # Restrict the longer phrases checked with their neighbors to one group each.
    more[1]=([904],'un')
    more[8]=([140],'ou')
    assert all(len(ns)==1 for ns,w in more)
    fixed={ns[0]:w for ns,w in more}
    assert all(k not in s or s[k]==v for s in sols for k,v in fixed.items())
    keys=[{**s,**fixed} for s in sols]
    gloss=set(read(IN/'n170_gloss_anchors.tsv').splitlines())
    for line in ['f970v L07 12 un','f973r L01 9 courrier','f973r L02 7 dit',
                 'f971v L10 4 avoir','f971v L10 5 rien','f973r L01 3 ment']:
        assert line[:9]+'\t'+line[10:].replace(' ','\t') in gloss
    project(keys,120,exact(120,[1064,904,811,453]))
    project(keys,131,exact(131,[302,505,1041,1102,740,454,264,735,56]))
    answer=project(keys,143,exact(143,[996,200,30,1048,140,751]))
    assert answer==[[s] for s in ['dit','n','avoir','rien','ou','i']]
    assert project(keys,247,[693,977,900])==[['re'],['gi'],['ment']]
    print('248 and 250 A/B',variants(248),variants(250))
    project(keys,251,exact(251,[930,28,751,659,707,894,758]))
    return keys

def additional():
    # 878 is not in the TSV of automatically selected pencil glosses.
    exact(237,[878,419,758,800,500,1064,993,28,839])
    line=next(l for l in read(IN/'n170_reading_A.txt').splitlines()
              if l.startswith('f971v L13 : sous'))
    assert 'g14 « a »/« af »' in line
    frame('f971v L13',14,[878,796,264,664],'f976 L03',"a dit qu'ici")
    print("878: end of pencil note:",line.split('g14')[-1])
    frame('f970v L07',7,[771,839],'f975 L01','avait pensé')
    frame('f970v L04',10,[307],'f974v L19','le Rhin')
    frame('f971r L02',11,[307],'f975 L11','le combat')
    exact(424,[574,959,53,307,36])
    assert not options([([53,307],'personne')],{307:'le'})
    print('53 307 as PERSONNE with 307=LE: impossible')
    frame('f969v L12',1,[808,150],'f974v L01','tort')
    print('808 + T = TORT (assuming 808, not 404/804):',
          distinct(options([([808,150],'tort')],{150:'t'}),808))
    exact(15,[808,943,503,781])
    exact(333,[327,140,877])

def construction():
    eq=[]
    for r,j,ns,t,s in [
      ('f970v L04',4,[363,740,13],'f974v L19','allait'),
      ('f970v L12',13,[363,89,298],'f975 L08','allait'),
      ('f969v L04',7,[89,101],'f974 L12','la paix'),
      ('f884 L09',6,[101],'f884 T09','paix'),
      ('f973r L02',12,[740,319,621,806,1102,245],'f976v L16',"l'armistice"),
      ('f969v L05',7,[1151,1102,943,84,370,444],'f974 L13','continentale'),
      ('f971r L03',9,[574,844,1141],'f975 L12','détruire'),
      ('f971r L12',5,[574],'f975v L02','de')]:
        eq.append((frame(r,j,ns,t,s),s))
    exact(293,[1151]); exact(295,[298])
    assert variants(294)==([844],[644])
    z=options(eq)
    out=distinct(z,1151,844,298,1141)
    assert len(z)==4175 and len(out)==10
    print('CONSTRUIT',len(z),out)
    return [out,distinct(options(eq[:-1]),1151,844,298,1141)]

def stem_pairs(out,vocab):
    hits=set(); checked=set(); single=set(); raw=set()
    for a,b,c,d in out:
        t=a+b
        if t+c in vocab: raw.add(t+c)
        for i in range(len(t)+1):
          for l in 'abcdefghijklmnopqrstuvwxyz':
            k=t[:i]+l+t[i:]
            if k+c in vocab: single.add(k+c)
            if k+d in vocab:
              checked.add(k+d)
              if k+c in vocab: hits.add((k+c,k+d,a,b,c,d,l))
    return [sorted(x) for x in [raw,single,checked,hits]]

def link(v,cap,n='n',elision=True,paired=True):
    # At #140 and #439 the same number 814 opens two separate words.
    # Require -GE/-GER after fait. Test 911 as DAN + zero or one letter.
    beginnings={}
    for title in sorted(v):
        if elision and title[0] not in 'aeiouyh':continue
        for i in range(1,cap+1):
            if re.fullmatch(n+'dan[a-z]?',title[i:]):
                beginnings.setdefault(title[:i],[]).append(title)
    pairs=set()
    for word in sorted(v):
        if not word.endswith('ge') or (paired and word+'r' not in v):continue
        for i in range(1,cap+1):
            if 1<=len(word)-i-2<=cap:
                for t in beginnings.get(word[:i],[]):
                    pairs.add((word,t,word[:i]))
    return sorted(pairs)

def dictionary(vocabs,keys,cases):
    def pattern(ns):
        parts=[]
        for n in ns:
            choices=sorted({d[n] for d in keys if n in d})
            parts.append('(?:'+'|'.join(choices)+')' if choices else '[a-z]+')
        return ''.join(parts)
    patterns=[pattern([505,1041,1102,740,454]),pattern([930,28,751,659,707,894,758])]
    # Check the combination for each match against a single consistent key.
    out={'patterns':patterns,'lists':[]}
    for v in vocabs:
        hits=[]
        for rx,ns in zip(patterns,[[505,1041,1102,740,454],[930,28,751,659,707,894,758]]):
            matches=sorted(w for w in v if re.fullmatch(rx,w))
            from lexical import split
            hits.append([w for w in matches if any(list(split(w,ns,d,len(w))) for d in keys)])
        out['lists'].append([hits,[stem_pairs(c,v) for c in cases]])
    both=vocabs[0]&vocabs[1]
    for label,kwargs in [('short',{}),('no elision',dict(elision=False)),
           ('no infinitive',dict(paired=False)),('consensus',dict(n='[a-z]{1,4}')),
           ('longer',dict(cap=8))]:
        pairs=link(both,**{'cap':4,**kwargs})
        out[label]=[len(pairs),sorted({x for x,t,k in pairs}),pairs if len(pairs)<20 else []]
    return json.loads(json.dumps(out))

def gazetteer(path):
    assert hashlib.sha256(path.read_bytes()).hexdigest()=='fb8d44ed1d10056cea8fb62e9d09b260bee61d5cfb8f6c08e19a4a4a6f935a15'
    with path.open(newline='',encoding='utf-8') as fp:
        rows=[(r['NCC'].replace(' ',''), r['DEP'], r['LIBELLE']) for r in csv.DictReader(fp)
              if r['TYPECOM']=='COM']
    assert len(rows)==34875
    out={}
    for pat in ['TON[A-Z]+RE','TORN[A-Z]+RE','[A-Z]{1,4}N[A-Z]{1,4}RE','[A-Z]{1,4}OUL','VARC[A-Z]*','CHAUMO[A-Z]{1,4}']:
        hits=sorted([[name,dep] for s,dep,name in rows if re.fullmatch(pat,s)])
        out[pat]=[len(hits),hits if len(hits)<20 else [x for x in hits if x[1] in {'21','10','52','89','70'}]]
    return out

def main():
    if not __debug__: raise RuntimeError('Assertions required')
    arg=argparse.ArgumentParser()
    arg.add_argument('--full',nargs=2,metavar=('FRENCH','DIC'))
    arg.add_argument('--communes',type=Path)
    args=arg.parse_args()
    eq=control()
    sols=options(eq)
    assert len(eq)==26 and len(sols)==360
    print(len(eq),'selected controls,',len(sols),'joint splits')
    for idx,alt,code in [(5,([891,693,150],'floret'),693),(15,([450,800,977,12],'imagine'),977),
                         (17,None,977),(7,None,454)]:
        other=options(eq[:idx]+([alt] if alt else [])+eq[idx+1:])
        print('Change',eq[idx],'to',alt,len(other),'splits,',code,distinct(other,code))
    keys=courier(sols)
    additional()
    cases=construction()
    exact(140,[814,430,657])
    exact(438,[877,814,963,911])
    assert variants(440)==([943,963],[963])
    cache=ROOT/'witness.json'
    stored=json.loads(read(cache)) if cache.exists() else {}
    if args.full:
        calc=dictionary([words(name,i) for i,name in enumerate(args.full)],keys,cases)
        if 'dictionary' in stored: assert stored['dictionary']==calc
        stored['dictionary']=calc
    if args.communes:
        towns=gazetteer(args.communes)
        if 'towns' in stored:assert stored['towns']==towns
        stored['towns']=towns
    if not cache.exists() and args.full and args.communes:
        cache.write_text(json.dumps(stored,ensure_ascii=False,indent=2)+'\n',encoding='utf-8')
    data=stored['dictionary']
    assert data['short'][2]==[['interroge','intendant','inte']]
    h,m=[d[0] for d in data['lists']]
    assert set(h[0])&set(m[0])=={'postillon'} and h[1]==[] and m[1]==['cuirassier']
    print('Dictionary check',data)
    print('Commune name check',stored['towns'])
if __name__=='__main__': main()
