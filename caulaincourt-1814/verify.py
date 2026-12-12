"""Reproduce the offline transcript, check published output and all input checksums."""
import difflib, subprocess, sys
from pathlib import Path
ROOT=Path(__file__).resolve().parent
def run():
    if not __debug__: raise RuntimeError("Enable assertions (no -O)")
    generated=['lines.md','concordance.tsv','positions.tsv']
    before={n:(ROOT/n).read_text(encoding="utf-8") for n in generated}
    out=''
    for script in ('check','lexical','audit','parallels','witness'):
        step=subprocess.run([sys.executable,'-B','-X','utf8',script+'.py'],cwd=ROOT,
                            check=True,stdout=subprocess.PIPE,text=True,encoding='utf-8')
        out+=step.stdout
        print('PASS',script)
    for name,value in {**before,'verification.txt':out}.items():
        stored=(ROOT/name).read_text(encoding='utf-8')
        if value!=stored:
            print(''.join(difflib.unified_diff(stored.splitlines(True),value.splitlines(True)))[:1000])
            raise SystemExit('Mismatch: '+name)
    print("PASS 3 regenerated tables and verification.txt")
if __name__=='__main__': run()
