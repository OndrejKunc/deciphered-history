"""Reproduce the two long messages. All coordinates in the CSV are one-based."""
import argparse
import csv
import json
from pathlib import Path
import subprocess

from analyze import body, raw, decrypt, permute, require, HERE, CASES
from bern.check import clues, control, message, rotate

READINGS = json.loads((HERE / "readings.json").read_text(encoding="ascii"))


def recover(solver, name, cipher, marker, hints):
    # The CLI consumes a ninth-group marker. 75211 had its marker at 7.
    # Place the same five letters at 9 for this call only, keeping every
    # body position unchanged. The archive replay below uses the real slot.
    feed = cipher[:40]+marker+cipher[40:]
    groups = " ".join(feed[i:i+5] for i in range(0,len(feed),5))
    result = subprocess.check_output([str(solver.resolve()),*hints],
                                     input=groups,text=True).splitlines()
    print(name, result[0],flush=True)
    orders = [[int(v) for v in s.split()[1:]] for s in result[1:4]]
    keys = [[order.index(j)+1 for j in range(1,len(order)+1)] for order in orders]
    require(decrypt(cipher,keys)==result[4],"solver and Python disagree")
    return keys


def test(name, keys, writer=None):
    info = READINGS[name]
    if name=="75211":
        c = message(name,7)
        source = "".join((HERE/"bern/75211.txt").read_text().split())
        start,marker = 30,"otgsb"
    else:
        c,source = body(name),raw(name)
        start,marker = 40,source[40:45]
    require(len(keys)==3 and all(sorted(k)==list(range(1,1+len(k))) for k in keys),"bad key")
    require(info["ranks"]==keys,"key mismatch")
    plain = decrypt(c,keys)
    require(plain==info["literal"],"literal mismatch")
    enc = "".join(permute(plain,keys))
    require(enc==c and enc[:start]+marker+enc[start:]==source,"replay mismatch")
    require([i for i in range(0,len(source),5) if source[:i]+source[i+5:]==enc]==[start],
            "ambiguous group")
    print(name,"ranks at left", [r[0] for r in keys],"body",len(c),"with marker",len(source))
    print(name,plain,flush=True)
    if name=="75211":
        return plain
    edits = {i+1:a+b for i,(a,b) in enumerate(zip(plain,info["edited"])) if a!=b}
    require(len(info["edited"])==len(plain) and len(edits)==16 and
            {int(i):pair for i,pair in info["edits"].items()}==edits,"edited version changed")
    source_pos = [None]*len(c)
    for j,i in enumerate(permute(range(len(c)),keys)):
        source_pos[i] = j+5*(j>=start)
    for i,j in enumerate(source_pos):
        require(source[j]==plain[i],"source coordinate mismatch")
        if writer:
            writer.writerow([name,i+1,plain[i],info["edited"][i],j+1,j//5+1,j%5+1,
                             int(name=="80267" and 266<=i<374)])
    require(plain.endswith("pokracujem") and "informuj" in plain and
            "zaskodnickehnutie" in plain,"unprovided passage changed")
    print(name,"editorial substitutions",len(edits))
    return plain


def run(solver,writer):
    control()
    if solver:
        first = recover(solver,"75211",message("75211",7),"otgsb",clues())
    else:
        first = READINGS["75211"]["ranks"]
    test("75211",first)
    # Try every common first rank, keeping the three cyclic orders intact.
    # POKRACUJEM is a retrospective check of the selected rotation.
    choices = [(r,decrypt(body("80263"),rotate(first,r))) for r in range(1,min(map(len,first))+1)]
    require([r for r,s in choices if s.endswith("pokracujem")]==[3],"rotation check failed")
    bern = test("80263",rotate(first,3),writer)
    # Only the unedited Bern passage after BENES. The search was originally
    # wider. Here we re-test two lengths at the discovered displacement.
    hints = ["?"*266+bern[249:end] for end in (357,364)]
    if solver:
        final = recover(solver,"80267",body("80267"),"qdbnz",hints)
    else:
        final = READINGS["80267"]["ranks"]
    stock = test("80267",final,writer)
    hits = sum(a==b for a,b in zip(bern[249:357],stock[266:374]))
    require(hits==100 and bern[244:249]=="benes" and stock[261:266]=="tenes","name or crib mismatch")
    print("80267 100/108 raw matches, 347 positions outside winning hint")
    require(READINGS["80263"]["edited"][244:357]==READINGS["80267"]["edited"][261:374],
            "parallel readings differ")
    for number in ("80264","80268"):
        require(decrypt(body(number),CASES[number]["ranks"])==CASES[number]["literal"],
                "short message changed")
    print("80263 + 80267: 890/890 body letters and 900/900 including indicators")


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--solver",type=Path,help="compiled ../recover.cpp")
    parser.add_argument("--csv",type=Path,help="output every plaintext-to-source mapping")
    args = parser.parse_args()
    if args.csv:
        with args.csv.open("w",encoding="ascii",newline="") as out:
            w = csv.writer(out,lineterminator="\n")
            w.writerow(["number","plain_pos","literal","edited","source_pos","group","letter","stockholm_crib"])
            run(args.solver,w)
    else:
        run(args.solver,None)


if __name__=="__main__":
    main()
