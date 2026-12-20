#!/usr/bin/env python3
"""Reconstruct the two versions of Shevuot 34a:4 and twelve controlled readings."""
import argparse
from hashlib import sha256
from itertools import product
import json
import os
from pathlib import Path
import re
import subprocess as sp
from tempfile import TemporaryDirectory

OLD = "f53aeb500fc6f263dcd17cd7349a8e12e5c30c57"
FIX = "ef221b2da2656592ccf24ae451f710de7b5b98c4"
PIN = "104d875724e467f272a579a858723d1e6e183a18"
MODULE = "ManyOrsWithoutAPriest"
TARGET = f"VerifiedTalmud/{MODULE}.lean"
BEFORE = "3611b33c1065ec7f20cd4d2859035814df4fa7ee5cfb2ea0f51f2d37f9023898"
AFTER = "c0f75642ae0cbbe0485a2bc96855182133dba4c9f0fa3efff49ac70cebd7b46a"
NAMES = ("rava-bar-ulla", "rabbah-bar-ulla")
SPELLINGS = ("רבא", "רבה")
COPIES = ("original", "list", "both")
TOOLCHAIN = "leanprover/lean4:v4.35.0"


def require(condition, why):
    if not condition:
        raise ValueError(why)


def git_file(repo, revision, path):
    return sp.check_output(["git", "show", revision + ":" + path], cwd=repo).decode()


def digest(text):
    return sha256(text.encode()).hexdigest()


def source(repo, revision):
    require(git_file(repo, revision, "lean-toolchain").strip() == TOOLCHAIN, revision)
    text = git_file(repo, revision, TARGET)
    require(digest(text) == (BEFORE if revision == OLD else AFTER), revision)
    return text


def edit(text, copy, definition, claims):
    """Change two occurrences of the name in theorems together, independently of the definition."""
    key = "«" + NAMES[1] + "»"
    require(text.count(key) == 3 and text.count('"רבה"') == 2, "unexpected input")
    head, start, body = text.partition("theorem textualCase")
    require(start and head.count(key) == 1 and body.count(key) == 2, "key locations")
    head = head.replace(key, "«" + NAMES[definition] + "»")
    body = body.replace(key, "«" + NAMES[claims] + "»")
    return head.replace('"רבה"', '"רבא"', COPIES.index(copy)) + start + body


def versions(repo):
    original = source(repo, OLD)
    fixed = source(repo, FIX)
    require(fixed == source(repo, PIN), "change after correction")
    reconstructed = edit(fixed, "original", 0, 0)
    require(reconstructed.replace("import VerifiedTalmud.CatalogAdditions",
                                  "import VerifiedTalmud.Catalog") == original,
            "unexplained difference between printed versions")
    for rev, name in [(OLD, NAMES[0]), (FIX, NAMES[1])]:
        records = json.loads(git_file(repo, rev, f"statements/{MODULE}.json"))
        require(len(records) == 2 and "Rabbah bar Ulla" in records[0]["title"]
                and all(x["people"] == [name] and x["source"] == "Shevuot 34a:4" for x in records),
                "attribution metadata")
    names = {r["id"]: r["he"] for r in json.loads(git_file(repo, PIN, "index/names.json"))}
    require(tuple(names[name] for name in NAMES) == tuple(s + " בר עולא" for s in SPELLINGS),
            "catalogue spellings")
    return fixed


def inputs(repo, revision):
    deps = ["Person", "Catalog"]
    if revision != OLD:
        deps.append("CatalogAdditions")
    return {f"VerifiedTalmud/{n}.lean": git_file(repo, revision, f"VerifiedTalmud/{n}.lean")
            for n in deps}


def build(repo, revision, root):
    env = dict(os.environ, LEAN_PATH=str(root), ELAN_TOOLCHAIN=TOOLCHAIN, LEAN_NUM_THREADS="1")
    lean = ["lean", "-j", "1", "-E", "hasSorry"]
    version = sp.check_output(["lean", "--version"], cwd=root, env=env, text=True)
    require("version 4.35.0," in version, version)
    deps = inputs(repo, revision)
    (root / "VerifiedTalmud").mkdir()
    for path, text in deps.items():
        (root / path).write_text(text, encoding="utf8")
        sp.run(lean + ["-o", str(Path(path).with_suffix(".olean")), path],
               cwd=root, env=env, check=True, stdout=sp.PIPE, timeout=180)

    def run(text):
        (root / TARGET).write_text(text, encoding="utf8")
        result = sp.run(lean + ["--json", TARGET], cwd=root, env=env, capture_output=True,
                        text=True, timeout=90)
        require(result.returncode in (0, 1) and not result.stderr, result.stderr[:400])
        diagnostics = [json.loads(s) for s in result.stdout.splitlines()]
        errors = [{"line": e["pos"]["line"], "diagnostic": e["data"].splitlines()[0]}
                  for e in diagnostics if e["severity"] == "error"]
        require(bool(errors) == bool(result.returncode), result.stdout[:500])
        return dict(sha256=digest(text), exit=result.returncode, errors=sorted(errors, key=lambda e:e["line"]))
    return {p: digest(s) for p, s in deps.items()}, run


def observe(repo):
    fixed = versions(repo)
    history = []
    for rev in (OLD, FIX):
        with TemporaryDirectory() as tmp:
            hashes, run = build(repo, rev, Path(tmp).resolve())
            history.append(dict(revision=rev, imports=hashes, **run(source(repo, rev))))
    trials = []
    with TemporaryDirectory() as tmp:
        hashes, run = build(repo, PIN, Path(tmp).resolve())
        for copy, d, q in product(COPIES, range(2), range(2)):
            trials.append(dict(copy=copy, definition=NAMES[d], claims=NAMES[q],
                               **run(edit(fixed, copy, d, q))))
    return dict(toolchain=TOOLCHAIN, module=MODULE, revision=PIN, history=history,
                imports=hashes, trials=trials)


def check(data, repo=None):
    require((data["toolchain"], data["revision"], data["module"]) == (TOOLCHAIN, PIN, MODULE),
            "experiment version")
    fixed = versions(repo) if repo else None
    require(len(data["history"]) == 2 and len(data["trials"]) == 12, "experiment sizes")
    def compare_deps(item, rev):
        if repo:
            require(item["imports"] == {n: digest(text) for n, text in inputs(repo, rev).items()},
                    "dependencies")
    for item, rev, sha in zip(data["history"], (OLD, FIX), (BEFORE, AFTER)):
        require((item["revision"], item["sha256"], item["exit"], item["errors"]) == (rev, sha, 0, []),
                "historical replay")
        compare_deps(item, rev)
    compare_deps(data, PIN)
    variants = set()
    for case, (copy, d, q) in zip(data["trials"], product(COPIES, range(2), range(2))):
        require((case["copy"], case["definition"], case["claims"]) ==
                (copy, NAMES[d], NAMES[q]), "missing switch setting")
        variants.add(case["sha256"])
        if fixed:
            require(digest(edit(fixed, copy, d, q)) == case["sha256"], "experiment source")
        failed = d != q or copy == "list"
        require(case["exit"] == int(failed), "unexpected decision")
        require([e["line"] for e in case["errors"]] == ([19, 26] if failed else []), "error sites")
        require(all("decide" in e["diagnostic"] for e in case["errors"]), "diagnostic")
    require(len(variants) == 12 and data["trials"][3]["sha256"] == AFTER, "control source")
    print("Checked both historical attributions and all twelve Shevuot trials.")


if __name__ == "__main__":
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("talmud", type=Path, help="Verified Talmud clone with full history")
    parser.add_argument("output", type=Path, help="new JSON file for the observations")
    args = parser.parse_args()
    result = observe(args.talmud.resolve())
    with args.output.open("x", encoding="utf8") as dest:
        json.dump(result, dest, indent=2, ensure_ascii=False)
        dest.write("\n")
    check(result, args.talmud.resolve())
