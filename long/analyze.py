"""Reproduce the 80279 control and the conditional letter-count comparison."""
import argparse
from collections import Counter, defaultdict
from fractions import Fraction
from hashlib import sha256
from itertools import combinations
from math import comb
from pathlib import Path
import subprocess
import sys

HERE = Path(__file__).resolve().parent
sys.path.insert(0, str(HERE.parent))
from verify import CASES, decrypt, permute, require

FILES = {
    "80263": (88, "hiuao", "6d6cf2916f114f1299734e47a32acbd495b33bae598381a90dad1388d04350ab"),
    "80267": (92, "qdbnz", "37fe196384900e24a1d6b569b3630756b0e4d78ecd429a55e29d51b4cfb4009a"),
    "80279": (78, "simcr", "f2d73d6d40839b0cabe813b2aa8ab708d7cf6725c602bab9bd56524434f5f3ed"),
}
CONTROL = [
    [3,6,8,10,13,15,11,18,2,17,20,4,1,9,7,5,14,12,16,19],
    [3,10,18,15,19,6,7,12,11,14,17,5,9,13,8,16,4,1,2],
    [3,8,10,1,16,14,18,12,4,2,7,9,17,11,15,13,5,6],
]
KEYS = {k: v["ranks"] for k, v in CASES.items()}
KEYS["80279"] = CONTROL


def raw(number):
    directory = HERE if number in FILES else HERE.parent
    data = (directory / (number + ".txt")).read_bytes()
    if number in FILES:
        count, marker, digest = FILES[number]
    else:
        info = CASES[number]
        count, marker, digest = info["size"] // 5 + 1, info["marker"], info["sha256"]
    require(sha256(data).hexdigest() == digest, f"changed file {number}")
    groups = data.decode("ascii").split()
    require(len(groups) == count and groups[8] == marker, "bad grouping")
    require(all(g.isalpha() and g.islower() and len(g) == 5 for g in groups), "bad group")
    return "".join(groups)


def body(number):
    s = raw(number)
    return s[:40] + s[45:]


def control(solver=None):
    ref = "".join((HERE / "80279-reference.txt").read_text(encoding="ascii").split())
    require(len(ref) == 385, "bad reference")
    prefix = ref[:281]
    if solver:
        for number in ("80279", "80263", "80267"):
            group_file = (HERE / (number + ".txt")).read_text(encoding="ascii")
            output = subprocess.check_output(
                [str(solver.resolve()), prefix, prefix.replace("coneniani", "cojenieani")],
                input=group_file, text=True).splitlines()
            print(number, output[0])
            if number == "80279":
                orders = [list(map(int, x.split()[1:])) for x in output[1:4]]
                expected = [[r.index(i) + 1 for i in range(1, len(r)+1)] for r in CONTROL]
                require(orders == expected and output[4] == decrypt(body(number), CONTROL),
                        "control key recovery failed")
    for r in CONTROL:
        require(sorted(r) == list(range(1, len(r)+1)), "bad key")
    literal = decrypt(body("80279"), CONTROL)
    diffs = [(i+1, a, b) for i, (a, b) in enumerate(zip(literal, ref)) if a != b]
    require(diffs == [(6, "m", "a"), (280, "r", "k")], "control differences changed")
    require(literal[281:] == ref[281:], "held-out suffix mismatch")
    enc = "".join(permute(literal, CONTROL))
    require(enc[:40] + "simcr" + enc[40:] == raw("80279"), "re-encryption failed")
    indices = permute(range(385), CONTROL)
    for i, a, b in diffs:
        pos = indices.index(i - 1)
        pos += 5 * (pos >= 40)
        print(f"80279 P{i} {a}->{b} at group {pos//5+1} letter {pos%5+1}")
    print("80279 literal", literal)
    print("Held out", len(literal[281:]), literal[281:])


def overlap(a, b):
    """Exact tail under a random re-partition conditional on both sample sizes.

    A realization with k out of m copies in a contributes max(2k-m,0)
    excess letters on side a, and max(m-2k,0) on side b. Keep only
    realizations at least as close as observed. The difference between the
    two final excess counts fixes the sample sizes.
    """
    left, right = Counter(a), Counter(b)
    excess_a = sum((left-right).values())
    excess_b = sum((right-left).values())
    weights = {(0, 0): 1}
    for m in sorted((left+right).values(), reverse=True):
        next_weights = defaultdict(int)
        for k in range(m+1):
            da, db = max(2*k-m, 0), max(m-2*k, 0)
            if da > excess_a or db > excess_b:
                continue
            ways = comb(m, k)
            for (i, j), count in weights.items():
                if i+da <= excess_a and j+db <= excess_b:
                    next_weights[i+da, j+db] += ways * count
        weights = next_weights
    hits = sum(w for (i, j), w in weights.items() if i-j == len(a)-len(b))
    return len(a)-excess_a, Fraction(hits, comb(len(a)+len(b), len(a)))


def test_tail():
    pool = "aabbbcc"
    for m in (2, 3, 5):
        sample = list(combinations(range(len(pool)), m))
        common = []
        for s in sample:
            x = Counter(pool[i] for i in s)
            common.append(sum((x & (Counter(pool)-x)).values()))
        for s, value in zip(sample, common):
            a = "".join(pool[i] for i in s)
            b = "".join(pool[i] for i in range(len(pool)) if i not in s)
            tail = Fraction(sum(n >= value for n in common), len(common))
            require(overlap(a, b) == (value, tail), "incorrect hypergeometric tail")


def language_sample(corpus):
    import unicodedata
    require(corpus is not None, "pass --corpus sk_snk-ud-dev.conllu")
    data = corpus.read_bytes()
    require(sha256(data).hexdigest() == "f3b4d37ac0c4baf08758aaa590f914c9dfbe3afbaa55b1a46c20caf52e11c2d4",
            "expected UD Slovak-SNK dev, r2.15, LF endings")
    text = "".join(line[9:] for line in data.decode("utf8").splitlines() if line.startswith("# text = "))
    sample = "".join(x for x in unicodedata.normalize("NFD", text.lower()) if "a" <= x <= "z")
    return sample


def compare_windows(sample, stride=50):
    from string import ascii_lowercase

    def windows(size):
        for start in range(0, len(sample)-size+1, stride):
            count = Counter(sample[start:start+size])
            yield start, [count[c] for c in ascii_lowercase]

    a, b = body("80263"), body("80267")
    common = sum((Counter(a) & Counter(b)).values())
    distance = len(a) + len(b) - 2*common
    larger = list(windows(len(b)))
    total = hits = 0
    for i, x in windows(len(a)):
        for j, y in larger:
            if i+len(a) <= j or j+len(b) <= i:
                total += 1
                hits += sum(abs(u-v) for u, v in zip(x, y)) <= distance
    print(f"Slovak sample {len(sample)} letters, stride {stride}, L1 <= {distance}: {hits}/{total}")


def scan(binary, sample, verbose):
    lines = [sample]
    for triple in KEYS.values():
        for key in triple:
            lines.append(" ".join(map(str, [len(key)] + [key.index(r+1) for r in range(len(key))])))
    # Positive controls are presented with the two unknown samples.
    for number in list(KEYS) + ["80263", "80267"]:
        lines.append(f"{number} {0 if number in KEYS else 2} {raw(number)}")
    args = [str(binary.resolve()), "--text"]
    out = subprocess.check_output(args, input="\n".join(lines)+"\n", text=True).splitlines()
    require(len(out) == 28, "expected 14 scan results and their texts")
    for header, text in zip(out[::2], out[1::2]):
        number = header.split()[0]
        if number in KEYS:
            require(text == decrypt(body(number), KEYS[number]), "control not recovered")
        print(header)
        if verbose:
            print(text)


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--solver", type=Path, help="compiled ../recover.cpp")
    parser.add_argument("--scan", type=Path, help="compiled scan.cpp")
    parser.add_argument("--corpus", type=Path, help="UD Slovak-SNK r2.15 dev file")
    parser.add_argument("--text", action="store_true", help="show best candidates even if unreadable")
    args = parser.parse_args()
    control(args.solver)
    test_tail()
    for process in (raw, body):
        for i, j in [("80263","80267"), ("80264","80268"), ("80263","80279"), ("80267","80279")]:
            a, b = process(i), process(j)
            match, p = overlap(a, b)
            print(f"{process.__name__} {i} {j} common={match} excess={len(a)-match}/{len(b)-match} p={float(p):.9g}")
    if args.corpus or args.scan:
        sample = language_sample(args.corpus)
        compare_windows(sample)
        if args.scan:
            scan(args.scan, sample, args.text)


if __name__ == "__main__":
    main()
