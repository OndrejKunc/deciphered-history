"""Crossword-style consistency checks, with explicit word boundaries and assumptions.
Use python lexical.py --full PATH_TO_fr.json[.gz] PATH_TO_index.dic to rebuild the
small candidate sets. No connection is needed when using the stored sets.
"""
import gzip, hashlib, json, re, sys, itertools
from pathlib import Path
from check import ROOT, IN, parse, norm, read

# start, number of groups. Unknowns share a spelling across every occurrence.
SPANS = [(132,5),(367,4),(35,4),(297,4),(301,4),(395,5)]
FIX = {1041:'s',1102:'ti',740:'l',483:'l',28:'u',759:'mo',
       781:'re',730:'d',774:'ou',66:'au',140:'ou'}
SELECT = {368:1102}
SHA = ['cdf81c863d244b828a8957741d8fedc1c5cf13bfdc51dc6a9e912a59981ce2ea',
       '984e933237bc1224a48f42828233be9b03228260ef67aa8e2bdddcd03a26230d']
data = [x for row in parse('n131_consensus.txt').values() for x,_ in row]
def span(i,k):
    ns=[]
    for p in range(i,i+k):
        vs=data[p-1]
        assert len(vs)==1 or SELECT.get(p) in vs
        ns.append(SELECT.get(p,vs[0]))
    return ns
def words(file,j):
    b=Path(file).read_bytes()
    if b.startswith(b'\x1f\x8b'): b=gzip.decompress(b)
    assert hashlib.sha256(b).hexdigest()==SHA[j]
    if j==0: base=set(json.loads(b))
    else:
        raw=[line.split('/')[0].strip() for line in b.decode().splitlines()]
        base={norm(w) for w in raw if w.isalpha()}
    return base|{s+'s' for s in base if not s.endswith('s')}

def scan(w):
    # Filter by known pieces only, before joining the six lists.
    sets={}
    for i,k in SPANS:
        pattern=''.join(FIX.get(n,'[a-z]{1,4}') for n in span(i,k))
        rx=re.compile(pattern)
        sets[str(i)]=sorted(s for s in w if rx.fullmatch(s))
    sets['251']=sorted(s for s in w if re.fullmatch('c.{1,3}i.{1,3}ssier',s))
    # The last window has no free groups after the first five are joined.
    sets['395']=sorted({row[-1] for row,d in solve(sets)})
    return sets

def split(s,ns,d,limit=4):
    if not ns:
        if not s: yield d
        return
    n=ns[0]
    if n in d:
        if s.startswith(d[n]):yield from split(s[len(d[n]):],ns[1:],d,limit)
    else:
        for i in range(1,min(limit,len(s))+1):
            yield from split(s[i:],ns[1:],{**d,n:s[:i]},limit)
def solve(sets):
    last=set(sets['395'])
    def extend(todo,d,ws):
        if not todo:
            yield tuple(ws),d
            return
        i,k=todo[0]
        if i==395:
            word=''.join(d[n] for n in span(i,k))
            if word in last: yield tuple(ws+[word]),d
            return
        for s in sets[str(i)]:
            for d2 in split(s,span(i,k),d):yield from extend(todo[1:],d2,ws+[s])
    return list(extend(SPANS,FIX,[]))

if __name__=='__main__':
    cache=ROOT/'candidates.json'
    if len(sys.argv)>1:
        assert sys.argv[1]=='--full' and len(sys.argv)==4
        sets=[scan(words(name,i)) for i,name in enumerate(sys.argv[2:])]
        if cache.exists(): assert sets==json.loads(read(cache))
        else: cache.write_text(json.dumps(sets,indent=1)+'\n',encoding='utf-8')
    else: sets=json.loads(read(cache))
    both=[]
    for name,pool in zip(['historical','Hunspell'],sets):
        answers=solve(pool)
        combos={t for t,d in answers}
        both.append(combos)
        print(name, len(combos), 'joint word tuples, independent 251 test:',pool['251'])
        for k,(i,_) in enumerate(SPANS):
            print(i, sorted({x[k] for x in combos}))
        print('shared stems', {n:sorted({d[n] for _,d in answers}) for n in (988,454,621,835,286)})
    print('intersection of joint tuples',len(both[0]&both[1]))
    for row in sorted(both[0]&both[1]): print(*row)
    # List the exact inputs of the six-word test and the additional cavalry pattern.
    # The dictionary test is conditional, not a significance test.
    for bounds in ((132,5),(367,4),(35,4),(297,4),(301,4),(395,5),(251,7)):
        print(bounds[0],span(*bounds))
