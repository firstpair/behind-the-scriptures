#!/usr/bin/env python3
"""Repeat five incidents with Lean 4.35.0 and the original unpacked snapshots.

Usage: python3 scripts/repairs.py DIRECTORY evidence/snapshots.csv
Write the observations to stdout. No output is written to the input trees.
Only run Lean on trusted inputs. The snapshots are private workshop material.
"""
import argparse
import csv
from hashlib import sha256
import json
import os
from pathlib import Path
import re
import subprocess
import sys
from tempfile import TemporaryDirectory

CASES = [
    ("Magog", "Bible/ApocalypseJudgment.lean", 74, 84),
    ("Hurl", "Canon/Keys.lean", 105, 124),
    ("Lamb", "Bible/TwoSamuelHouse.lean", 134, 135),
    ("Voyages and reed", "Bible/KingsAtSea.lean", 145, 146),
    ("Appaim", "Canon/Keys.lean", 157, 167),
]


def experiments(name, first, next_text, earlier):
    a = first.splitlines(keepends=True)
    b = next_text.splitlines(keepends=True)
    if name == "Magog":
        yield "replace theorem gog", "".join(a[:22]+b[22:28]+a[26:])
    if name in {"Hurl", "Appaim"}:
        old = '«hurl»' if name == "Hurl" else '«appaim»'
        new = '«huri-douay»' if name == "Hurl" else '«appaim»'
        orig, = [x for x in a if x.startswith("def Key."+old+" :")]
        correction, = [x for x in b if x.startswith("def Key."+new+" :")]
        yield "replace one key", first.replace(orig, correction)
    if name == "Lamb":
        line, = [x for x in earlier.splitlines(True) if x.startswith("def richFlock")]
        yield "restore the earlier definition", first.replace("def poorFlock", line+"def poorFlock")
        yield "turn off autoImplicit", "set_option autoImplicit false\n"+first
    if name == "Voyages and reed":
        yield "replace voyage proof only", "".join(a[:33]+b[33:35]+a[37:])
        yield "replace dry branch only", "".join(a[:46]+[b[44]]+a[47:])
        both = "".join(a[:33]+b[33:35]+a[37:46]+[b[44]]+a[47:])
        if both != next_text:
            raise ValueError("Other edits in the same file")
        yield "make both changes", both


def run(args):
    version = subprocess.check_output(["lean", "--version"], text=True).strip()
    if "version 4.35.0," not in version:
        raise ValueError(version)
    with args.starts.open() as starts:
        snapshots = {int(r['start']):r['snapshot'] for r in csv.DictReader(starts)}

    def source(n, path):
        base = args.directory / snapshots[n]
        meta = json.loads((base/"snapshot.json").read_text())
        local = {p:h for p,h in meta["files"].items() if not p.startswith("VerifiedTalmud/")}
        digest = sha256(json.dumps(local, sort_keys=True).encode()).hexdigest()
        if not digest.startswith(snapshots[n]) or meta["bible"] != snapshots[n]:
            raise ValueError(f"Invalid snapshot {n}")
        data = (base/path).read_bytes()
        if sha256(data).hexdigest() != meta["files"][path]:
            raise ValueError(path)
        return data.decode()

    for name, path, before, after in CASES:
        orig, changed = source(before, path), source(after, path)
        baseline = source(before-1, path) if name == "Lamb" else ""
        for n in ([before-1] if baseline else [])+[before, after]:
            variants = [("observed file", source(n, path))]
            if n == before:
                variants.extend(experiments(name, orig, changed, baseline))
            with TemporaryDirectory() as tmp:
                env = dict(os.environ, LEAN_PATH=tmp)
                resolved = {}

                def deps(text):
                    for m in re.findall(r'^import\s+([\w.]+)', text, re.M):
                        if m.split('.')[0] in {"Init", "Lean", "Std"} or m in resolved:
                            continue
                        rel = m.replace(".", "/")+".lean"
                        src = source(n, rel)
                        deps(src)
                        f = Path(tmp, rel)
                        f.parent.mkdir(exist_ok=True, parents=True)
                        f.write_text(src)
                        subprocess.run(["lean", "-j1", "-E", "hasSorry", "-o", rel[:-5]+".olean", rel],
                                       env=env, cwd=tmp, check=True, stdout=sys.stderr)
                        resolved[m] = sha256(src.encode()).hexdigest()
                deps(variants[0][1])
                for label, text in variants:
                    print(n, name, label, file=sys.stderr, flush=True)
                    f = Path(tmp, path)
                    f.parent.mkdir(exist_ok=True, parents=True)
                    f.write_text(text)
                    proc = subprocess.run(["lean", "-j1", "-E", "hasSorry", path], env=env,
                                          cwd=tmp, capture_output=True, text=True)
                    messages = re.findall(r'^'+re.escape(path)+r':(\d+):(\d+): (error(?:\([^)]+\))?): (.*)$',
                                          proc.stdout+proc.stderr, re.M)
                    if proc.returncode not in (0,1) or bool(messages) != bool(proc.returncode):
                        raise RuntimeError((proc.stdout+proc.stderr)[-900:])
                    yield dict(case=name, start=n, file=path, edit=label, imported_modules=len(resolved),
                               imports_sha256=sha256(json.dumps(resolved, sort_keys=True).encode()).hexdigest(),
                               sha256=sha256(text.encode()).hexdigest(), exit=proc.returncode,
                               diagnostics=[dict(line=int(a),column=int(b),kind=k,diagnostic=d)
                                            for a,b,k,d in messages])


if __name__ == "__main__":
    p = argparse.ArgumentParser(description=__doc__)
    p.add_argument("directory", type=Path)
    p.add_argument("starts", type=Path)
    print(json.dumps(list(run(p.parse_args())), ensure_ascii=False, indent=2))
