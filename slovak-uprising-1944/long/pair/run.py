"""Pairwise tests. Python 3.9+, no packages required."""
import argparse
from collections import Counter
from itertools import product
from pathlib import Path
from random import Random
import subprocess
import sys

HERE = Path(__file__).resolve().parent
sys.path.insert(0, str(HERE.parent))
from analyze import body, KEYS, permute, decrypt, require, language_sample, CASES

SHORT = ("80264", "80268")
LONG = ("80263", "80267")
W = [(17,19,20), (18,19,20), (20,19,18)]
MADRID = ("naslovenskunietvobeccslaleboceskychvojsk"
          "sulentlupyzaskodnikovazavedenislovaciktorymceskiagentinahovorilizeideopovstanie")
BERN, STOCK = [CASES[n]["literal"] for n in SHORT]


def check(cipher, text, orders):
    keys = []
    for order in orders:
        require(sorted(order) == list(range(len(order))), "not a permutation")
        keys.append([order.index(j)+1 for j in range(len(order))])
    require(len(keys) == 3 and decrypt(cipher, keys) == text, "decryption failed")
    require("".join(permute(text, keys)) == cipher, "encryption failed")
    return keys


def bank(numbers):
    rows = []
    for n in numbers:
        for k in KEYS[n]:
            rows.append(" ".join(map(str, [len(k)]+[k.index(i+1) for i in range(len(k))])))
    return "\n".join(rows)


def jobs(exe, trials):
    lines = []
    for x, y, a, b, wa, wb, offset, stop, weight in trials:
        lines.append(" ".join(map(str,(offset, stop, weight, x, a or "-", *wa, y, b or "-", *wb))))
    output = subprocess.check_output([exe, "35"], input="\n".join(lines)+"\n", text=True).splitlines()
    require(len(output)==len(lines), "incomplete output")
    for idx, (trial, line) in enumerate(zip(trials, output)):
        x, y, a, b, wa, wb, offset, stop, weight = trial
        f = line.split()
        require(len(f) == 13 and int(f[0]) == idx, "bad output")
        for cipher, w, i in ((x, wa, 5), (y, wb, 9)):
            keys = check(cipher, f[i], [[ord(c)-97 for c in s] for s in f[i+1:i+4]])
            require(tuple(map(len, keys)) == w[:3] and all(k[0]==w[3] for k in keys), "bad geometry")
        u, v = f[5], f[9]
        hits = [sum(i==j for i,j in zip(s,t)) for s,t in ((a,u), (b,v))]
        shared = sum(u[k]==v[k+offset] for k in range(max(len(a),len(b)-offset,0),
                     min(stop,len(u),len(v)-offset)))
        require(list(map(int,f[1:5])) == hits+[shared,2*sum(hits)+shared], "incorrect score")
        yield (int(f[4]), *hits, shared), (u, v)


def small(exe):
    x, y = map(body, SHORT)
    a, b = MADRID[:100], MADRID[:40]+"x"+MADRID[40:100]
    trials = [(x,y,p,q,W[0]+(4,),W[1]+(5,),1,165,weight)
              for p,q in (("", ""), (a, b), (a, ""), ("", b)) for weight in (0, .75)]
    for trial, (stats, texts) in zip(trials, jobs(exe, trials)):
        print("control", len(trial[2]), len(trial[3]), trial[-1], stats,
              [sum(i==j for i,j in zip(s,t)) for s,t in zip(texts,(BERN,STOCK))])
        if trial[2] and trial[3] and trial[-1]:
            require(texts == (BERN,STOCK), "failed to recover both short controls")


def benchmark(exe, corpus):
    rng = Random(20261212)
    trials, truth, conditions = [], [], []
    def encrypt(text, widths):
        a = rng.randint(1,min(widths))
        keys = []
        for n in widths:
            k = [j for j in range(1,n+1) if j!=a]
            rng.shuffle(k)
            keys.append([a]+k)
        return "".join(permute(text,keys)), widths+(a,)
    def damage(s):
        letters = list(s)
        for i in rng.sample(range(len(s)), 9):
            c = s[i]
            while c == s[i]:
                c = rng.choice(corpus)
            letters[i] = c
        return "".join(letters)
    for i in range(25):
        a = corpus[i*1717:i*1717+435]
        b = a[:300]+corpus[i*1717+435:i*1717+455]+a[300:]
        u,v = damage(a),damage(b)
        x,wa = encrypt(u,W[0])
        y,wb = encrypt(v,W[1])
        for length in (0,80,100,120,140,160,185,210):
            for weight in (0,.75):
                trials.append((x,y,a[:length],b[:length],wa,wb,0,300,weight))
                truth.append((u,v))
                conditions.append((length,weight))
    counts = Counter()
    for c, t, (_, output) in zip(conditions,truth,jobs(exe,trials)):
        counts[c] += t == output
    for length in sorted(set(c[0] for c in conditions)):
        print("benchmark", length, "exact pairs out of 25", counts[length,0],counts[length,.75])


def hypotheses(exe, verbose):
    x, y = map(body, LONG)
    lines = (HERE.parent / "80279-reference.txt").read_text().split()
    hints = [("none", "", "", 0),
             ("80262", MADRID, MADRID[:40]+"x"+MADRID[40:], 1),
             ("80279-start", "".join(lines[:2]), "".join(lines[:2]), 0),
             ("80279-part", "".join(lines[2:4]), "".join(lines[2:4]), 0)]
    for name, a, b, shift in hints:
        trials = [(x,y,a,b,W[i]+(r,),W[j]+(s,),shift,300,.75)
                  for i,j in [(0,1),(0,2),(2,1),(2,2)]
                  for r,s in product(range(1,min(W[i])+1),range(1,min(W[j])+1))]
        result = list(jobs(exe,trials))
        best = max(range(len(result)),key=lambda i:result[i][0])
        print(name,len(trials), len(a),len(b), "best",result[best][0],trials[best][4:6],
              "maxima", [max(k[0][j] for k in result) for j in (1,2,3)],flush=True)
        if verbose:
            print(*result[best][1],sep="\n")


def matching(exe, verbose):
    numbers = ("80268", "80264", "80279")
    rows = [k for n in numbers for k in KEYS[n]]
    for pair in (SHORT,LONG):
        x,y = map(body,pair)
        data = f"9\n{bank(numbers)}\n{x} {y}\n"
        output = subprocess.check_output([exe],input=data,text=True).splitlines()
        print(pair,output[0])
        if len(output) == 1:
            require(pair == LONG and output[0].endswith("longest 0"), "missing match")
            continue
        _,positions,shared,p,q = output
        for cipher, text, label in zip((x,y),(p,q),positions.split("|")):
            *layers, start = label.split()
            start = int(start)-1
            require(text[start:start+len(shared)] == shared, "substring mismatch")
            orders = []
            for part in layers:
                h,r = map(int,part.split("@"))
                k = rows[h-1]
                orders.append([(k.index(i+1)-k.index(r))%len(k) for i in range(len(k))])
            check(cipher,text,orders)
        if pair == SHORT:
            require((p,q) == (BERN,STOCK) and len(shared)==107, "bad match control")
        if verbose:
            print(*output[1:],sep="\n")


def anneal(exe, corpus, verbose, full):
    numbers = ("80264", "80268", "80279")
    tests = [(SHORT,128,12000,4,0),(SHORT,128,12000,3,0)]
    if full:
        tests += [(LONG,1536,28000,m,0) for m in range(1,6)]
    for pair,starts,steps,mode,perturb in tests:
        x,y = map(body,pair)
        data = f"{corpus} 3\n{bank(numbers)}\n{x} {y}\n"
        output = subprocess.check_output(
            [exe,str(starts),str(steps),str(mode),str(perturb),"20261212"],
            input=data,text=True).splitlines()
        for cipher, start in ((x,1),(y,5)):
            orders = [[int(v)-1 for v in row.split()[1:]] for row in output[start:start+3]]
            check(cipher,output[start+3],orders)
        if pair == SHORT and mode == 4:
            require((output[4],output[8]) == (BERN,STOCK), "annealing control failed")
        print(pair,mode,output[0],flush=True)
        if verbose:
            print(*output[1:],sep="\n")


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--bin-dir",type=Path,required=True)
    parser.add_argument("--corpus",type=Path,required=True)
    parser.add_argument("--text",action="store_true",help="show candidates including failures")
    parser.add_argument("--full",action="store_true",help="also run target BP and annealing")
    parser.add_argument("--only",choices=("match","bridge","joint"))
    args = parser.parse_args()
    corpus = language_sample(args.corpus)
    directory = args.bin_dir.resolve()
    if args.only in (None,"match"):
        matching(directory/"match",args.text)
    if args.only in (None,"joint"):
        anneal(directory/"joint",corpus,args.text,args.full)
    if args.only in (None,"bridge"):
        small(directory/"bridge")
        benchmark(directory/"bridge",corpus)
        if args.full:
            hypotheses(directory/"bridge",args.text)


if __name__ == "__main__":
    main()
