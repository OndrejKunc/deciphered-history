"""Reproduce the cross-month transfer without a plaintext crib."""
from hashlib import sha256
from pathlib import Path
import sys
HERE = Path(__file__).resolve().parent
sys.path.insert(0, str(HERE.parent))
from verify import CASES, decrypt, permute, require

EXPECTED = ("nojuupravucisloosendesiattisicdvcstosostnastoznama"
            "diplomatickypasodoberxtyjevybaveneivasedvadva")
# Seven competing groups in the earlier publicly available transcription,
# numbered from one, INCLUDING the indicator but not the numeric header.
EARLIER = {9:"olkdo", 10:"onula", 16:"teooo", 17:"cbpwy", 18:"aitte", 19:"yvxao", 20:"imsii"}


def rotate(keys, n):
    return [k[k.index(n):]+k[:k.index(n)] for k in keys]


def main():
    data = (HERE / "80226.txt").read_bytes()
    require(sha256(data).hexdigest()=="aaa63209e49c3df5ac2a0acdf6b8ab3bfa8ef0f921546632b26b8ee07870b802", "transcript changed")
    groups = data.decode("ascii").split()
    require(len(groups)==20 and groups[7]=="otgsb", "check framing")
    original = [EARLIER.get(i,g) for i,g in enumerate(groups,1)]
    keys = CASES["80264"]["ranks"]
    rotated = rotate(keys,2)
    for k in rotated:
        print("ranks",*k)
    for label, source in [("prior", original), ("scan", groups)]:
        raw = "".join(source)
        cipher = raw[:35] + raw[40:]
        text = decrypt(cipher,rotated)
        print(label,text)
        enc = "".join(permute(text,rotated))
        require(enc[:35]+"otgsb"+enc[35:]==raw and len(text)==95, "incomplete replay")
        require("kypasodoberxtyjevyba" in text, "missing common evidence")
        # A specificity check after discovery, not the selection algorithm.
        hits = []
        for g in range(20):
            for anchor in range(1,18):
                test = decrypt(raw[:5*g]+raw[5*g+5:],rotate(keys,anchor))
                if "pasodober" in test:
                    hits.append((g+1,anchor))
        require(hits==[(g,2) for g in range(5,11)], "specificity check changed")
    require(text == EXPECTED, "literal changed")
    positions = permute(range(95),rotated)
    for idx, replacement in [(1,"m"),(19,"m"),(33,"e"),(38,"e")]:
        pos = positions.index(idx-1)
        pos += 5*(pos>=35)
        require(raw[pos]==text[idx-1], "bad source mapping")
        print(f"P{idx} G{pos//5+1}.{pos%5+1} {raw[pos]} -> {replacement}")
    print("95/95, 100/100 with marker, PASODOBER for anchor 2 and omissions 5-10 only")


if __name__=="__main__":
    main()
