"""Reproduce the evidence audit with Python 3.10+ and no dependencies."""
import csv, hashlib, random, re, unicodedata
from collections import Counter, defaultdict
from pathlib import Path

ROOT = Path(__file__).resolve().parent
IN = ROOT / 'inputs'
def read(p):
    return p.read_text(encoding="utf-8")

def parse(name):
    """Keep ambiguous readings together. Block out alignment disputes in controls."""
    data = read(IN/name).split('\nDESACCORDS')[0]
    lines = {}
    for ref, row in re.findall(r'^(f\d+[rv]? L\d+): (.*)$', data, re.M):
        if name.startswith('n131'):
            row = re.sub(r'\{A:36 .*?\}', '?[36|16]', row)
            row = re.sub(r'\{A:_242 .*?\}', '?[242]', row)
        row = re.sub(r'\{[^}]*\}', '?', row)
        def tok(s):
            if s.isdigit():
                return (int(s),)
            # Even a single candidate in brackets is excluded from exact controls.
            return tuple(map(int,re.findall(r'\b\d+\b',s))) if name.startswith('n131') else ()
        lines[ref] = [(tok(s),s.isdigit()) for s in row.split()]
    return lines

def check_ab():
    out = []
    for version in 'AB':
        data = read(IN/f'n131_reading_{version}.txt').split('\nCHIFFRE\n')[1].split('\nDOUTES')[0]
        rows = []
        for f, l, row in re.findall(r'^(f\d+[rv]?) L(\d+): (.*)$', data, re.M):
            row = re.sub(r'"[^"]*"','',row).strip()
            if row.startswith('('): continue
            num = int(l) - int(version=='A' and f=='f890v')
            groups = []
            for t in re.findall(r'\S*?\[[^]]+\]|\S+',row):
                values = t.split('[')[-1]
                groups.append(set(map(int,re.findall(r'\d+',values))))
            rows.append((f'{f} L{num:02}',groups))
        out.append(dict(rows))
    return out

def norm(s):
    return re.sub('[^a-z]','',unicodedata.normalize('NFD',s.lower()))

def windows(seq, width):
    return Counter(t for t in zip(*(seq[i:] for i in range(width))) if 0 not in t)

def main():
    for line in read(ROOT/'SHA256SUMS').splitlines():
        sha,name=line.split()
        assert hashlib.sha256((ROOT/name).read_bytes()).hexdigest()==sha,name
    target = parse('n131_consensus.txt')
    a,b = check_ab()
    assert list(a)==list(b)==list(target) and len(target)==49
    tokens=[]
    for ref, row in target.items():
        assert len(row)==len(a[ref])==len(b[ref]),ref
        for j,((values,plain),va,vb) in enumerate(zip(row,a[ref],b[ref]),1):
            combined=va & vb or va | vb
            if plain:
                assert combined==set(values),(ref,j,combined,values)
            elif ref=='f890v L01':
                assert combined=={36} and set(values)=={16,36}
            else:
                assert combined==set(values),(ref,j,combined,values)
            tokens.append((ref,j,values,plain))
    assert len(tokens)==465
    exact=[v[0] if firm else 0 for _,_,v,firm in tokens]
    assert exact.count(0)==25
    priors={}
    with (IN/'key_partial.tsv').open(encoding='utf-8') as f:
        for code,word,count,others,post in list(csv.reader(f,delimiter='\t'))[1:]:
            priors[int(code)]=(word,int(count)>=2 and float(post)>=.6)
    fixed={k for k,(_,firm) in priors.items() if firm}
    original=(len(priors),len(fixed),sum(n in fixed for n in exact),
              sum(bool(fixed.intersection(v)) for _,_,v,_ in tokens))
    assert original==(581,108,132,140),original
    units=[]
    for line in read(ROOT/'units.txt').splitlines():
        if line.startswith('#') or not line: continue
        i,*more=line.split()
        assert int(i)==len(units)+1
        units+=more
    assert len(units)==465
    tags=Counter()
    def grade(t):
        if t in ('<x>','_'):return 'gap'
        if t=='<p>':return 'sep'
        return {'~':'B','?':'C'}.get(t[-1],'A')
    # Never choose between readings silently.
    choose={1:36,34:868,47:838,75:1089,77:868,161:89,166:242,179:512,
            205:264,207:275,226:889,229:657,248:977,250:765,294:844,355:307,363:233,
            368:1102,378:252,387:706,418:371,450:104}
    # Use a reading mentioned in A but excluded from the A/B intersection
    # only in the explicitly flagged scenarios. The consensus stays untouched.
    minority={4:264,55:588,73:926,310:607}
    table=defaultdict(list)
    rows=['position\tfolio_line\tslot\tcandidates\tselected\tunit\tgrade\told_EM_best\told_EM_flag\treading_A\treading_B\toutside_consensus']
    md=['# No. 131 · všech 49 řádků','',
        'Čísla jsou pořadí skupin v šifře. Podrobnosti v [tabulce](positions.tsv). '
        'A je preferované čtení, B pravděpodobný návrh (~), C slabá domněnka (?). '
        'Jde o úsudek při rekonstrukci, ne měřenou přesnost. '
        'Značka ◇ označuje možný předěl, □ neznámou skupinu a × nevyložený závěr. '
        'Hvězdička označuje varianty v konsenzu. Značka † označuje volbu z přepisu A '
        'mimo konsenzus. Oba přepisy vycházejí ze stejných fotografií. '
        'Skupiny de_la a de_l’ obsahují více slov.','',
        '| Folio | Rozsah | Pracovní čtení po skupinách |','|---|---|---|']
    p=0
    for ref, line in target.items():
        row=[]; start=p+1
        for vs,plain in line:
            p+=1
            u=units[p-1]; tag=grade(u); tags[tag]+=1
            slot=tokens[p-1][1]
            va,vb=a[ref][slot-1],b[ref][slot-1]
            n=minority.get(p,vs[0] if plain else choose.get(p))
            if p in minority:
                assert n in va-vb and n not in vs and tag in ('B','C')
            else:assert n in vs or n is None
            pretty={'<p>':'◇','<x>':'×','_':'□'}.get(u,u)
            row.append(pretty+('†' if p in minority else '＊' if not plain else ''))
            if n is not None: table[n].append((p,u,tag))
            prior,firm=priors.get(n,('',False))
            rows.append('\t'.join(map(str,(p,ref,tokens[p-1][1],'|'.join(map(str,vs)),n or '',u,tag,prior,int(firm),
                         '|'.join(map(str,sorted(va))),'|'.join(map(str,sorted(vb))),int(p in minority)))))
        md.append(f'| {ref} | {start}–{p} | {" · ".join(row)} |')
    (ROOT/'positions.tsv').write_text('\n'.join(rows)+'\n',encoding='utf-8')
    (ROOT/'lines.md').write_text('\n'.join(md)+'\n',encoding='utf-8')
    key=['code\tproposals_by_position\tdistinct_normalized_forms\tprior']
    for n,items in sorted(table.items()):
        forms={norm(u) for p,u,g in items if g in 'ABC'}
        key.append(f'{n}\t'+ ' '.join(f'{p}={u}' for p,u,g in items)+f'\t{len(forms)}\t'+priors.get(n,('',False))[0])
    (ROOT/'concordance.tsv').write_text('\n'.join(key)+'\n',encoding='utf-8')
    print('Baseline (entries, flagged, direct, incl. alternatives):',original)
    print('Editorial grades:',dict(tags))
    print('A or B with ordinary source token:',sum(grade(u) in ('A','B') and bool(n) and p not in minority for p,(u,n) in enumerate(zip(units,exact),1)))
    print('Choices outside consensus:',minority)
    print('Unique forms with multiple A readings:',[(n,sorted(s)) for n,seq in sorted(table.items())
          if len(s:={norm(u) for _,u,g in seq if g=='A'})>1])
    controls=[]
    for doc in ['n130_merged.txt','n170_consensus.txt']:
        controls+=[v[0] if firm else 0 for r in parse(doc).values() for v,firm in r]+[0]
    # Compare all exact text windows, including cross-line windows. Keep uncertainty
    # positions and marginal symbol frequencies fixed under the shuffle.
    rr=random.Random(18140225)
    ref3,ref4=windows(controls,3),windows(controls,4)
    def score(y):
        return (sum(ref3[t] for t in zip(y,y[1:],y[2:]) if t in ref3),
                sum(ref4[t] for t in zip(y,y[1:],y[2:],y[3:]) if t in ref4))
    obs=score(exact)
    print('Shared exact trigrams and tetragrams:',obs)
    for k,ref in [(3,ref3),(4,ref4)]:
        print(k,dict(windows(exact,k)&ref))
    shuffles=10000
    pool=[x for x in exact if x]
    above=[0,0]
    for _ in range(shuffles):
        rr.shuffle(pool); it=iter(pool)
        z=score([next(it) if x else 0 for x in exact])
        for j in (0,1): above[j]+=int(z[j]>=obs[j])
    print('Shuffles meeting or exceeding the observed count:',above,'of',shuffles)
    # Independent of the prose. All occurrences must be recovered, including variants.
    for pattern in [(16,200,775),(89,943,775),(160,943,775),(1161,943,775),
                    (988,28,759,555),(988,28,759,1123),(419,758,800),(641,476),
                    (245,881,150,829),(454,),(775,),(494,),(621,930)]:
        print(pattern, [i+1 for i in range(len(tokens)-len(pattern)+1)
                       if all(n in tokens[i+j][2] for j,n in enumerate(pattern))])
    # Informational only: degree of terminal overlap, not an instruction to delete.
    end=[x[0] for x,_ in parse('n170_consensus.txt')['f972v L08']]
    print('Common tail codes:',sorted(set(end)&set(exact[-6:])))
if __name__=='__main__': main()
