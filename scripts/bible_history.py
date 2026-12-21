#!/usr/bin/env python3
"""Recount the registers cited in The fish we filed under A without changing checkouts."""
import argparse
from collections import Counter
from datetime import datetime
import json
from pathlib import Path
import re
import subprocess

from crossings import BIBLE, ROOT, read


def stages():
    prose = (ROOT / "book/08a-the-fish.md").read_text()
    rows = re.findall(
        r"^\| (\d\d) at (\d\d:\d\d) \| \[.+?\]\(https://github\.com/firstpair/"
        r"verifiedbible/commit/([0-9a-f]{40})\) \| ([0-9,]+) \| ([0-9,]+) \|$", prose, re.M)
    assert len(rows) == 7 and rows[-1][2] == BIBLE
    return [(day+" "+time, rev, int(n.replace(",", "")), int(v.replace(",", "")))
            for day, time, rev, n, v in rows]


def history(repo):
    def git(*args):
        return subprocess.check_output(["git", "-C", str(repo), *args])

    final = {r for a in read(repo / "statements.json") for r in a["refs"]}
    assert len(final) == 35811
    saved = stages()
    for i, (minute, revision, count, reached) in enumerate(saved):
        stamp = git("show", "-s", "--format=%cI", revision).decode().strip()
        date = datetime.fromisoformat(stamp)
        assert date.strftime("%Y-%m %d %H:%M %z") == "2026-12 "+minute+" -0800", stamp
        entries = json.loads(git("show", revision+":statements.json"))
        refs = {r for entry in entries for r in entry["refs"]}
        assert len(entries) == len({a["theorem"] for a in entries}) == count
        assert len(refs) == reached and len({r.split(".")[0] for r in refs}) == 73
        if i == 2:
            canon = json.loads(git("show", revision+":Canon/manifest.json"))
            assert canon["counts"]["verses"] == 35811 and len(final-refs) == 15027
        if i == 3:
            assert len(final-refs) == 243 and all(r.startswith("Rev.") for r in final-refs)
        if i >= 4:
            assert refs == final
        print(revision[:8], minute, count, reached)
    assert saved[-1][2] - saved[4][2] == 942


def indices(repo):
    """Check episode overlap, the proof at Joppe and the units in the name tables."""
    names = read(repo / "Concordance/manifest.json")["counts"]
    assert [names[k] for k in ("profiles", "shared", "lexicalUses", "excludedLinks")] == [
        7486, 429, 11480, 227]
    canon = read(repo / "Canon/manifest.json")
    counts = canon["counts"]
    assert [counts[k] for k in ("spellingTokens", "spellingLinks", "nameLinks",
                                "topicLinks", "waterVerses")] == [39935, 36864, 82947, 7501, 3790]
    assert len(canon["topics"]) == 73
    keys = read(repo / "directory.json")
    assert Counter(keys.values())["spelling"] == 2613
    assert keys["appaim"] == "person"
    profile = (repo / "Concordance/Names/A.lean").read_text()
    assert '"Group"' in next(s for s in profile.splitlines() if s.startswith('def «appaim»'))
    by_ref = {}
    for path in (repo / "Canon/Books").glob("*.lean"):
        for line in path.read_text().splitlines():
            if " -- " not in line:
                continue
            field, address = re.search(r", \[([^\]]*)\], \[[^\]]*\]⟩,? -- (\w+\.\d+\.\d+)$", line).groups()
            by_ref[address] = set(re.findall("«([^»]+)»", field))
    assert len(by_ref) == 35811
    assert sum("lord" in ns for ns in by_ref.values()) == 9708
    subjects = {(r,k) for r, ns in by_ref.items() for k in ns if k != "lord" and keys[k] != "spelling"}
    assert len(subjects) == 36375 and len({r for r,k in subjects}) == 16937
    assert len(subjects) + counts["spellingLinks"] + 9708 == counts["nameLinks"]
    arguments = read(repo / "statements.json")
    cited = {(r,k) for a in arguments for r in a["refs"] for k in a["direct"]}
    assert subjects <= cited
    joppe = {a["theorem"]: a["direct"] for a in arguments if "Jon.1.3" in a["refs"]}
    assert len(joppe) == 6 and "jonah" in joppe["Bible.ShipNames.destination"]
    assert "jonah" not in joppe["Bible.Fleets.fare"]
    stories = (repo / "Canon/Episodes.lean").read_text()
    refs = Counter(".".join(parts) for parts in re.findall(r"⟨\.«(\w+)», (\d+), (\d+)⟩", stories))
    assert {r:n for r,n in refs.items() if n>1} == {"Act.27.27":2, "Act.27.28":2}
    assert all(f"Act.27.{v}" in refs for v in range(1,45))
    maritime = read(repo / "Maritime/manifest.json")
    c = maritime["counts"]
    assert len(maritime["questions"]) == c["en"]["episodes"] == 90
    assert c["en"]["quotations"] == 47
    assert [sum(d[k] for d in c.values()) for k in
            ("episodes", "selected", "verseLinks", "verses", "directLinks")] == [444, 446, 2605, 2595, 7454]
    assert {k for k,v in c.items() if v["selected"] > v["episodes"]} == {"he", "ru"}
    print("Checked name coverage, Jonah at Joppe, the two soundings and six editions.")


if __name__ == "__main__":
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("bible", type=Path)
    history_repo = parser.parse_args().bible
    history(history_repo)
    indices(history_repo)
