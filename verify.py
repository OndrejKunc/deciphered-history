"""Verify both September 1944 telegrams with Python 3.9+ (standard library).

The decryptor places whole columns in rows. The independent encryption
check orders indices by (rank, row). All public coordinates start at 1.
"""
import argparse
import csv
import hashlib
from pathlib import Path
import subprocess
import sys

HERE = Path(__file__).resolve().parent
CASES = {
    "80268": {
        "sha256": "f53e1343f5b84b04f545493a5687f53b5f34406e324224884ebac71a7d5da0d3",
        "marker": "kcrjt",
        "size": 280,
        "ranks": [
            [5,8,11,18,16,14,2,1,9,6,13,17,12,4,10,3,15,7],
            [5,2,16,15,12,19,18,14,13,7,4,17,11,9,1,6,3,10,8],
            [5,2,13,18,15,1,9,7,17,12,19,6,20,10,4,3,11,8,16,14],
        ],
        "literal": (
            "naslovenskunietvobeccslalaboceskychvcjskx"
            "sulentlupyzaskodnikovazavedenislovaciktorymceskiagentinahovorilizeideopovstanie"
            "akopomstuzazavrazdenieprezidentatisuazatknutieslovvladyx"
            "vsetkoobyvatelstvoslovenskaokremuvedenychceskyohagentovjezasamostatnostx"
            "ocistenieslovenskasadokonyujexxx"
        ),
        "edits": {26: "e", 37: "o", 223: "c", 274: "c"},
        "tisu": [4, 92, 47, 148],
    },
    "80264": {
        "sha256": "c1b2114393de4aff0cc34cf195dfc883b0c3b5fe1a880085595ef56f501df075",
        "marker": "gsbrk",
        "size": 265,
        "ranks": [
            [4,8,16,13,5,1,9,3,10,17,12,6,15,11,14,2,7],
            [4,18,14,11,9,3,2,12,15,8,1,19,13,16,5,7,10,6,17],
            [4,14,9,2,7,16,13,15,3,10,6,17,20,11,8,19,5,12,18,1],
        ],
        "literal": (
            "naslovenskunietvobeecslalebaceskyehvojsk"
            "sulemtlupyzaskodnlkovazavedenislovaciktorymceskiagentinahovorilizeideopovstanie"
            "akopomstuzazavrazdenieprezidentatisuazatknutievlady"
            "vsetkoobyvatelstvoslovenskaokremspomenutychagentovjezasamostatnost"
            "ocistenieslovenskasadokonuuje"
        ),
        "edits": {20: "c", 28: "o", 34: "c", 45: "n", 58: "i", 262: "c"},
        "tisu": [128, 8, 177, 237],
    },
}


def require(condition, message):
    if not condition:
        raise ValueError(message)


def decrypt(text, ranks):
    for key in reversed(ranks):
        h, extra = divmod(len(text), len(key))
        columns, cursor = [None] * len(key), 0
        for rank in range(1, len(key) + 1):
            col = key.index(rank)
            length = h + (col < extra)
            columns[col] = text[cursor:cursor + length]
            cursor += length
        text = "".join(col[row] for row in range(h + 1) for col in columns if row < len(col))
    return text


def permute(sequence, ranks):
    for key in ranks:
        w = len(key)
        order = sorted(range(len(sequence)), key=lambda i: (key[i % w], i // w))
        sequence = [sequence[i] for i in order]
    return sequence


def verify(number, data, solver=None, csv_writer=None):
    raw = (HERE / (number + ".txt")).read_text(encoding="ascii")
    require(hashlib.sha256(raw.encode()).hexdigest() == data["sha256"], "transcript changed")
    groups = raw.split()
    require(all(g.isalpha() and g.islower() and len(g) == 5 for g in groups), "bad groups")
    full = "".join(groups)
    marker = groups.pop(8)
    body = "".join(groups)
    require(marker == data["marker"] and len(body) == data["size"], "framing error")
    keys = data["ranks"]
    for k in keys:
        require(sorted(k) == list(range(1, len(k) + 1)), "invalid permutation")
    literal = decrypt(body, keys)
    require(literal == data["literal"], "literal reading changed")
    enc = "".join(permute(data["literal"], keys))
    require(enc == body and enc[:40] + marker + enc[40:] == full, "encryption mismatch")
    # Trace the original printed position for every letter, including the jump at 41.
    positions = [0] * len(body)
    for i, plain_index in enumerate(permute(range(len(body)), keys)):
        positions[plain_index] = i + 1 + (5 if i >= 40 else 0)
    require("".join(full[i-1] for i in positions) == literal, "position mismatch")
    t = literal.index("tisu")
    require(positions[t:t+4] == data["tisu"], "name trace changed")
    start = literal.index("akopomstu")
    # Independent comparison of the parts NOT supplied to recover.cpp.
    withheld = literal[start:]
    variants = []
    for i in range(len(groups)+1):
        variant = full[:5*i] + full[5*i+5:]
        result = decrypt(variant, keys)
        variants.append((sum(x != y for x, y in zip(literal, result)), i+1))
    require([g for d, g in variants if d == 0] == [9], "ambiguous group placement")
    if csv_writer:
        for i, (letter, original) in enumerate(zip(literal, positions), 1):
            csv_writer.writerow([number, i, letter, data["edits"].get(i, ""), original,
                                 (original-1)//5+1, (original-1)%5+1, int(i > start)])
    if solver:
        # Only the raw group file goes to the recovery process.
        lines = subprocess.check_output([str(solver)], input=raw, text=True).splitlines()
        expected = [[k.index(i)+1 for i in range(1, len(k)+1)] for k in keys]
        orders = [list(map(int, line.split()[1:])) for line in lines[1:4]]
        require(orders == expected and lines[-1] == literal, "key recovery failed")
        print(number, lines[0])
    if not csv_writer:
        print(f"{number} verified {len(body)} transposed letters + {marker} in group 9")
        print(f"TISU at source positions {positions[t:t+4]}")
        print(f"Suffix outside the crib ({len(withheld)} letters): {withheld}")
        print(f"Literal: {literal}\n")
    return withheld


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--solver", type=Path, help="also repeat prefix-only search")
    parser.add_argument("--csv", action="store_true", help="print the complete letter map")
    args = parser.parse_args()
    if args.csv and args.solver:
        parser.error("use --csv or --solver separately")
    writer = csv.writer(sys.stdout, lineterminator="\n") if args.csv else None
    if writer:
        writer.writerow(["message", "plain_index", "literal", "editorial_if_changed",
                         "cipher_index", "group", "within_group", "outside_crib"])
    solver = args.solver.resolve() if args.solver else None
    a, b = [verify(n, data, solver, writer) for n, data in CASES.items()]
    common = 0
    for x, y in zip(a, b):
        if x != y:
            break
        common += 1
    require(common == 46, "different shared continuation")
    if not writer:
        print(f"Shared continuation ({common} letters): {a[:common].upper()}")


if __name__ == "__main__":
    main()
