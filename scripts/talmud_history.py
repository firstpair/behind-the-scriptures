#!/usr/bin/env python3
"""Read historical statement files without checking out earlier revisions."""
from argparse import ArgumentParser
from functools import lru_cache
import json
from pathlib import Path
import re
from subprocess import check_output, Popen, PIPE
from tempfile import TemporaryFile
from catalogue import require
from excerpts import readers

RELEASE = "9ff67c7907c670927e0779bbe252638bd9e3b797"
FIRST = "bcda5fcc6095703d2eab724efe2fcaa9a46087f1"
POND = "019d87437e91a6877eff83e8abeb69633d2cc537"


def git(repo, *args):
    return check_output(["git", "-C", str(repo), *args])


def checkpoints(repo):
    stages = git(repo, "log", "--first-parent", "--reverse", "--format=%H %cI",
                 FIRST + "^.." + RELEASE).decode().splitlines()
    last = {s.split()[1][:10]: s for s in stages}
    keep = {stages[0], *last.values(), stages[-3], stages[-2]}
    return [s.split() for s in stages if s in keep]


def files(repo, rev):
    tree = git(repo, "ls-tree", "-r", rev, "--", "statements").decode().splitlines()
    return {path: sha for line in tree
            for sha, path in re.findall(r"^100644 blob (\w+)\tstatements/([^/]+)\.json$", line)}


def statements(repo, ids):
    # Reading the objects by digest lets the same dossier count at several dates.
    with TemporaryFile() as request:
        request.writelines((k + "\n").encode() for k in ids)
        request.seek(0)
        with Popen(["git", "-C", str(repo), "cat-file", "--batch"],
                   stdin=request, stdout=PIPE) as process:
            for oid in ids:
                key, kind, length = process.stdout.readline().decode().split()
                require(key == oid and kind == "blob" and int(length) > 0, oid)
                rows = json.loads(process.stdout.read(int(length)))
                require(process.stdout.read(1) == b"\n", oid)
                yield key, [(r["source"], tuple(r["people"])) for r in rows]
            require(process.wait() == 0, "reading historical dossiers")


def measure(repo):
    p, _ = readers(repo)
    books, _ = p.load_index()
    dates = checkpoints(repo)
    versions = [files(repo, rev) for rev, _ in dates]
    ids = sorted({oid for fileset in versions for oid in fileset.values()})
    contents = dict(statements(repo, ids))

    @lru_cache(None)
    def addresses(source):
        if source.startswith("Mishnah "):
            return ()
        title, spans = p.resolve(books, source)
        return tuple((title, side, n) for side, n in p.paragraphs(spans))

    stages = []
    covered = []
    for (rev, stamp), fileset in zip(dates, versions):
        refs, keys = set(), set()
        total = 0
        for oid in fileset.values():
            for source, people in contents[oid]:
                total += 1
                keys.update(people)
                refs.update(addresses(source))
        covered.append(refs)
        stages.append(dict(commit=rev, timestamp=stamp, results=total, cited=len(refs),
                           people_in_notes=len(keys)))
    before, after = versions[-3:-1]
    require(before.items() <= after.items(), "last round only adds files")
    final = versions[-1]
    require(after.keys() == final.keys(), "file list at 1.0")
    corrections = []
    for name in sorted(after):
        prior, current = contents[after[name]], contents[final[name]]
        require([s for s, _ in prior] == [s for s, _ in current], "sources at 1.0")
        for (source, prev), (_, now) in zip(prior, current):
            if prev != now:
                corrections.append(dict(module=name, source=source, before=list(prev), after=list(now)))
    require(len(corrections) == 1 and corrections[0]["module"] == "RepeatInquiry" and
            corrections[0]["before"][2] == "shemaiah" and
            corrections[0]["after"][2] == "shemaya-the-teacher", "last attribution")
    additions = after.keys() - before.keys()
    previous = covered[-3]
    revisits = {}
    fresh = set()
    for module in additions:
        records = contents[after[module]]
        points = {point for source, _ in records for point in addresses(source)}
        require(points, module)
        if points <= previous:
            revisits[module] = len(records)
        else:
            fresh.update(points - previous)
    target = "Jerusalem Talmud Terumot 8:3:29"
    early = json.loads(git(repo, "show", POND + ":statements/GroundWaterMeasures.json"))
    require([r["source"] for r in early] == [target, target] and
            all(r["people"] == ["rabbi-nehemiyah"] for r in early), "early water measures")
    require(revisits["TheTwoYohanansAtBetSherai"] == 3 and
            all(r[0] == target for r in contents[after["TheTwoYohanansAtBetSherai"]]),
            "names at the pool")
    return dict(stages=stages, water=POND, last_changes=corrections,
                last_round=dict(new_modules=len(additions), new_paragraphs=len(fresh),
                                exclusively_old_addresses=len(revisits),
                                results_on_those_addresses=sum(revisits.values())))


if __name__ == "__main__":
    parser = ArgumentParser(description=__doc__)
    parser.add_argument("repo", type=Path)
    print(json.dumps(measure(parser.parse_args().repo), indent=2))
