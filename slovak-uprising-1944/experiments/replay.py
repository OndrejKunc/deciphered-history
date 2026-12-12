"""Replay the exploratory searches for the two long messages in a temporary directory."""
import argparse
import json
import os
from pathlib import Path
import re
import shutil
import subprocess
import sys
import tempfile

ROOT = Path(__file__).resolve().parent
EXPECTED = json.loads((ROOT.parent / "long/readings.json").read_text())


def best_result(work, executable, data, settings, name):
    lines = subprocess.check_output([str(work/executable), *settings.split()],
                                    cwd=work, input=data, text=True).splitlines()
    if not lines or len(lines)%4:
        raise ValueError("unexpected prototype output")
    row = max(range(0,len(lines),4),key=lambda j:int(lines[j].split()[2]))
    line, hint, cipher, text = lines[row:row+4]
    orders = [[int(v) for v in x.rstrip(",").split(",")] for x in re.findall(r":([0-9,]+)",line)]
    ranks = [[order.index(j)+1 for j in range(len(order))] for order in orders]
    if text!=EXPECTED[name]["literal"] or ranks!=EXPECTED[name]["ranks"]:
        raise ValueError("prototype returned different keys or text for "+name)
    hits = sum(a==b for a,b in zip(text,hint))
    print(name, "matches",hits,"of",len(hint)-hint.count("?"),"given letters",flush=True)
    return "\n".join(lines[row:row+4])+"\n",ranks


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--full",action="store_true",help="repeat all 180 selected July variants")
    args=parser.parse_args()
    with tempfile.TemporaryDirectory() as folder:
        work=Path(folder)/"experiment"
        shutil.copytree(ROOT/"original",work)
        for file in ("o289n","st414c","bernsol"):
            (work/file).unlink()
        for exe in ("ffvar","fast455"):
            subprocess.run([os.environ.get("CXX","g++"),"-std=c++17","-Ofast","-march=native",
                            "-fopenmp",exe+".cpp","-o",exe],cwd=work,check=True)
        subprocess.run([sys.executable,"-B","mk289m.py"],cwd=work,stdout=subprocess.DEVNULL,check=True)
        july=(work/"t289m").read_text().splitlines(keepends=True)
        selected = july[:180] if args.full else july[8:9]
        record,ranks=best_result(work,"ffvar","".join(selected),
                                "16 22 2 2 0 1 .001 .78 20 5 .6","75211")
        (work/"o289n").write_text(record)
        # Compare all 19 common rotations. The ending is a post-discovery check.
        sys.path.insert(0,str(ROOT.parent))
        from verify import decrypt
        groups=(work/"410").read_text().split()
        groups.pop(8)
        bern=[]
        for anchor in range(1,1+min(map(len,ranks))):
            trial=[k[k.index(anchor):]+k[:k.index(anchor)] for k in ranks]
            s=decrypt("".join(groups),trial)
            if s.endswith("pokracujem"):
                bern.append((anchor,s))
        if bern!=[(3,EXPECTED["80263"]["literal"])]:
            raise ValueError("Bern transfer failed")
        print("80263 one of 19 rotations ends POKRACUJEM, first rank 3",flush=True)
        (work/"bernsol").write_text(bern[0][1])
        # run455 uses a hand-edited Bern reading preserved in mk414 and mk414b.
        subprocess.run([sys.executable,"-B","run455.py"],cwd=work,stdout=subprocess.DEVNULL,check=True)
        inputs=(work/"last414").read_text()+(work/"shift414").read_text()
        best_result(work,"fast455",inputs,"16 22 4 4 0 1 .001 .77 23 4 .35","80267")


if __name__=="__main__":
    main()
