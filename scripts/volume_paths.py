#!/usr/bin/env python3
"""Reconstruct missing volume equality proofs from one of two frozen exports.

Run on the *original* translator drafts. The output is a new directory containing
only the changed JSONL files and the record of their hashes. It is an input to
the standard checker, never a substitute for checking either kernel. The shape
checks refer to the exact export described in "Formalising the Bible and the
Talmud". They deliberately fail on a different set of chapters or equalities.
"""
import argparse
import hashlib
import json
from pathlib import Path
import re

TARGETS = {
    "it": {"BJob": 14, "BLuk": 17, "BPro": 27, "BPsa": 47, "BSir": 31},
    "la": {"B1Ch": 24, "B1Sa": 30, "BDeu": 8, "BPsa": 105, "BSir": 4},
    "ru": {"B1Ch": 24, "B1Sa": 30, "BDeu": 8, "BGen": 30, "BJhn": 18, "BPsa": 107},
}

MARITIME = {
    "it": {"BJhn": 18, "BJob": 14, "BPro": 27, "BPsa": 47, "BSir": 31},
    "la": {"B1Ch": 24, "B1Sa": 30, "BDeu": 8, "BLuk": 17, "BPsa": 105, "BSir": 4},
    "ru": {"B1Ch": 24, "B1Sa": 30, "BAct": 21, "BDeu": 8, "BGen": 30, "BLuk": 17, "BPsa": 107},
}


def require(ok, label):
    if not ok:
        raise ValueError(label)


def body(item):
    name, value = item["body"].split(" =", 1)
    require(name == item["name"], name)
    return value.lstrip("\n")


def digest(s):
    return hashlib.sha256(s.encode()).hexdigest()


def repair(rows, prefix, chapter):
    by_lean = {d.get("lean"): d for d in rows}
    root = prefix + ".volume"
    book, revised, proof = (by_lean[root + suffix] for suffix in ("", ".nat", ".nat_eq"))
    page_n = prefix + ".chapter" + str(chapter)
    page, new = by_lean[page_n], by_lean[page_n + ".nat"]
    require(page_n + ".nat_eq" not in by_lean, page_n + " already has a path")
    original = proof["term"]
    p, q = page["name"], new["name"]
    require(p in original and q not in original, page_n + " unexpected proof")
    # The two closed chapter expressions must already have identical data.
    calls = re.compile(r"\btranslation\b")
    require(calls.sub("translation-nat", body(page)).split() == body(new).split(),
            page_n + " changed beyond the translation function")
    parts = [d for d in rows
             if re.fullmatch(re.escape(prefix) + r"\.chapter[0-9]+", d.get("lean") or "")]
    require(parts, prefix)
    names = {r["name"]: r["lean"] for r in parts}
    twin = {s: by_lean[t + ".nat"]["name"] for s, t in names.items()}
    home = "ml." + prefix.removeprefix("Bible.")
    path = {s: ("one_page" if t == page_n else by_lean[t + ".nat_eq"]["name"])
            for s, t in names.items()}
    match = re.compile(r"(?<![\w-])(?:" + "|".join(map(re.escape, names)) + r")(?![\w-])")
    require(set(match.findall(body(book))) == names.keys(), root + " missing chapters")
    require(match.sub(lambda m: twin[m[0]], body(book)).split() == body(revised).split(),
            root + " changed beyond the chapter references")
    page_type = page["sig"].split(" : ", 1)[1]
    require(new["sig"].split(" : ", 1)[1] == page_type, page_n + " different types")
    eq = "◌≡◌ {0} {A = " + page_type + "} " + p + " " + q
    # Move each call along the existing path between the two functions.
    page_path = calls.sub("(translation-nat_eq j)", body(page))
    # Apply every chapter path at the same coordinate in the volume expression.
    volume_path = match.sub(lambda m: "(" + path[m[0]] + " i)", body(book))
    term = (proof["name"] + " =\n  let one_page : " + eq + " = λ j.\n  " +
            page_path.replace("\n", "\n  ") + " in\n  λ i.\n" + volume_path)
    uses = {tuple(u) for decl in (page, new, book, revised) for u in decl["uses"]}
    uses.update([(p, home), (q, home), ("translation-nat_eq", "ml.Versions.Index")])
    uses.update((s, home) for s in path.values() if s != "one_page")
    proof["term_uses"] = [list(u) for u in sorted(uses)]
    proof["term"] = term
    return dict(name=proof["lean"], chapter=chapter, chapters=len(names),
                before=digest(original), after=digest(term), signature=digest(proof["sig"]),
                translation_calls=page_path.count("translation-nat_eq"))


def build(drafts, dest, targets=TARGETS):
    dest.mkdir(parents=True, exist_ok=False)
    records = []
    for language, volumes in targets.items():
        for title, chapter in volumes.items():
            module = "Versions." + language + "." + title
            source = drafts / (module + ".jsonl")
            data = source.read_bytes()
            lines = data.splitlines(keepends=True)
            require(json.loads(lines[0])["module"] == module, module + " header")
            rows = [json.loads(line) for line in lines[1:]]
            name = "Bible." + module
            record = repair(rows, name, chapter)
            indices = [i for i, row in enumerate(rows) if row.get("lean") == record["name"]]
            i, = indices
            old = json.loads(lines[i + 1])
            changed = {k for k in old.keys() | rows[i].keys() if old.get(k) != rows[i].get(k)}
            require(changed == {"term", "term_uses"}, module + " unexpected edits")
            lines[i + 1] = (json.dumps(rows[i], ensure_ascii=False, separators=(",", ":"))
                            + "\n").encode()
            out = b"".join(lines)
            (dest / source.name).write_bytes(out)
            record.update(input_sha256=hashlib.sha256(data).hexdigest(),
                          output_sha256=hashlib.sha256(out).hexdigest())
            records.append(record)
    (dest / "volume-paths.json").write_text(
        json.dumps(records, ensure_ascii=False, indent=2) + "\n", encoding="utf-8")
    return records


if __name__ == "__main__":
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("drafts", type=Path, help="Original out/draft")
    parser.add_argument("dest", type=Path, help="New output directory")
    parser.add_argument("--maritime", action="store_true", help="Use the export with Maritime and Psalter")
    args = parser.parse_args()
    targets = MARITIME if args.maritime else TARGETS
    print("Rebuilt", len(build(args.drafts, args.dest, targets)), "proof terms")
