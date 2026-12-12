"""Check the implications of an initial G against both transcriptions.

See PERSONEN.md. Python 3.10+ and the standard library.
"""
from collections import Counter
from itertools import combinations
from math import ceil
from pathlib import Path
import sys

TITLE = "003 586 027 909 897 586 401 493".split()
A = "056 836 607 679 109 420 032 060 445 384 186".split()
B = "193 855 607 559 765 073 957 679 836 607 779".split()
TRIPLE = ("836", "607", "679")
START = 22  # numeric position of 056, one-based


def transcripts(data):
    a = (data / "target.txt").read_text(encoding="utf-8").split()
    b = (data / "comparison.txt").read_text(encoding="utf-8").split()
    assert a[:8] == TITLE and a[21:34] == ["und", *A, "morgens"]
    assert b[11:24] == ["488", *B, "488"]
    assert a[-4:] == ["ersuche", "016", "546", "475"]
    assert all((a + b).count(c) == 1 for c in a[-3:])
    print("Published transcript windows agree.")


def cuts(word, n):
    """All n nonempty fragments of one word."""
    for split in combinations(range(1, len(word)), n - 1):
        yield tuple(word[i:j] for i, j in zip((0, *split), (*split, len(word))))


def window(when, form="reist", extra=""):
    """Read only the 11 groups between the two 488s. Do not equate reist and Reise.

    Try every allocation of the 11 groups to whole words and possible
    fragments. No fragment can span a space. Distinct groups may agree.
    """
    words = f"{form} {when} zurück verdächtige personen {extra} überwachen".split()
    assert [c for c, freq in Counter(B).items() if freq > 1] == ["607"]
    assert B[2] == B[9] == "607"

    def visit(i, fragments):
        if i == len(words):
            if len(fragments) == len(B):
                yield fragments
            return
        remaining = len(B) - len(fragments)
        other_words = len(words) - i - 1
        limit = min(len(words[i]), remaining - other_words)
        for size in range(1, limit + 1):
            if not other_words and size != remaining:
                continue
            for pieces in cuts(words[i], size):
                row = fragments + pieces
                if len(row) >= 10 and row[2] != row[9]:
                    continue
                yield from visit(i + 1, row)

    yield from visit(0, ())


def placements(values, noun):
    """Try every contiguous span in A, including those with no known group.

    Retain the full set of possible values at 836, 607 and 679. This
    counts distinct projections, never probabilities or dictionary sizes.
    """
    for start in range(len(A)):
        for end in range(start + 1, min(len(A), start + len(noun)) + 1):
            codes = A[start:end]
            for pieces in cuts(noun, len(codes)):
                given = dict(zip(codes, pieces, strict=True))
                for triple in values:
                    if all(given.get(c, v) == v for c, v in zip(TRIPLE, triple)):
                        yield (START + start, START + end - 1, *triple, pieces)


def main():
    if not __debug__:
        sys.exit("Run without -O.")
    transcripts(Path(__file__).resolve().parents[1] / "data")
    titles = [p for p in cuts("kronprinz", len(TITLE)) if p[1] == p[5]]
    assert TITLE[3] == "909" and TITLE[1] == TITLE[5]
    assert len(titles) == 2 and {p[3] for p in titles} == {"n"}
    print("Kronprinz independently gives 909 = n:", titles)

    for when in ("gleichen tags", "gleichentags"):
        rows = list(window(when))
        local = Counter(r[7:] for r in rows if r[7].startswith("g"))
        assert local == {("ge", "person", "en", "überwachen"): 16,
                         ("ge", "persone", "n", "überwachen"): 16}
        print(when, "all fits", len(rows), "G at 679", dict(local))
        values = {(r[8], r[9], r[7]) for r in rows}
        counts = {"gleichen tags": (538, 11), "gleichentags": (845, 35)}
        assert (len(rows), len({x + y for x, y, z in values})) == counts[when]
        print("836 + 607 without G:", len({x + y for x, y, z in values}), "strings")
        fits = set(placements(values, "gefolge"))
        overlaps = {p for p in fits if p[0] <= 25 and p[1] >= 23}
        free = {(p[0], p[1]) for p in fits - overlaps}
        assert len(free) == 29
        assert (22, 22) in free and (26, 26) in free
        assert {p[0] for p in overlaps} == {22, 25}
        assert {p[2:4] for p in overlaps if p[0] == 22} == {("e", "n")}
        print("Disjoint spans (no cross-check):", len(free))
        print("Allowing 607 = n:", sorted({(p[0], p[1]) for p in overlaps}))
        narrowed = [p for p in overlaps if p[3] != "n"]
        assert {p[:5] for p in narrowed} == {
            (25, last, "person", "en", "ge") for last in range(26, 31)
        }
        print("If 607 != n:", sorted({p[:5] for p in narrowed}))
        assert {p[-1] for p in narrowed if p[1] == 26} == {("ge", "folge")}
        assert len({p[-1] for p in narrowed}) == 16
        print("Unique cuts of Gefolge in overlapping spans if 607 != n:",
              len({p[-1] for p in narrowed}))
        for noun in ("gefolge", "geleit", "gepäck", "eskorte", "begleitung", "hofstaat"):
            tests = {p[2:5] for p in placements(values, noun)
                     if p[0:2] == (25, 26) and p[3] != "n"}
            print("25-26", noun, sorted(tests))
            if noun in ("gefolge", "geleit", "gepäck"):
                assert tests == {("person", "en", "ge")}

    # Remove the sole repeat, for example if a digit was transcribed wrongly.
    broken = "reist gleich en tags zurück verdächt i ge personen über wachen".split()
    assert len(broken) == len(B) and broken[2] != broken[9]
    assert "".join(broken) == "reistgleichentagszurückverdächtigepersonenüberwachen"
    print("Without the repeated 607:", broken)
    # Sensitivity to an additional word in a paraphrased gloss. This is a
    # hypothetical insertion, not a reading of the crossed-out handwriting.
    extra = {r[7:] for r in window("gleichentags", extra="zu") if r[7].startswith("g")}
    assert extra == {("ge", "personen", "zu", "überwachen")}
    print("Inserting zu before überwachen:", sorted(extra))

    # Only for a name spelt with short fragments. Dedicated entries,
    # abbreviations and other ways of referring to the person evade the bound.
    for name in ("montignoso", "luise", "thun"):
        print("Minimum groups for", name, "with caps 2, 3:",
              [ceil(len(name) / cap) for cap in (2, 3)])
    assert ceil(len("montignoso") / 3) > 3
    assert ceil(len("luise") / 2) + 1 > 3


if __name__ == "__main__":
    main()
