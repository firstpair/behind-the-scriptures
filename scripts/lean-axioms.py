#!/usr/bin/env python3
"""Print the Lean axiom lists for named targets from compiled Lean modules.

Use the matching Lean and LEAN_PATH, or run with lake env. Pass a JSON
object keyed by module, with lists of theorem names. Only import trusted code.
"""
import argparse
import csv
import json
import gzip
from pathlib import Path
import re
import subprocess
import sys


def groups(items, limit):
    group = {}
    for mod, names in sorted(items.items()):
        if group and (len(group) == limit or mod.split(".")[0] != next(iter(group)).split(".")[0]):
            yield group
            group = {}
        group[mod] = names
    if group:
        yield group


def main():
    ap = argparse.ArgumentParser(description=__doc__)
    ap.add_argument('target_map', type=Path, help='A module map or a table ending in .csv.gz')
    ap.add_argument('--key', help='key for a target map inside a larger JSON object')
    ap.add_argument('--include', nargs='+', help='selected top-level module names')
    ap.add_argument('--only', nargs='+', help='selected exact modules')
    ap.add_argument('--exclude', nargs='+', default=[], help='omit these exact modules')
    ap.add_argument('--limit', type=int, default=240, help='modules per process')
    ap.add_argument('--skip', type=Path, help='theorems in a previous result CSV')
    a = ap.parse_args()
    if a.target_map.name.endswith('.csv.gz'):
        mapping = {}
        with gzip.open(a.target_map, 'rt', encoding="utf-8", newline="") as f:
            for r in csv.DictReader(f):
                mapping.setdefault(r["module"], []).append(r["theorem"])
    else:
        data = json.loads(a.target_map.read_text())
        mapping = data[a.key] if a.key else data
    targets = {m:n for m,n in mapping.items() if (not a.include or m.split(".")[0] in a.include)
               and (not a.only or m in a.only) and m not in a.exclude and n}
    if a.skip:
        with a.skip.open(newline="") as f:
            done = {r["theorem"] for r in csv.DictReader(f)}
        targets = {m:[n for n in names if n not in done] for m,names in targets.items()
                   if any(n not in done for n in names)}
    names = [n for ns in targets.values() for n in ns]
    if len(set(names)) != len(names) or not all(re.fullmatch(r"[\w.']+", n) for n in [*targets,*names]):
        raise ValueError("Non-unique name or unsupported spelling")
    pattern = re.compile(r"^'(.+)' (?:does not depend on any axioms|depends on axioms: \[([^\]]*)\])$", re.M)
    version = subprocess.check_output(["lean","--version"],text=True).strip()
    if "version 4.35.0," not in version:
        raise ValueError(version)
    print(version, len(names), file=sys.stderr)
    writer = csv.writer(sys.stdout,lineterminator="\n")
    writer.writerow(["theorem","module","lean_axioms"])
    count = 0
    for group in groups(targets,a.limit):
        wanted = {n:m for m,names in group.items() for n in names}
        code = "".join(f"import {m}\n" for m in group)
        code += "".join(f"#print axioms {n}\n" for n in wanted)
        run = subprocess.run(["lean","-j1","-E","hasSorry","--stdin"],input=code,
                             capture_output=True,text=True)
        found = pattern.findall(run.stdout)
        if run.returncode or len(found) != len(wanted) or {n for n,_ in found} != set(wanted):
            print((run.stderr+run.stdout)[:550],file=sys.stderr)
            raise SystemExit("Lean check failed in group beginning with "+next(iter(group)))
        for n,axioms in sorted(found):
            writer.writerow([n,wanted[n]," ".join(axioms.split()) or "none"])
        sys.stdout.flush()
        count += len(found)
        print(count, next(iter(group)), file=sys.stderr,flush=True)


if __name__ == "__main__":
    main()
