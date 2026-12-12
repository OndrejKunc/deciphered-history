"""Reproduce the Telegram 91 reading using Python 3.10+ and the standard library.
Optional --recover also needs g++ with C++17 and OpenMP. Do not run with -O.
"""

import argparse
import csv
import json
import subprocess
import tempfile
from io import StringIO
from pathlib import Path

if not __debug__:
    raise SystemExit("Please run without -O so validation is enabled.")

HERE = Path(__file__).resolve().parent
DOCS = {int(i): d for i, d in json.loads((HERE / "documents.json").read_text()).items()}
KEY = json.loads((HERE / "key.json").read_text())
assert [len(k) for k in KEY] == [20, 21, 20]
assert all(sorted(k) == list(range(1, 1 + len(k))) and k[0] == 4 for k in KEY)


def split(i, early=False):
    d = DOCS[i]
    groups = d["initial_groups" if early else "groups"].split()
    slot = int(d["date"][5:7])
    assert all(len(g) == 5 for g in groups)
    assert d["heading"] == "1" + str(len(groups) * 5)
    indicator = groups.pop(slot - 1)
    body = "".join(groups)
    assert body.isascii() and body.isalpha() and body.islower()
    return slot, indicator, body


def rotate(n, keys=KEY):
    return [k[k.index(n) :] + k[: k.index(n)] for k in keys]


def decrypt(text, keys):
    # Fill consecutive columns, in reading order. An incomplete last row
    # contributes one extra symbol to each of the leftmost columns.
    for k in reversed(keys):
        cells = [None] * len(text)
        it = iter(text)
        for rank in range(1, len(k) + 1):
            for j in range(k.index(rank), len(text), len(k)):
                cells[j] = next(it)
        text = "".join(cells)
    return text


def encrypt(values, keys):
    # Independent forward check. Sort by rank, then row, in each grid.
    for k in keys:
        w = len(k)
        values = [
            values[j]
            for j in sorted(range(len(values)), key=lambda j: (k[j % w], j // w))
        ]
    return values


def recover():
    # The solver receives the March sheet and its two short prefixes only.
    d = DOCS[353]
    groups = d["groups"].split()
    t = d["reference"]
    with tempfile.TemporaryDirectory() as work:
        exe = Path(work) / "recover"
        subprocess.run(
            [
                "g++",
                "-O3",
                "-march=native",
                "-std=c++17",
                "-fopenmp",
                str(HERE / "recover.cpp"),
                "-o",
                str(exe),
            ],
            check=True,
        )
        lines = subprocess.check_output(
            [str(exe), t[:167], t[:174]], input=" ".join(groups), text=True
        ).splitlines()
    print(lines[0])
    rows = []
    for line in lines[1:4]:
        order = list(map(int, line.split()[1:]))
        rows.append([order.index(i) + 1 for i in range(1, len(order) + 1)])
    assert rows == KEY
    assert lines[-1] == decrypt(split(353)[2], rows)


def tsv(rows):
    out = StringIO()
    csv.writer(out, delimiter="\t", lineterminator="\n").writerows(rows)
    return out.getvalue()


def outputs():
    assert (HERE / "91.txt").read_text().lower().split() == DOCS[471]["groups"].split()
    meta = json.loads((HERE / "catalogue.json").read_text())
    assert meta["id"] == 471 and meta["solution"]["name"] == DOCS[471]["status"]
    assert (
        meta["datagroups"][0]["data"][0]["image"]["original"]
        == DOCS[471]["sheet"]["url"]
    )
    records = {}
    mapped = [
        [
            "hcp",
            "plain_position",
            "sheet_position",
            "group",
            "offset",
            "cipher",
            "raw",
            "editorial",
            "changed",
        ]
    ]
    for i, n in [(353, 4), (458, 4), (471, 5)]:
        slot, marker, body = split(i)
        rows = rotate(n)
        plain = decrypt(body, rows)
        assert "".join(encrypt(plain, rows)) == body
        indices = encrypt(list(range(len(body))), rows)
        assert sorted(indices) == list(range(len(body)))
        cipher_at = [None] * len(body)
        for z, j in enumerate(indices):
            cipher_at[j] = z + 5 * (z >= (slot - 1) * 5)
        full = "".join(DOCS[i]["groups"].split())
        assert "".join(full[x] for x in cipher_at) == plain
        start = (slot - 1) * 5
        rebuilt = "".join(encrypt(plain, rows))
        assert rebuilt[:start] + marker + rebuilt[start:] == full
        records[i] = {"slot": slot, "indicator": marker, "origin": n, "literal": plain}
        if i == 353:
            assert marker == "xpzom"
            normal = DOCS[i]["reference"].replace("slovenskych", "slovx") + "xx"
            assert len(plain) == 270 and plain == normal
            records[i]["beyond_174"] = plain[174:]
        if i == 458:
            assert marker == "xpzom" and len(plain) == 210
            assert "poukazalocesnbtrijednaoktober" in plain and plain.endswith(
                "ovyplatepodajtesemzpravu"
            )
        editorial = ""
        if i == 471:
            before = decrypt(split(i, True)[2], rows)
            assert len(plain) == 220 and [
                j + 1 for j, (a, b) in enumerate(zip(before, plain)) if a != b
            ] == [180]
            records[i]["literal_initial"] = before
            editorial = "".join((HERE / "reading.txt").read_text().split())
            assert len(editorial) == len(plain)
            changed = [
                j + 1 for j, (a, b) in enumerate(zip(plain, editorial)) if a != b
            ]
            assert changed == [9, 31, 101, 150, 161, 173, 215, 220]
            records[i]["editorial_positions"] = changed
            assert plain[31:100] == before[31:100] == editorial[31:100]
            records[i]["unchanged_32_to_100"] = plain[31:100]
            assert plain[80:89] == "evakuacie"
            assert [x + 1 for x in cipher_at[80:89]] == [
                100,
                25,
                157,
                98,
                147,
                136,
                133,
                174,
                30,
            ]
            print(
                "EVAKUACIE, positions on the sheet including G12",
                [x + 1 for x in cipher_at[80:89]],
            )
        for j, x in enumerate(cipher_at):
            target = editorial[j] if editorial else ""
            mapped.append(
                [
                    i,
                    j + 1,
                    x + 1,
                    x // 5 + 1,
                    x % 5 + 1,
                    full[x],
                    plain[j],
                    target,
                    int(target != plain[j]) if target else "",
                ]
            )
        print(i, marker, n, len(plain), plain)
    return {
        "literal.json": json.dumps(records, indent=2) + "\n",
        "positions.tsv": tsv(mapped),
    }


if __name__ == "__main__":
    parser = argparse.ArgumentParser()
    parser.add_argument("--recover", action="store_true")
    parser.add_argument("--write", action="store_true")
    args = parser.parse_args()
    if args.recover:
        recover()
    for name, value in outputs().items():
        if args.write:
            (HERE / name).write_text(value)
        else:
            assert (HERE / name).read_text() == value, name
    print(
        "OK. Verified 700 body letters, three indicators and the eight editorial changes."
    )
