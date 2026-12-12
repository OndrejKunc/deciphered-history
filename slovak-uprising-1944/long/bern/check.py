"""Cross-year control and a crib search for Bern. Run in Python 3.9+."""
from collections import Counter
from hashlib import sha256
from pathlib import Path
import sys

HERE = Path(__file__).resolve().parent
sys.path.insert(0,str(HERE.parent))
from analyze import KEYS, decrypt, permute, require
sys.path.insert(0,str(HERE.parent.parent / "bern-august"))
from verify_august import rotate

HASH = {"75211": "f2e98473d017ac35a4ec1fc5b1fab22cc83bbda4e246cdd824d110e9303e73a9",
        "75261": "490b6f3e2c71e0d163a9e22a80dfc62636836e0676c85cc8785f879c3d04bac8"}
EXPECTED = ("machposleautodoviednexkirschbaumdenestekurrerskoupostou"
            "bicyklovepneumatikypremachovhosynan")
STEM = ("polyakovixminnarobrmaponukyzberlinaxpoichpreskumaniasizadvatyzdne"
        "pojdedoberlinadelegaciaxprejednajvecsboerlomtakabyonnatel"
        "poziadaniesasisielsnasoudelegaciouvberline")


def message(number, group):
    data = (HERE / (number + ".txt")).read_bytes()
    require(sha256(data).hexdigest()==HASH[number], "transcription changed")
    words = data.decode("ascii").split()
    require(all(w.islower() and w.isalpha() and len(w)==5 for w in words), "bad group")
    require(words.pop(group-1)=="otgsb", "bad indicator")
    return "".join(words)


def clues():
    # Normalized typescript. Two readings of the period after "tel".
    prefix = STEM.replace("minnarobr", "minxnarxobrx").replace("delegaciax","delegacia")
    return [prefix,prefix.replace("telpoziadanie","telxpoziadanie")]


def control():
    s = message("75261",9)
    key = rotate(KEYS["80264"],2)
    plain = decrypt(s,key)
    require(plain==EXPECTED and "".join(permute(plain,key))==s, "75261 control")
    print("75261",plain)
    print("75261: exact replay of all 90 body letters")
    c = message("75211",7)
    require(len(c)==170, "75211 length")
    print("75211 lengths",len(c),len(STEM))
    for label, delta in [("cipher",Counter(c)-Counter(STEM)),("reference",Counter(STEM)-Counter(c))]:
        print("extra",label,"".join(sorted(delta.elements())))


if __name__=="__main__":
    control()
