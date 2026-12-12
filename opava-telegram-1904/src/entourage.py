"""Check both readings, then test the three shared groups without assuming G.

Pass the optional path to the historical TEI directory to recompute the
published counts from the original edition. See PERSONEN.md for the source.
"""
import csv
import hashlib
from collections import Counter, defaultdict
from pathlib import Path
from itertools import product, combinations
import re
import sys
import xml.etree.ElementTree as ET

import rotation
from unanchored import gloss_words

DATA = Path(__file__).resolve().parents[1] / "data"
WORD = re.compile(r"[a-zäöüß]+")


def read(node):
    tag = node.tag.split("}")[-1]
    if tag in {"note", "head", "bibl", "index", "del", "label"}:
        return ""
    if tag == "choice":
        for variant in ("orig", "abbr", "sic", "reg", "expan", "corr"):
            sub = node.find("{*}" + variant)
            if sub is not None:
                return read(sub)
    return (node.text or "") + "".join(read(c) + (c.tail or "") for c in node)


def paragraphs(root):
    tag = root.tag.split("}")[-1]
    if tag in {"note", "bibl"}:
        return
    if tag == "p":
        yield WORD.findall(read(root).lower().replace("ſ", "s"))
        return
    for sub in root:
        yield from paragraphs(sub)


def corpus(paths):
    for path in paths:
        doc = ET.parse(path)
        for div in doc.iterfind(".//{*}div[@type='protocol']"):
            for words in paragraphs(div):
                if words:
                    yield path.stem, words


def inputs(data):
    rotation.transcripts(data)
    words = (data / "target.txt").read_text(encoding="utf-8").split()
    assert words[9:14] == "904 504 626 904 607".split()
    assert words[1:6] == "586 027 909 897 586".split()
    assert set(rotation.B).isdisjoint({"909", "897", "586", "904"})


def projections():
    # Only the title and territory are fitted in the target. No G or count.
    cuts = rotation.cuts
    title = [p for p in cuts("kronprinz", 8) if p[1] == p[5]]
    name = [p for p in cuts("sachsen", 5) if p[0] == p[3]]
    assert len(title) == len(name) == 2
    assert {p[1:5] for p in title} == {("r", "o", "n", "p")}
    assert {(p[0], p[4]) for p in name} == {("s", "en")}
    assert rotation.B[7:10] == ["679", "836", "607"]
    assert rotation.A[1:4] == ["836", "607", "679"]
    sets = []
    for when in ("gleichen tags", "gleichentags"):
        rows = list(rotation.window(when))
        rows = [r for r in rows if r[9] == "en"]
        assert len(rows) == 253
        groups = {}
        for n in range(5):
            for chars in combinations("nprs", n):
                good = [r for r in rows if set(r).isdisjoint(chars)]
                groups["".join(chars)] = {(r[8], r[9], r[7]) for r in good}
        fixed = [r for r in rows if set(r).isdisjoint("nprs")]
        assert len(fixed) == 186
        assert {r[10] for r in fixed} == {"überwachen"}
        sets.append(groups)
    assert sets[0] == sets[1] and len(sets[0][""]) == 26
    return sets[0]


def scan(data, values):
    samples = defaultdict(list)
    # The start and end are open. Space permitted only at a group break.
    patterns = defaultdict(set)
    for a, b, c in values:
        for i, j in product(("", " "), repeat=2):
            s = a + i + b + j + c
            patterns[s].add((a, b, c))
    for doc, words in data:
        line = " ".join(words)
        for phrase, triples in patterns.items():
            pos = line.find(phrase)
            while pos != -1:
                end = pos + len(phrase)
                left = line.rfind(" ", 0, pos) + 1
                right = line.find(" ", end)
                if right == -1:
                    right = len(line)
                for triple in triples:
                    samples[(triple, pos == left, phrase)].append(
                        (doc, line[left:right], line[max(0,left-23):right+24]))
                pos = line.find(phrase, pos + 1)
    return samples


def choose(tei):
    # First 1,000 catalog entries exposed by the GitHub directory listing,
    # including non-protocol files. Use the fixed final protocol as the cutoff.
    early = sorted(p for p in tei.glob("MRP-1-*-P-*.xml")
                   if p.name <= "MRP-1-3-02-0-18531009-P-0165.xml"
                   and re.fullmatch(r".+-P-\d+\.xml", p.name))
    late = sorted(p for p in tei.glob("MRP-3-0-08-1-*-P-*.xml")
                  if re.fullmatch(r"MRP-3-0-08-1-191[456]\d{4}-P-\d{4}\.xml", p.name)
                  and 1 <= int(p.stem[-4:]) <= 120)
    assert len(early) in (94, 938), len(early)
    assert sorted(int(p.stem[-4:]) for p in late) == list(range(1, 121))
    return (early[::10] if len(early) == 938 else early), late


def time_control():
    # A model check, not a reconstruction of six entries.
    clock = rotation.A[5:]
    assert clock == "420 032 060 445 384 186".split()
    assert len(set(clock)) == len(clock) == 6
    for minutes in ("14", "15"):
        digits = "1" + minutes
        assert len(set(digits)) < len(digits)
        whole = ["am", "9", "juli", "1", "uhr", minutes]
        assert len(set(whole)) == len(clock)
        print("Whole minute example:", dict(zip(clock, whole)))


def complete_examples(data):
    """Two complete hypothetical keys. Check collisions in both directions.

    Whitespace separates groups. The form reis denotes a single stem.
    Keep the four open words out of the numeric dictionary.
    """
    target = (data / "target.txt").read_text(encoding="utf-8").split()
    other = (data / "comparison.txt").read_text(encoding="utf-8").split()
    gloss = ("heute abends trifft de u t sch er kaiser teschen ein und "
             "reis gleich en tags zurück verdächt i ge person en überwachen "
             "und von reis zurück halten").split()
    assert len(gloss) == len(other) == 28
    assert "".join(gloss) == "".join(gloss_words(False, "reis"))
    assert sum(c.isdigit() for c in target) == 52

    keys = []
    for party, movement in [
        ("acht person en ge folge", "oder berg durch reis via"),
        ("begleit person en ge denkt", "ab oderberg zu reis via"),
    ]:
        reading = ("k r o n p r in z von s a ch s en mit fünf seiner k in de r und "
                   + party + " am 9 juli 1 uhr 15 morgens " + movement
                   + " r u t t ka nach t a t ra f ür ed ersuche um sofortigen bericht")
        mapping, reverse = {}, {}
        for codes, parts in ((target, reading.split()), (other, gloss)):
            for code, part in zip(codes, parts, strict=True):
                if not code.isdigit():
                    assert part == code
                    continue
                assert mapping.setdefault(code, part) == part, (code, part)
                assert reverse.setdefault(part, code) == code, (code, part)
        assert [mapping[g] for g in rotation.A[1:4]] == ["person", "en", "ge"]
        print("Consistent example:", party, "/", movement, len(mapping), "entries")
        keys.append(mapping)
    diff = {k for k in keys[0] if keys[0][k] != keys[1][k]}
    assert diff == {"056", "109", "899", "390", "556"}
    assert len(keys[0]) == len(keys[1]) == 57
    assert all((target + other).count(c) == 1 for c in diff)
    print("Different assignments:", sorted(diff))


def tabulate(samples, values):
    counts = {t: [0, 0] for t in values}
    for (triple, start, _), examples in samples.items():
        counts[triple][0 if start else 1] += len(examples)
    return counts


def published_counts(options):
    counts = {}
    with (DATA / "passages.tsv").open(encoding="utf-8", newline="") as file:
        reader = csv.reader(file, delimiter="\t")
        assert next(reader) == ["836", "607", "679", "word_start", "inside_word"]
        for a, b, c, start, inside in reader:
            triple = a, b, c
            assert triple not in counts
            counts[triple] = [int(start), int(inside)]
            assert min(counts[triple]) >= 0
    assert counts.keys() == options[""]
    attested = {t for t, pair in counts.items() if sum(pair)}
    survivors = {k: v & attested for k, v in options.items()}
    for key in ("", "n", "ns", "nps", "nprs", "npr", "nrs", "prs"):
        print("Reserved:", key or "-", "projections:", len(options[key]),
              "attested:", len(survivors[key]), sorted(survivors[key]))
    assert len(attested) == 10
    target = {("person", "en", "ge"), ("person", "en", "e")}
    assert survivors["nprs"] == target
    assert all(v - target for k, v in survivors.items() if k != "nprs")
    assert {t for t, pair in counts.items() if pair[0]} == target
    assert counts["person", "en", "e"] == [4, 1]
    assert counts["person", "en", "ge"] == [2, 2]
    print("Published counts: 6 word starts, 3 inside words")
    return counts, target


def main():
    if not __debug__:
        sys.exit("Run without -O.")
    inputs(DATA)
    complete_examples(DATA)
    options = projections()
    assert len(options["nprs"]) == 15
    print("Sachsen alone:", len(options[""]), "projections")
    print("No second N, P, R, S:", sorted(options["nprs"]))
    time_control()
    # Synthetic test. A non-Personen projection is not a logical impossibility.
    fake = scan([("control", ["millionen", "persönlich"])], options["nprs"])
    assert (("on", "en", "pers"), False, "onen pers") in fake
    published, target = published_counts(options)
    if len(sys.argv) == 1:
        print("Pass the TEI directory to recompute the extract.")
        return
    early, late = choose(Path(sys.argv[1]))
    data = []
    for paths in (early, late):
        chunk = list(corpus(paths))
        totals = len(paths), len({doc for doc, _ in chunk}), sum(len(w) for _, w in chunk)
        print("Files, nonempty protocols, tokens:", totals)
        assert totals == ((94, 94, 116987) if paths is early else (120, 60, 69600))
        data.extend(chunk)
    digest = hashlib.sha256("".join(
        f"{doc} {' '.join(words)}\n" for doc, words in data
    ).encode()).hexdigest()
    assert digest == "762c2cedeb1aa32149b9333c619106f389eef775088859382a50d4c459682ed0"
    print("Normalized SHA-256:", digest)
    samples = scan(data, sorted(options[""]))
    assert tabulate(samples, options[""]) == published
    print("All 26 rows agree with the historical text.")
    counts = Counter()
    for (triple, start, phrase), examples in sorted(samples.items()):
        if triple in target:
            assert phrase in {"personen e", "personen ge"}
            counts[phrase, start] += len(examples)
            for doc, word, context in examples:
                print(doc, phrase, word, "|", context)
    assert counts == {("personen ge", True): 2, ("personen ge", False): 2,
                      ("personen e", True): 4, ("personen e", False): 1}
    edges = Counter(pair for _, words in data for pair in zip(words, words[1:]))
    assert edges["personen", "gefolge"] == 0
    print("Observed:", counts, "personen gefolge:", edges["personen", "gefolge"])
    # Independent regex check for the set of contiguous matches. Do not anchor
    # either outer edge. No paragraph boundary can be crossed.
    lines = "\n".join(" ".join(words) for _, words in data)

    def hits(triples):
        return {t for t in triples if re.search(" ?".join(t), lines)}

    assert hits(options[""]) == {k[0] for k in samples}
    # Relax EN but retain the ban on a second code for N, P, R, S.
    # This is a local sensitivity test, not a full alternative title.
    for when in ("gleichen tags", "gleichentags"):
        free = {(x[8], x[9], x[7]) for x in rotation.window(when)
                if set(x).isdisjoint("nprs")}
        alt = hits(free) - target
        print("Without 607=EN:", when, "additional hits:", sorted(alt))
        if when == "gleichen tags":
            assert not alt
        else:
            assert alt == {("b", "e", "ü"), ("überwa", "ch", "en"),
                           ("überwac", "h", "en")}


if __name__ == "__main__":
    main()
