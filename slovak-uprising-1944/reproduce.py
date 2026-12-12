"""Check the evidence offline. Add --recover to search for the keys again."""
from pathlib import Path
import argparse
import csv
import os
import re
import subprocess
import unicodedata
import sys
import tempfile

ROOT = Path(__file__).resolve().parent


def check(ok, what):
    if not ok:
        raise ValueError(what)


def run(*args, full=False):
    p = subprocess.run([sys.executable, "-B", *args], cwd=ROOT, check=True,
                       stdout=subprocess.PIPE, text=True, encoding="utf-8")
    if full:
        print(p.stdout, end="")
    return p.stdout


def read_tables():
    # Build maps in source order using just the CSV data, with no cipher code.
    results = {}
    for where in ("positions.csv","long/positions.csv"):
        short = where == "positions.csv"
        with (ROOT / where).open(encoding="ascii") as f:
            for row in list(csv.reader(f))[1:]:
                number,i,c,e,j,g,x,flag = row
                i,j,g,x = map(int,(i,j,g,x))
                plain, pos, changes = results.setdefault(number,([],{},[]))
                check(len(plain)+1==i and j==5*(g-1)+x and 1<=x<=5, "invalid source index")
                check(j not in pos and len(c)==1 and (short or e), "invalid letter mapping")
                pos[j]=c
                plain.append(c)
                if e and c!=e:
                    changes.append((i,c,e))
    return results


def check_readings(results):
    """Compare the published Slovak paragraphs to the edited letters in the tables."""
    sections = (ROOT / "DISPATCHES.md").read_text(encoding="utf-8").split("\n## ")
    for number, (plain, _, edits) in results.items():
        matches = [s for s in sections if s.splitlines()[0].endswith(number)]
        check(len(matches) == 1, "missing or duplicate reading for " + number)
        block = matches[0].split("**English translation**")[0]
        words = "".join(line[1:] for line in block.splitlines() if line.startswith(">"))
        words = unicodedata.normalize("NFD", words.lower().replace("31", "trijedna"))
        letters = re.sub("[^a-z]", "", words)
        edited = plain.copy()
        for i, original, proposed in edits:
            check(edited[i-1] == original, "unexpected letter in " + number)
            edited[i-1] = proposed
        check(letters == "".join(edited).replace("x", ""), "Slovak reading differs for " + number)


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--recover", action="store_true", help="compile C++17 and redo key searches")
    parser.add_argument("--verbose",action="store_true",help="show all subprocess output")
    args = parser.parse_args()
    with tempfile.TemporaryDirectory() as tmp:
        tmp=Path(tmp)
        extra=[]
        if args.recover:
            binary=tmp/"recover"
            subprocess.run([os.environ.get("CXX","g++"), "-std=c++17","-O3","-march=native",
                            "-fopenmp", str(ROOT/"recover.cpp"), "-o", str(binary)], check=True)
            extra=["--solver",str(binary)]
        check(run("verify.py","--csv")== (ROOT/"positions.csv").read_text(), "short CSV changed")
        for script,opts in [("verify.py",extra),("long/verify_long.py",[*extra,"--csv",str(tmp/"long.csv")]),
                            ("long/analyze.py",[]),("bern-august/verify_august.py",[])]:
            out=run(script,*opts,full=args.verbose)
            if args.recover and not args.verbose:
                for line in out.splitlines():
                    if " jobs " in line:
                        print(line)
        check((tmp/"long.csv").read_bytes()==(ROOT/"long/positions.csv").read_bytes(),"long CSV changed")
    result=read_tables()
    check(set(result)=={"80263","80264","80267","80268"},"wrong message set")
    check_readings(result)
    total=changes=0
    for name,(plain,pos,edits) in sorted(result.items()):
        groupfile = ROOT/("long" if name in ("80263","80267") else "")/(name+".txt")
        cipher="".join(groupfile.read_text(encoding="ascii").split())
        check(set(range(1,len(cipher)+1))-pos.keys()==set(range(41,46)),"indicator position")
        check(len(pos)==len(cipher)-5,"length mismatch")
        restored="".join(pos[j] if j in pos else cipher[j-1] for j in range(1,len(cipher)+1))
        check(restored==cipher, "cipher mismatch")
        print(name, "body",len(plain),"indicator",cipher[40:45].upper(),"edits",len(edits),
              "ending","".join(plain[-10:]).upper())
        total+=len(plain)
        changes+=len(edits)
    check((total,changes)==(1435,42),"totals changed")
    print("PASS: 1435 permuted letters + 20 indicator letters = 1455 source letters.")
    print("PASS: both position tables, Slovak readings, 42 editorial substitutions, controls and 80226.")


if __name__=="__main__":
    main()
