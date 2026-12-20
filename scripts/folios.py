"""Compare address counts, reading two pinned sources as data. No Lean execution."""
from hashlib import sha256
import json
import re
import subprocess as sp

TALMUD = "104d875724e467f272a579a858723d1e6e183a18"
ACEITUNO = "0de9d47a1ff420f051ff4a0fbb1666dbf3eb0d9d"


def read(repo, rev, path):
    return sp.check_output(["git", "show", rev + ":" + path], cwd=repo).decode()


def measure(pages):
    rows = [[title, side, count] for title, sections in pages.items()
            for side, count in sections.items() if count]
    rows.sort()
    data = json.dumps(rows, ensure_ascii=False, separators=(",", ":")).encode()
    return dict(tractates=len(pages), sides=len(rows), paragraphs=sum(r[2] for r in rows),
                ordered_rows_sha256=sha256(data).hexdigest())


def cases(repo, other=None):
    books = json.loads(read(repo, TALMUD, "index/corpus.json"))
    here = {r["title"]:r["sections"] for r in books if r["tradition"] == "Bavli"}
    sample = {k: here["Nazir"].get(k, 0) for k in ("33a", "33b", "34a")}
    data = dict(verified_talmud=TALMUD, lean_talmud=ACEITUNO, nazir=sample, bavli=measure(here))
    if other is not None:
        there = {}
        for title, sides in here.items():
            stem = title.replace(" ", "")
            path = f"Talmud/Bavli/{stem}.lean"
            text = read(other, ACEITUNO, path)
            literal, = re.findall(r"amudSegCounts := (\[[\d, ]+\])", text)
            counts = json.loads(literal)
            if not all(type(n) is int and n >= 0 for n in counts):
                raise ValueError(path)
            there[title] = {str(i//2+1) + "ab"[i%2]:n for i,n in enumerate(counts) if n}
            if there[title] != sides:
                raise ValueError(f"Different paragraph counts on {title}")
        if measure(there) != data["bavli"]:
            raise ValueError("Address comparison")
    return data


def check(data, repo=None, other=None):
    if not (data["verified_talmud"] == TALMUD and data["lean_talmud"] == ACEITUNO
            and data["nazir"] == {"33a":2,"33b":0,"34a":10}
            and [data["bavli"][k] for k in ("tractates","sides","paragraphs")] == [37,5349,81793]):
        raise ValueError("Recorded counts for the two editions")
    if repo is not None and cases(repo, other) != data:
        raise ValueError("Recorded address rows differ")
    if other is not None:
        print("Matched all 5,349 nonempty Bavli sides to Bernard Aceituno’s Lean count arrays.")
