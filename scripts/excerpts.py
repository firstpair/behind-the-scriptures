"""Intersect paragraph citations with word positions in the indexed Lean excerpts."""
from argparse import ArgumentParser
from collections import Counter, defaultdict
import gzip
from hashlib import sha256
import json
from pathlib import Path
import sys
from catalogue import FINAL, require

# Reuse only the published tokenizer and citation rules. None of the Lean entry points run.
TOOLS = {
    "export": "b4d4a9e14b678ce019ed71280638644b786b62f0a6f5504274defd59ba928ffe",
    "paragraphs": "74ce04f5d7544d0e41abe123da83d5ff32666542ce6c027bc6d8f3f153b0339b",
    "quotations": "5e9aad963bfca797c47d694cfaec5a2ff406fab840c701d96000b41f18e225b6"
}
CITATIONS = ("single", "range_only")
STATES = ("all", "part", "none")
FIELDS = ("paragraphs", "lists", "tokens", "listed", "distinct", "no_words",
          "whole_in_one", "whole_by_union")


def readers(repo):
    folder = repo.resolve() / "scripts"
    for name, digest in TOOLS.items():
        require(sha256((folder / (name + ".py")).read_bytes()).hexdigest() == digest, name)
    sys.path.append(str(folder))
    try:
        import paragraphs as p
        import quotations as q
        for name in TOOLS:
            require(Path(sys.modules[name].__file__).resolve() == folder / (name + ".py"), name)
    finally:
        sys.path.pop()
    return p, q


def merged_length(spans):
    """Length of a union of half-open intervals, irrespective of order or overlap."""
    end = total = 0
    for start, stop in sorted(spans):
        total += max(0, stop - max(start, end))
        end = max(end, stop)
    return total


def lengths(p, q, book, sources):
    for field in ("witness", "supplement"):
        if field not in book:
            continue
        selected = book[field]
        path = p.source_file(sources, book, selected)
        doc = p.read(path)
        for key in p.verify_sections(doc, book, selected, path):
            if book["tradition"] == "Bavli":
                rows = doc["text"][p.side_number(key)]
            else:
                chapter, law = map(int, key.split(":"))
                rows = doc["text"][chapter - 1][law - 1]
            for n, text in enumerate(rows, 1):
                yield key, n, len(q.words(text))


def collect(repo, register, sources):
    p, q = readers(repo)
    books, _ = p.load_index()
    raw = register.read_bytes()
    if raw[:2] == b"\x1f\x8b":
        raw = gzip.decompress(raw)
    expected = json.loads((Path(__file__).parents[1] / "evidence/catalogue.json").read_bytes())
    require(sha256(raw).hexdigest() == expected["register_sha256"], "1.0 register")
    singles, cited = set(), set()
    for label in sorted({r["source"] for r in json.loads(raw)}):
        if label.startswith("Mishnah "):
            continue
        name, spans = p.resolve(books, label)
        items = [(name, side, n) for side, n in p.paragraphs(spans)]
        cited.update(items)
        if len(items) == 1:
            singles.update(items)
    excerpts = defaultdict(list)
    for _, name, key, n, start, stop in p.load_quotations(books):
        excerpts[name, key, n].append((start, stop))
    out = defaultdict(Counter)
    divided = []
    for name, book in books.items():
        seen = set()
        for key, n, length in lengths(p, q, book, sources):
            point = name, key, n
            require(point in cited, point)
            cited.remove(point)
            seen.add((key, n))
            spans = excerpts.pop(point, [])
            require(all(0 <= start < stop <= length for start, stop in spans), point)
            union = merged_length(spans)
            state = "none" if not spans else "all" if union == length else "part"
            citation = "single" if point in singles else "range_only"
            if state == "all" and (0, length) not in spans:
                divided.append([*point, length, sorted([a,b] for a,b in spans)])
            for table in (book["tradition"], "total"):
                row = out[table]
                row[citation + "_" + state] += 1
                row["paragraphs"] += 1
                row["lists"] += len(spans)
                row["tokens"] += length
                row["listed"] += sum(b - a for a, b in spans)
                row["distinct"] += union
                row["no_words"] += int(length == 0)
                row["whole_in_one"] += int((0, length) in spans)
                row["whole_by_union"] += int(state == "all" and (0, length) not in spans)
        require(seen == {(k, i) for k, v in book["sections"].items() for i in range(1, v+1)}, name)
    require(not cited and not excerpts, "unmatched positions")
    for table in out.values():
        for a in CITATIONS:
            for b in STATES:
                table.setdefault(a + "_" + b, 0)
    return {"revision": FINAL, "counts": dict(out), "divided": divided}


def check(data, repo=None, register=None, sources=None):
    require(merged_length([(4, 7), (0, 3), (1, 2), (7, 10), (6, 7), (8, 10)]) == 9,
            "interval union")
    require(data["revision"] == FINAL, "excerpts edition")
    rows = data["counts"]
    require(set(rows) == {"Bavli", "Yerushalmi", "total"}, "collections")
    for name, r in rows.items():
        require(set(r) == set(FIELDS) | {a+"_"+b for a in CITATIONS for b in STATES}, name)
        require(all(type(v) is int and v >= 0 for v in r.values()), name)
        require(sum(r[a+"_"+b] for a in CITATIONS for b in STATES) == r["paragraphs"]
                and r["whole_in_one"] + r["whole_by_union"] == r["single_all"] + r["range_only_all"]
                and r["distinct"] <= min(r["tokens"], r["listed"]), name)
    t = rows["total"]
    require(all(v == rows["Bavli"][k]+rows["Yerushalmi"][k] for k, v in t.items()), "totals")
    require(t["paragraphs"] == 94045 and t["single_none"] + t["range_only_none"] == 94045-61421
            and t["lists"] == 66391 and t["listed"] == 1574935
            and sum(t["single_"+b] for b in STATES) == 28791, "citation and list margins")
    require(data["divided"] == [["Jerusalem Talmud Yevamot", "10:7", 8, 36, [[0,16],[16,36]]]]
            and t["whole_by_union"] == 1, "two Calebs")
    require(t["whole_in_one"] == 61132 and t["single_part"] + t["range_only_part"] == 288
            and t["tokens"] == 2669821 and t["distinct"] == 1473481, "all word counts")
    if sources:
        require(repo and register and data == collect(repo, register, sources), "position counts")
    print("Checked citation and word position counts for both Talmuds.", file=sys.stderr)


if __name__ == "__main__":
    parser = ArgumentParser(description=__doc__)
    for opt in ("talmud", "register", "sources"):
        parser.add_argument(opt, type=Path)
    args = parser.parse_args()
    result = collect(args.talmud, args.register, args.sources)
    check(result)
    print(json.dumps(result, indent=2, sort_keys=True))
