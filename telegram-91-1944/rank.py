"""Score candidate readings without using a single word of the December text."""

import argparse
import hashlib
import json
import unicodedata
from collections import Counter
from functools import lru_cache
from itertools import permutations
from math import log
from pathlib import Path

from reproduce import DOCS, HERE, KEY, decrypt, rotate, tsv

TRAIN = "886953abbb9eab9d807af619a6a138903bac6a2892c92e611ed33289e6e7c91f"


def train(path):
    data = path.read_bytes()
    if hashlib.sha256(data).hexdigest() != TRAIN:
        raise ValueError("Expected UD Slovak-SNK r2.15 sk_snk-ud-train.conllu")
    lines = data.decode().splitlines()
    raw = "x".join(r[9:] for r in lines if r.startswith("# text = "))
    s = "".join(c for c in unicodedata.normalize("NFD", raw.lower()) if "a" <= c <= "z")
    counts = [Counter(s[i : i + k] for i in range(len(s) - k + 1)) for k in range(6)]

    @lru_cache(maxsize=180000)
    def weight(gram):
        p = 1 / 26
        for k, alpha in enumerate((6, 40, 15, 6, 6), 1):
            suffix = gram[-k:]
            p = (counts[k][suffix] + alpha * p) / (counts[k - 1][suffix[:-1]] + alpha)
        return log(p)

    return weight


def search(rows, weight, orders):
    groups = DOCS[471]["initial_groups"].split()
    bodies = ["".join(groups[:j] + groups[j + 1 :]) for j in range(len(groups))]
    for order in orders:
        for n in range(1, 1 + min(map(len, rows))):
            keys = rotate(n, [rows[j] for j in order])
            for slot, body in enumerate(bodies, 1):
                plain = decrypt(body, keys)
                score = 0.0
                for j in range(len(plain) - 4):
                    score += weight(plain[j : j + 5])
                yield score, n, slot, "".join(str(j + 1) for j in order)


def run(weight, extended):
    results = sorted(search(KEY, weight, [(0, 1, 2)]), reverse=True)
    assert len(results) == 900 and results[0][1:3] == (5, 12)
    print("Best settings", results[:3])
    print("Best different origin", next(r for r in results if r[1] != 5))
    yield (
        "ranking.tsv",
        tsv(
            [["rank", "log_score", "origin", "omitted_group"]]
            + [
                [i, f"{score:.4f}", n, slot]
                for i, (score, n, slot, _) in enumerate(results, 1)
            ]
        ),
    )
    if not extended:
        return
    controls = json.loads((HERE / "controls.json").read_text())
    assert len(controls) == 9 and "353" not in controls
    summary = [["key_hcp", "settings", "best_score", "origin", "slot", "order"]]
    for name, rows in {**controls, "353": KEY}.items():
        assert all(sorted(k) == list(range(1, 1 + len(k))) for k in rows)
        candidates = list(search(rows, weight, permutations(range(3))))
        best, n, slot, order = max(candidates)
        summary.append([name, len(candidates), f"{best:.4f}", n, slot, order])
        print(*summary[-1], flush=True)
    yield "comparison.tsv", tsv(summary)


if __name__ == "__main__":
    p = argparse.ArgumentParser()
    p.add_argument("corpus", type=Path)
    p.add_argument(
        "--compare",
        action="store_true",
        help="Also test 10 sets of rows in all 6 orders",
    )
    p.add_argument(
        "--write",
        action="store_true",
        help="Replace output files instead of checking them",
    )
    args = p.parse_args()
    for name, text in run(train(args.corpus), args.compare):
        file = HERE / name
        if args.write:
            file.write_text(text)
        else:
            assert file.read_text() == text, name
