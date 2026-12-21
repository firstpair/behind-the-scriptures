#!/usr/bin/env python3
"""Repeat the book's two searches from the public Verified Bible checkout.

The Python search starts with the Talmud names in the exported proofs.
Crossings.lean instead starts with the passages in the compiled book.
With --lean, require identical rows including every witness on both sides.
"""
import argparse
from collections import defaultdict
import json
from pathlib import Path
import re
import subprocess
import tomllib

ROOT = Path(__file__).resolve().parents[1]
RESULTS = ROOT / "evidence/crossings.json"
BIBLE = "47c31b014bdcd31ff7e5e8c7efe84ee8a9f590a5"
TALMUD = "448b26fac52a38d5c1605f9d49daa2af772ae5df"


def read(path):
    return json.loads(path.read_text())


def catalogue(repo):
    verses = {}
    for path in sorted((repo / "Canon/Books").glob("*.lean")):
        for line in path.read_text().splitlines():
            if " -- " not in line:
                continue
            topics, ref = re.search(r", \[([^\]]*)\]⟩,? -- (\w+\.\d+\.\d+)$", line).groups()
            text, _ = json.JSONDecoder().raw_decode(line[line.index('"'):])
            assert ref not in verses and text
            verses[ref] = dict(text=text, topics=re.findall(r"«([^»]+)»", topics))
    tags = {ref for ref, row in verses.items() if row["topics"]}
    stories = (repo / "Canon/Episodes.lean").read_text()
    occurrences = [".".join(parts) for parts in
                   re.findall(r"⟨\.«(\w+)», (\d+), (\d+)⟩", stories)]
    episodes = set(occurrences)
    assert episodes == {r for r in tags if "Story passages" in verses[r]["topics"]}
    assert (len(verses), len(tags), len(occurrences), len(episodes)) == (35811, 3790, 528, 526)
    return verses, {"water": tags, "episode": episodes}


def check_edition(repo):
    # The release adds AnTT/, a README link and kernel instructions at the root.
    # Compare the actual checkout to the text we read, including local edits.
    subprocess.run(["git", "-C", str(repo), "diff", "--quiet", BIBLE, "--", ".",
                    ":(exclude)AnTT/**", ":(top,literal,exclude)README.md",
                    ":(top,literal,exclude)AGENTS.md"], check=True)


def search(repo):
    # Rebuild the Douay references from the Hebrew address AND word interval.
    assert tomllib.loads((repo / "lakefile.toml").read_text())["require"][0]["rev"] == TALMUD
    check_edition(repo)
    verses, indices = catalogue(repo)
    address = read(repo / "Citations/Douay.json")
    quotes = read(repo / "quotations.json")
    assert len(quotes) == len({c["theorem"] for c in quotes}) == 3472
    qtext = (repo / "Quotations.lean").read_text().splitlines()
    models = read(repo / "statements.json")
    by_proof = defaultdict(list)
    readings = {}
    for row in models:
        if row["links"]:
            assert "↔" in row["type"]
            name = row["theorem"]
            readings[name] = dict(title=row["title"], path=row["url"].split("/blob/main/")[1])
            for k in row["links"]:
                by_proof[k].append((name, set(row["refs"])))
    citations = {}
    supported = defaultdict(dict)
    spans = {}
    for c in quotes:
        name = c["theorem"]
        he = c["hebrew"]
        key = f"{he}@{c['offset']}+{len(c['words'])}"
        spans[name] = set(address.get(key, [he]))
        assert spans[name] and spans[name] <= verses.keys()
        assert qtext[c["first"] - 1].startswith("theorem " + name.split(".")[-1] + " ")
        citations[name] = dict(hebrew=he, words=" ".join(c["words"]), page=c["source"],
                               line=c["first"], refs=sorted(spans[name]))
        for k in c["links"]:
            hits = sorted(a for a, refs in by_proof[k] if spans[name] <= refs)
            if hits:
                supported[k][name] = hits

    # Do not count a quotation straddling the boundary on either side.
    pairs = defaultdict(dict)
    for label, selected in indices.items():
        for k, witnesses in supported.items():
            inside = [a for a in witnesses if spans[a] <= selected]
            outside = [b for b in witnesses if spans[b].isdisjoint(selected)]
            for a in inside:
                for b in outside:
                    pairs[label, a, b][k] = [witnesses[a], witnesses[b]]

    used_quotes = {c for _, a, b in pairs for c in (a, b)}
    used_readings = {name for p in pairs.values() for ends in p.values()
                     for side in ends for name in side}
    used_refs = {r for c in used_quotes for r in spans[c]}
    # All the exported hits in this revision are single-address quotations.
    assert all(len(spans[c]) == 1 for c in used_quotes)
    for name in used_readings:
        path, line = readings[name]["path"].split("#L")
        actual = (repo / path).read_text().splitlines()[int(line) - 1]
        assert actual.startswith("theorem " + name.split(".")[-1] + " "), name
    return dict(bible=BIBLE, talmud=TALMUD,
                verses={r: verses[r] for r in sorted(used_refs)},
                citations={c: citations[c] for c in sorted(used_quotes)},
                readings={a: readings[a] for a in sorted(used_readings)},
                pairs=[dict(index=label, inside=a, outside=b, via=dict(sorted(pairs[label,a,b].items())))
                       for label, a, b in sorted(pairs)])


def rows(data):
    for pair in data["pairs"]:
        for k, (a, b) in pair["via"].items():
            yield "\t".join([pair["index"], pair["inside"], pair["outside"], k,
                             " ".join(a), " ".join(b)])


def check(data):
    assert (data["bible"], data["talmud"]) == (BIBLE, TALMUD)
    all_pairs = {}
    assert len(data['verses']) == 262 and len(data['citations']) == 294 and len(data['readings']) == 239
    for c in data['citations'].values():
        assert c['line'] > 0 and len(c['words'].split()) >= 3 and len(c['refs']) == 1
    for reading in data['readings'].values():
        assert re.fullmatch(r'Bible/\w+\.lean#L\d+', reading['path']) and reading['title']
    results = {k for p in data['pairs'] for k in p['via']}
    assert len(results) == 138 and all(re.fullmatch(r'Talmud\.\w+\.\w+', k) for k in results)
    for label, expected in [("water", (230, 192, 181, 113)), ("episode", (29, 23, 21, 6))]:
        found = [p for p in data["pairs"] if p["index"] == label]
        names = {(p["inside"], p["outside"]) for p in found}
        assert len(found) == len(names)
        all_pairs[label] = names
        refs = set()
        separate = uses = 0
        for p in found:
            ends = [data["citations"][p[k]] for k in ("inside", "outside")]
            assert ends[0]['page'] == ends[1]['page']
            addresses = tuple(c["refs"][0] for c in ends)
            refs.add(addresses)
            for i, r in enumerate(addresses):
                topics = data["verses"][r]["topics"]
                assert (bool(topics) if label == "water" else "Story passages" in topics) == (i == 0)
            assert p["via"]
            uses += len(p["via"])
            for a, b in p["via"].values():
                assert a and b and set(a + b) <= data["readings"].keys()
            separate += not any(set(a) & set(b) for a, b in p["via"].values())
        actual = uses, len(names), len(refs), separate
        assert actual == expected, (label, actual)
        print(label, "proof rows, quotation pairs, address pairs, separate readings", *actual)
    assert len(all_pairs['episode'] & all_pairs['water']) == 16
    assert len(all_pairs['episode'] - all_pairs['water']) == 7


def compare(repo, lean=None, write=False):
    data = search(repo)
    check(data)
    if lean:
        assert sorted(rows(data)) == sorted(lean.read_text().splitlines()), "Lean and Python rows differ"
        print("Both searches return the same 259 rows and supporting arguments.")
    if write:
        RESULTS.write_text(json.dumps(data, ensure_ascii=False, indent=2) + "\n")
    assert read(RESULTS) == data, "Crossings changed against the published evidence"


if __name__ == "__main__":
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("bible", type=Path)
    parser.add_argument("--lean", type=Path, help="TSV produced by Crossings.lean")
    parser.add_argument("--write", action="store_true")
    args = parser.parse_args()
    if args.write and not args.lean:
        parser.error("compare with the compiled result before writing")
    compare(args.bible, args.lean, args.write)
