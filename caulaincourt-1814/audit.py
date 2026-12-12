"""Re-test control alignments and dictionary assumptions. Python 3.10+.
The hand-selected windows and readings are part of the hypothesis.
No units or grades from the target are supplied to the split solver.
"""
import json, re, sys
from collections import Counter
from check import ROOT, IN, parse, check_ab, norm, read
from lexical import words, split

def rows(name, letter='L'):
    return dict(re.findall(r'^(f\d+[rv]? '+letter+r'\d+): (.*)$',read(IN/name),re.M))

plain=rows('n171_plain_for_alignment.txt')
inter=rows('n130_merged.txt','T')
raw=[rows('n170_reading_'+v+'.txt') for v in 'AB']
raw130=rows('n130_merged.txt')
target=parse('n131_consensus.txt')
ab=check_ab()

def get(seq,ref,index,n):
    keys=list(seq)
    result=[]
    for k in keys[keys.index(ref):]:
        result+=seq[k].split()
        if len(result)>=index-1+n:break
    return result[index-1:index-1+n]

def frame(ref,index,nums,textref,phrase):
    """Check selected numbers against both transcriptions, not the EM key.
    Check for the normalized clear-text substring on the named line or across
    a line break. Matching the two windows to one another is a human decision.
    """
    doc=inter if ref.startswith('f884') else plain
    keys=list(doc)
    at=keys.index(textref)
    line=norm(doc[textref])
    full=line+norm(doc[keys[at+1]] if at+1<len(keys) else '')
    assert 0<=full.find(norm(phrase))<len(line),(textref,phrase)
    matches=[]
    for src in ([raw130] if doc is inter else raw):
        line=get(src,ref,index,len(nums))
        assert len(line)==len(nums)
        matches.append([str(n) in re.findall(r'\b\d+\b',s.split('[')[-1].lstrip('_')) for n,s in zip(nums,line)])
    assert all(map(any,zip(*matches))),(ref,index,nums,matches)
    print(ref,index,' '.join(map(str,nums)),'/',textref,phrase,'/'.join(''.join('+' if x else '-' for x in z) for z in matches))
    return nums

def solve(equations,initial=None,limit=4):
    sols=[initial or {}]
    for ns,word in equations:
        sols=[out for d in sols for out in split(norm(word),ns,d,limit)]
        assert sols,(ns,word)
    return sols

def values(sols,n):
    return sorted({d[n] for d in sols})

def show(title,sols,ns):
    print(title,len(sols),{n:values(sols,n) for n in ns})

def controls():
    print('Control windows: + = candidate included in A/B (merged only for 130)')
    a=frame('f973r L02',12,[740,319,621,806,1102,245,438,449,280,509,1200],'f976v L16',"l'armistice sont rompues")
    b=frame('f969v L02',9,[621,280,509,116,684,12,889],'f974 L11','rompue il ne se')
    frame('f970r L07',7,[621,280,509,351],'f974v L09','rompue')
    m=frame('f970r L12',5,[800,208,774,621],'f974v L14','amour')
    f=frame('f970r L04',6,[828,251,621,606],'f974v L06','affirme')
    frame('f884v L04',4,[509],'f884v T04','pu')
    frame('f884v L06',8,[438],'f884v T06','sont')
    frame('f973v L03',2,[245,881,150,829],'f976v L18','ce matin')
    # Only the three control words in 170 are needed to bound R. The short
    # seeds use the indicated divisions pu / a / ce. Also run seed-free.
    core=[(b[:4],'rompue'),(a[7:],'rompues'),(a[:6],'larmistice')]
    for seed in ({},{509:'pu',319:'a',245:'ce'}):
        sols=solve(core,seed)
        show('3 controls '+str(seed),sols,[621,449,280,509,1200])
    allsol=solve(core+[(m,'amour'),(f,'affirme')])
    show('5 controls, no seeds',allsol,[621,449,280,509,1200])
    assert values(allsol,621)==values(allsol,449)==['r']
    extended=solve(core,limit=8)
    show('3 controls, no seeds, up to 8 letters',extended,[621,449])
    assert values(extended,621)==values(extended,449)==['r']
    # Unambiguous documents only, addition of an explicit PU and E segmentation.
    base=solve(core+[(f,'affirme')],{509:'pu',116:'e'})
    show('4 controls without amour, PU and E',base,[621,449,280,509,1200])
    lu=frame('f969r L01',12,[916],'f974 L02','lu')
    lutte=frame('f969v L09',6,[916,835,639],'f974 L17','lutte')
    ajout=frame('f971r L13',13,[800,751,140,639],'f975v L04','a ajouté')
    reg=frame('f970r L01',1,[781,775,835,679],'f974v L03','regrète')
    # A includes the root RE as a minority option, alternative 81 remains.
    for seed in ({},{140:'ou',781:'re',679:'e'}):
        sols=solve([(lu,'lu'),(lutte,'lutte'),(ajout,'ajoute'),(reg,'regrete')],seed)
        show('REGRETE '+str(seed),sols,[835,639,775,781])
    for r,i,ns,t,s in [
        ('f970v L06',10,[886,371,450],'f974v L21',"de l'Empereur d'autriche"),
        ('f971v L05',3,[886,155],'f975v L10',"de l'angleterre"),
        ('f971v L14',11,[886,950,806,1102,245],'f976 L04',"de l'armistice"),
        ('f972r L06',7,[886,424,155],'f976 L10',"de l'armée anglaise"),
        ('f972r L07',3,[886,112],'f976 L10',"de l'occasion"),
        ('f972v L04',10,[886,43],'f976v L04',"de l'allemagne"),
        ('f969r L08',6,[366,101,74],'f974 L08','de la paix générale'),
        ('f969v L09',5,[366,916,835,639],'f974 L16','de la lutte'),
        ('f972r L09',7,[366,101],'f976 L13','de la paix'),
        ('f971v L08',3,[366,101],'f975v L14','de la paix'),
        ('f969v L02',3,[744,623,669],'f974 L10','il dit que'),
        ('f970r L07',1,[1041,224,800,1093],'f974v L09',"s'attendre à voir"),
        ('f970v L03',9,[588,474],'f974v L18','leur armée'),
        ('f884 L04',4,[926],'f884 T04','qui'),
        ('f971r L07',15,[1065,453,800,15,56,376],'f975 L16','les autrichiens ont tout fait pour'),
        ('f971v L02',12,[1191,909,187],'f975v L07','que quelque desir'),
        ('f970v L13',17,[935,786],'f975 L09','épuiserait'),
        ('f884v L09',7,[66,62,1147],'f884v T09','au nom de'),
        ('f972r L03',3,[877,443,1018,78,327,740,879,712,835,415],'f976 L07','Lord Wellington'),
        ('f972r L12',9,[735,509,84],'f976 L16',"j'ai pu en"),
        ('f971r L14',3,[775,509,1093],'f975v L04',"j'ai pu voir"),
        ('f971r L14',9,[751,140,621,200,1009],'f975v L05','journaux'),
        ('f884 L10',7,[1172,1123,777,606,116],'f884 T10','transformée'),
        ('f969r L04',1,[1172,1123,181],'f974 L04','transmettre'),
        ('f971r L02',4,[683,805,545],'f975 L11','des alliés')
    ]:frame(r,i,ns,t,s)
    # No target-based assignments in these tests. Include all non-empty
    # divisions into at most four letters per group, accents normalized.
    op=frame('f884v L04',8,[184,607,250,815],'f884v T04','opinion')
    cap=frame('f971r L06',8,[537,607,370,307],'f975 L15','Capitale')
    occ=frame('f971r L06',4,[945,496,670],'f975 L15','occupation')
    ind=frame('f884v L10',7,[829,649,953],'f884v T10','indices')
    sac=frame('f970r L09',14,[663,495,251,953],'f974v L12','sacrifices')
    exi=frame('f971v L07',10,[116,293,657],'f975v L13','exige')
    fai=frame('f884 L07',10,[667,409],'f884 T07','faisant')
    pi=solve([(op,'opinion'),(cap,'capitale')])
    ce=solve([(ind,'indices'),(sac,'sacrifices')])
    bridge=solve([(ind,'indices'),(sac,'sacrifices'),(f,'affirme')],{621:'r'})
    show('Cross-check 953 using 251 from affirme',bridge,[251,953,495])
    assert values(bridge,953)==['ces'] and 'a' not in values(bridge,495)
    # The following mixed A/B window is diagnostic only, never a solver input.
    frame('f972r L05',6,[188,607,250,815],'f976 L09','opinion')
    ge=solve([(exi,'exige')])
    pa=solve([(occ,'occupation')])
    fv=solve([(fai,'faisant')])
    options={"via251":values(bridge,953),607:values(pi,607),667:values(fv,667),953:values(ce,953),657:values(ge,657),496:values(pa,496)}
    # Sensitivity analysis. A full rebuild also searches long dictionary chunks.
    wide={"via251":values(solve([(ind,'indices'),(sac,'sacrifices'),(f,'affirme')],{621:'r'},8),953)}
    for n,eq in [(607,[(op,'opinion'),(cap,'capitale')]),(667,[(fai,'faisant')]),
                 (657,[(exi,'exige')]),(496,[(occ,'occupation')])]:
        wide[n]=values(solve(eq,limit=8),n)
    wide[953]=wide["via251"]
    disant=frame('f971v L09',1,[649,409],'f975v L15','disant')
    passage=frame('f884 L05',1,[1031,959,657],'f884 T05','passages')
    bassano=frame('f884 L01',6,[952,959,395],'f884 T01','Bassano')
    wide["via409"]=values(solve([(fai,'faisant'),(disant,'disant')],limit=8),667)
    # This extra assumption drops the plural S and treats g3 as part of the word,
    # despite two points in the interlinear gloss. It is not a hard constraint.
    wide["via959"]=values(solve([(exi,'exige'),(passage,'passage'),(bassano,'bassano')],limit=8),657)
    print('Extended sensitivity',wide)
    return options,wide

def candidates(vocab,opts,limit=4):
    # Independent word lists first. Only the shared group 935 must agree.
    left=[];right=[]
    for w in sorted(vocab):
        for m in re.finditer('qui',w):
            x=w[:m.start()]
            if not 1<=len(x)<=limit:continue
            for z in opts[657]:
                if w.endswith(z):
                    y=w[m.end():-len(z)]
                    if 1<=len(y)<=limit:left.append([w,x,y,z])
        for n in [607,667]:
            for p in opts[n]:
                if not w.startswith(p):continue
                for z in opts[953]:
                    x=w[len(p):-len(z)]
                    if w.endswith(z) and 1<=len(x)<=limit:right.append([w,x,n,p,z])
    return [left,right]

def joins(pool,opts):
    left,right=pool
    print('Marginal candidates',len(left),len(right))
    for mode in ('narrow','all cuts','all cuts + occupation','all cuts + occupation + e','all cuts + occupation + 251','all cuts + 251'):
        out=set()
        for w,x,y,z in left:
            if mode=='narrow' and z!='ge':continue
            if 'occupation' in mode and y not in opts[496]:continue
            if mode.endswith('+ e') and x!='e':continue
            for v,t,n,p,k in right:
                if x!=t:continue
                if mode.endswith("251") and k not in opts["via251"]:continue
                if mode=='narrow' and (p not in ['pi','fai','fais'] or k not in ['ces','es']):continue
                out.add((w,v,n,x,y,z,p,k))
        print(mode,len(out),Counter(row[2] for row in sorted(out)),sorted(out) if len(out)<10 else 'omitted')
        if mode in ('narrow','all cuts + occupation + 251'):assert out=={('equipage','pieces',607,'e','pa','ge','pi','ces')}

def target_checks():
    flat=[(r,k,c[0][0] if c[1] else 0) for r,row in target.items() for k,c in enumerate(row)]
    for p,n in [(55,588),(73,926),(310,607),(226,889),(434,267),(61,525)]:
        r,k,old=flat[p-1]
        av,bv=[sorted(x[r][k]) for x in ab]
        print('Variant',p,old,'A',av,'B',bv,'tested',n)
        assert (n in av or n in bv)==(p!=61)
    x=[c for r,k,c in flat]
    assert x[65:69]==[935,1094,496,657] and x[309:314]==[667,935,953,730,1067] and x[71]==1067
    assert x[300:306]==[66,835,140,621,366,552] and x[394:399]==[988,621,781,835,286]
    def windows(doc,n):
        return [set(doc[j:j+n])-{0} for j in range(len(doc)-n+1)]
    y=[v[0] if plain else 0 for row in parse('n170_consensus.txt').values() for v,plain in row]
    a,b=windows(x,7),windows(y,10)
    hist=Counter(len(s&t) for s in a for t in b)
    print('Exact 7 vs 10 overlap (non-numeric blocks excluded):',len(x),len(y),sum(hist.values()),sorted(hist.items()))
    best=[(i,j,sorted(s&t)) for i,s in enumerate(a,1) for j,t in enumerate(b,1) if len(s&t)==max(hist)]
    print('Maximal pairs, one-based',best)
    assert best==[(459,1275,[183,502,572,656,999,1040])]
    assert max(hist)==6 and hist[6]==1 and x[-7:]==[572,1040,656,999,582,183,502]
    assert y[1274:1284]==[572,656,1040,476,999,587,370,893,183,502]

if __name__=='__main__':
    target_checks()
    opts,wide=controls()
    print('Allowable splits',opts)
    path=ROOT/'pair_candidates.json'
    if len(sys.argv)>1:
        assert sys.argv[1]=='--full' and len(sys.argv)==4
        pools=[]
        for i,name in enumerate(sys.argv[2:]):
            vocab=words(name,i)
            pools.append([candidates(vocab,opts),candidates(vocab,wide,8)])
        if path.exists():assert pools==json.loads(read(path))
        else:path.write_text(json.dumps(pools,separators=(',',':'))+'\n')
    else:pools=json.loads(read(path))
    for name,pool in zip(['historical','Hunspell'],pools):
        print(name)
        small,(left,right)=pool
        joins(small,opts)
        answers={(w,v,n,x,y,z,p,k) for w,x,y,z in left if y in wide[496]
                 for v,t,n,p,k in right if x==t and k in wide["via251"]}
        print('Up to 8 letters + occupation + 251',sorted(answers))
        test409={v for v in answers if v[2]!=667 or v[6] in wide["via409"]}
        test959={v for v in test409 if v[5] in wide["via959"]}
        print('Plus disant', sorted(test409))
        print('Plus passage (singularized) and Bassano', sorted(test959))
        assert test959=={('equipage','pieces',607,'e','pa','ge','pi','ces')}
