"""Third pass. All alignments and word boundaries below are explicit hypotheses.
This checks implications, transcription support and counterexamples, not authorship.
Run python3 parallels.py [--full fr.json.gz index.dic] [--opava PATH_TO_DATA].
"""
from collections import Counter
import argparse, hashlib, json, re
from audit import frame, rows, raw, target, ab
from lexical import split, words
from check import ROOT, IN, read, parse, norm

base130 = [rows('n130_reading_'+v+'.txt') for v in 'AB']
tokens = [(ref,i,v,plain) for ref,row in target.items() for i,(v,plain) in enumerate(row)]
def exact(start,seq):
    for (r,i,v,plain),n in zip(tokens[start-1:start-1+len(seq)],seq,strict=True):
        assert plain and v==(n,) and all(n in a[r][i] for a in ab),(r,i,n)
    return seq

def variants(start):
    r,i,_,_=tokens[start-1]
    return tuple(sorted(a[r][i]) for a in ab)

def options(eq,seed=None):
    sols=[seed or {}]
    for ns,s in eq:
        sols=[out for d in sols for out in split(norm(s),ns,d,len(norm(s)))]
    return sols

def distinct(sols,*ns):
    return sorted({tuple(d.get(n) for n in ns) for d in sols})

def day():
    short=frame('f973r L01',1,[66,759,900],'f976v L14','au moment')
    long=frame('f970r L03',8,short+[136],'f974v L05','au moment même')
    frame('f971v L01',13,[84,155,136],'f975v L05','en angleterre même')
    frame('f884 L01',2,[302],'f884 T01','le')
    frame('f970v L03',3,[307],'f974v L17','le mouvement')
    frame('f971v L02',13,[909],'f975v L07','quelque')
    exact(223,[993,909,716])
    for le in [302,307]:
        phrase=frame('f970r L07',11,[le,716,136],'f974v L09','le jour même')
        eq=[(short,'au moment'),(long,'au moment même'),([le],'le'),(phrase,'le jour même')]
        sols=options(eq)
        assert distinct(sols,136,716)==[('meme','jour')]
        print('LE',le,'joint splits',len(sols),'136/716',distinct(sols,136,716),
              'without LE anchor',distinct(options(eq[:2]+eq[3:]),716))
    # Do not silently identify the tense or read an hour.
    frame('f970v L07',7,[771,839,1191,674,154],'f975 L01',"avait pensé que c'était")
    frame('f971v L09',5,[4,66,1071],'f975v L16','4 au soir')
    exact(241,[500,1064,993,28,839])

def prendre():
    p=frame('f884v L04',5,[525,432],'f884v T04','prendre')
    ra=exact(184,[659,525,400])
    rp=frame('f970r L06',2,[659,575,556,457],'f974v L07','rapproche')
    pr=frame('f970v L09',2,[556,251,673],'f975 L03','profiter')
    frame('f970r L12',9,[556,104],'f974v L14','propre')
    eq=[(p,'prendre'),(ra,'rapporte'),(rp,'rapproche'),(pr,'profiter')]
    res=options(eq)
    assert len(res)==15 and distinct(res,659,525,575,432)==[('ra','p','p','rendre')]
    print('PRENDRE, RAP PORTE is conjectural',len(res),distinct(res,659,525,575,432))
    for j in (0,1,3):
        subset=options(eq[:j]+eq[j+1:])
        print('omit',eq[j][1],len(subset),'575',distinct(subset,575))
    # Test the implied value 432 against this separate window.
    frame('f970r L09',6,[432],'f974v L11','rendre')
    frame('f884v L08',7,[1039,9],'f884v T08','disposés')
    exact(61,[575,432,9])
    # Negative controls for 575.
    other=frame('f971r L01',9,[575,655],'f975 L10','tantot')
    assert not options(eq+[(other,'tantot')])
    print('Forcing a single literal 575 also in tantot: 0 solutions.')
    print('61 alternatives',variants(61),'130 B SUPPOSITION',base130[1]['f884v L12'].split()[10])

def plural():
    ev=frame('f971r L08',6,[116,1175,633],'f975 L17','éviter')
    vi=frame('f971r L08',13,[1175,200,1041,461],'f975 L17','vinssent')
    rs=options([(ev,'eviter'),(vi,'vinssent')],{200:'n',1041:'s'})
    print('1175/461 with N,S',distinct(rs,1175,461))
    assert distinct(rs,1175,461)==[('vi','sent')]
    frame('f972r L01',12,[415,162],'f976 L05','paraissaient')
    frame('f972r L01',12,[415,167],'f976 L05','paraissaient')
    cand=options([(exact(51,[415,461]),'paraissent'),([415,162],'paraissaient')],{461:'sent'})
    print('415,162,461',distinct(cand,415,162,461),'opening variant',variants(4))
    assert distinct(cand,415,162,461)==[('parais','saient','sent')]
    assert not options([([415,461],'paraissent'),([415],'parait')],{461:'sent'})
    frame('f970r L01',11,[415,1077,56],'f974v L03','on aurait fait')
    frame('f972r L06',9,[155,344,735],'f976 L10',"anglaise et j'ai")
    frame('f969v L02',6,[388],'f974 L10','cette négociation')
    frame('f969v L09',1,[388,556,454,1054],'f974 L16','cette prolongation')
    frame('f970v L05',2,[255,388,1061],'f974v L19','dans cette persuasion')
    exact(90,[344,731,693,1021,718,1027])
    for r,j in [('f884 L10',4),('f884v L04',7)]:
        choices=[a[r].split()[j-1] for a in base130]
        assert '388|344' in choices[0] and '344' in choices[1]
        print('130 CETTE',r,j,*choices)

def sacrifice():
    aff=frame('f970r L04',6,[828,251,621,606],'f974v L06','affirme')
    fixe=frame('f970r L05',10,[251,1098],'f974v L07','fixé')
    bass=frame('f884 L01',6,[952,959,395],'f884 T01','Bassano')
    ind=frame('f884v L10',7,[829,649,953],'f884v T10','indices')
    first=frame('f970r L02',3,[959,251,253],'f974v L04','sacrifices')
    second=frame('f970r L09',14,[663,495,251,953],'f974v L12','sacrifices')
    seed=options([(aff,'affirme'),(fixe,'fixe'),(bass,'bassano'),(ind,'indices')],{621:'r'})
    assert distinct(seed,251)==[('fi',)]
    word='sacrifices'
    hits=set()
    for n in range(7):
        for i in range(len(word)-n+1):
            t=word[:i]+word[i+n:]
            for d in seed:
                for sol in options([(first,t),(second,t)],d):
                    hits.add((t,sol[663],sol[495],sol[251],sol[953],sol[959],sol[253]))
    print('All common contiguous deletion results',sorted(hits))
    assert hits=={('safices','s','a','fi','ces','sa','ces')}
    keep=[v for d in seed for v in options([(first,'safices'),(second,word)],d)]
    print('Second occurrence literal, 495',distinct(keep,495))
    assert keep and ('a',) not in distinct(keep,495)
    exact(26,[495,16,200,775]); exact(273,[120,1161,943,775])
    exact(337,[429,495,1101,494]); exact(429,[744,120,1101,494])
    frame('f884v L06',4,[643,1093],'f884v T06','savoir')
    frame('f971r L14',4,[509,1093],'f975v L04','pu voir')
    bas=options([([643,1093],'savoir'),([952,643,395],'Bassano')],{1093:'voir'})
    assert distinct(bas,952,643,395)==[('bas','sa','no')]
    print('Literal BASSANO with VOIR',distinct(bas,952,643,395),'#216-217',exact(216,[952,1200]))

def bridges():
    # Deliberately do not use the target RAPPORTE here. Normalize interchangeable
    # i/j only for this branch. Alignment to CUIRASSIER is still a hypothesis.
    cross=[
        (frame('f970r L06',1,[718,659,575,556,457],'f974v L07','se rapproche'),'se rapproche'),
        (frame('f970r L10',5,[718,454],'f974v L12','selon'),'selon'),
        (frame('f969v L09',2,[556,454,1054],'f974 L16','prolongation'),'prolongation'),
        (frame('f972v L01',5,[633,606,707],'f976v L01','termes'),'termes'),
        (frame('f973r L01',10,[751,467,525,1101,730,707],'f976v L14',"j'apprends"),'iapprends'),
        (exact(251,[930,28,751,659,707,894,758]),'cuirassier'),
        ([525,432],'prendre'),
        (frame('f884v L12',10,[681,525,192],'f884v T12','supposition'),'supposition')]
    q=options(cross)
    print('Second route to PRENDRE',len(q),distinct(q,659,575,525,432,707,1101))
    assert distinct(q,659,575,525,432,707)==[('ra','p','p','rendre','s')]
    print('Without cavalry proposal',distinct(options(cross[:5]+cross[6:]),659,575))
    assert distinct(options(cross,{467:'ap',730:'d'}),1101)==[('ren',)]
    print('With 467 AP, 730 D, 1101 REN. Compare',exact(339,[1101,494]),exact(431,[1101,494]))
    frame('f884 L06',12,[1039,239],'f884 T06','dispenser')
    print('#63 without guessed DIS',distinct(options([([1039,239],'dispenser'),([1039,9],'disposes')]),1039,9))
    equations=[]
    for r,j,ns,t,s in [
        ('f970r L05',7,[1009],'f974v L07','au'),
        ('f970r L05',8,[633,437],'f974v L07','terme'),
        ('f971r L08',6,[116,1175,633],'f975 L17','éviter'),
        ('f971r L08',13,[1175,200,1041,461],'f975 L17','vinssent'),
        ('f970v L02',9,[1041,3],'f974v L17',"s'est"),
        ('f972r L01',2,[200,1009,747],'f976 L04',"n'aurait"),
        ('f971r L02',8,[351,1175,575],'f975 L11','évitant')]:
        equations.append((frame(r,j,ns,t,s),s))
    out=options(equations)
    print('Control-only branch:',out)
    assert len(out)==1 and (out[0][461],out[0][575])==('sent','tant')
    assert not options(equations+[cross[0]])

def verb_sets(vocab):
    eq=[([1175,200,1041,461],'vinssent'),(exact(27,[16,200,775]),'langres'),
        (exact(132,[505,1041,1102,740,454]),'postillon'),([415,162],'paraissaient')]
    cases=[eq,eq[:-1]+[([415,162,777],'paraissaientfort')],eq[:1]+eq[2:],eq[:2]+eq[3:]]
    return [sorted({s[415]+s[461] for s in options(case)}&vocab) for case in cases]

def geo():
    exact(333,[327,140,877])
    frame('f972r L03',6,[78,327,740,879,712,835,415],'f976 L07','Wellington')
    frame('f972v L04',5,[489,930,78,221,639],'f976v L04','sécurité')
    frame('f971r L07',2,[930,78,89,778],'f975 L15','culable')
    for s in ['velington','vvelington','vellington','vvellington']:
        models=options([([78,327,740,879,712,835,415],s)],
                       {78:'v',740:'l',879:'in',712:'g',835:'t',415:'on'})
        print('Wellington normalization',norm(s),distinct(models,327))
    print('If 327 can alternate VE/VES: VES + OU + L. Not a unique geographic identification.')
    exact(361,[1172,555])
    print('Transport last group A/B',variants(363))

def transport(vocab):
    return [sorted(w for w in vocab if re.fullmatch(pre+'[a-z]{1,%d}'%k+post,w))
            for pre,k,post in [('trans',4,''),('trans',4,'s'),('trans',5,''),('tran',4,'')]]

def titles(vocab):
    results=[]
    for word in ('interroge','interoge'):
        for cap in [4,8]:
            starts=sorted({d[814] for d in split(word,[814,430,657],{657:'ge'},cap)})
            for code,mid in [(963,'[a-z]{1,%d}'%cap),(943,'n')]:
                for tail in ('dan','da','d'):
                    exp='(?:'+'|'.join(starts)+')'+mid+tail+'[a-z]{0,%d}'%(cap-len(tail))
                    hits=sorted(w for w in vocab if re.fullmatch(exp,w))
                    results.append([word,cap,code,tail,len(hits),hits if len(hits)<=20 else []])
    return results

def intendant(paths):
    frame('f971v L05',8,[911],'f975v L10','dans son')
    frame('f971v L06',10,[319,181,911],'f975v L12','à mettre dans')
    frame('f969r L04',1,[1172,1123,181],'f974 L04','transmettre')
    exact(140,[814,430,657])
    exact(439,[814,963,911])
    assert variants(440)==([943,963],[963])
    cache=ROOT/'title_candidates.json'
    if paths:
        sets=[]
        for i,name in enumerate(paths):
            vocab=words(name,i)
            sets.append([titles(vocab),verb_sets(vocab),transport(vocab)])
        if cache.exists():assert sets==json.loads(read(cache))
        else:cache.write_text(json.dumps(sets,ensure_ascii=False,indent=1)+'\n')
    else:sets=json.loads(read(cache))
    for label,x,y in zip(['trans 4','trans 4 + s','trans 5','tran 4'],sets[0][2],sets[1][2]):
        print(label,len(x),len(y),sorted(set(x)&set(y)))
    assert set(sets[0][2][0])&set(sets[1][2][0])=={'transport'}
    for name,(pool,verbs,_) in zip(('historical','Hunspell'),sets):
        print(name,'verbs: base / extra group / omit Langres / omit postillon',verbs)
        assert verbs[0]==(['paraissent'] if name=='historical' else [])
        for row in pool:
            w,cap,n,t,count,hit=row
            if w=='interroge' and (t=='dan' or (n==943 and cap==4)):
                print(name,*row)
            if w=='interroge' and cap==4 and n==943 and t=='dan':
                assert hit==['intendant'] and count==1

def book():
    # Raw alternatives, including ones hidden in the merged transcription.
    for vs in (base130,raw):
        dif=Counter()
        for ref,line in vs[0].items():
            a,b=line.split(),vs[1].get(ref,'').split()
            if len(a)!=len(b): continue
            for x,y in zip(a,b):
                x,y=x.lstrip('_'),y.lstrip('_')
                if not x.isdigit() or not y.isdigit() or len(x)!=len(y):continue
                pairs=[i+j for i,j in zip(x,y) if i!=j]
                if len(pairs)==1:dif.update(pairs)
        print('A/B one differing digit',sum(dif.values()),'2->7',dif['27'],'7->2',dif['72'])
    assert variants(4)==([164,264],[164])
    assert variants(95)==([1027],[1027])
    assert variants(363)==([233],[293])
    frame('f970v L12',11,[1027,449],'f975 L08','Paris')
    frame('f971r L04',13,[798,449],'f975 L13','Paris')
    frame('f884v L10',1,[50,1027],'f884v T10','ouvertures')
    print('No.130 23:',*[a['f884 L01'].split()[-2:] for a in base130])
    print('119 and 309',variants(119),variants(309))
    assert '855|355' in base130[0]['f884 L01'] and base130[1]['f884 L01'].endswith('1 855')

def stats(target,other):
    count=Counter(target)
    controls=set(other)
    hits=[n for n in target if n and n in controls]
    repeat=[n for n in target if n and n not in controls and count[n]>1]
    alone=[n for n in target if n and n not in controls and count[n]==1]
    result=(len(target),sum(bool(n) for n in target),len(set(target)-{None}),
            len(hits),len(set(hits)),len(repeat),len(alone))
    print('all, usable, distinct, in controls, distinct in controls, repeat only, isolated:',result)
    return result

def compare(folder):
    def plain(name):
        return [v[0] if certain else None for row in parse(name).values() for v,certain in row]
    print('Caulaincourt')
    fr=stats(plain('n131_consensus.txt'),plain('n130_merged.txt')+plain('n170_consensus.txt'))
    assert fr[:4]==(465,440,229,357) and fr[-2:]==(42,41)
    # Compare contiguous windows the same length as the short 1915 witness.
    # Preserve the order, never join two different documents, keep only
    # windows with 28 ordinary items (including no disputed position).
    clean=[n for n in plain('n131_consensus.txt') if n]
    scores=[]
    for name in ['n130_merged.txt','n170_consensus.txt']:
        d=plain(name)
        print(name,len(d),'slots,',sum(bool(n) for n in d),'usable')
        for i in range(len(d)-27):
            bag=set(d[i:i+28])
            if None not in bag:
                scores.append(sum(n in bag for n in clean))
    from statistics import median
    print('28 ordinary codes: windows, median, maximum',len(scores),median(scores),max(scores))
    assert (len(scores),median(scores),max(scores))==(152,34,50)
    if folder:
        def nums(name):
            p=folder/name
            digest=hashlib.sha256(p.read_bytes()).hexdigest()
            print(name,digest)
            assert digest=={'target.txt':'0b30f4145317af0de0ddcd20f447e26a7c78593aef20d2953d696722e1897da5',
                            'comparison.txt':'b503e0938f9c8d74495bde4dafa001c79e7e1192e36ee3c2f64a295f85878cc5'}[name]
            return [n for n in read(p).split() if n.isdigit()]
        print('Opava')
        de=stats(nums('target.txt'),nums('comparison.txt'))
        assert de[:4]==(52,52,41,12) and de[-2:]==(12,28)

if __name__=='__main__':
    from pathlib import Path
    p=argparse.ArgumentParser()
    p.add_argument('--full',nargs=2)
    p.add_argument('--opava',type=Path)
    args=p.parse_args()
    day()
    prendre()
    plural()
    bridges()
    geo()
    sacrifice()
    intendant(args.full)
    book()
    compare(args.opava)
