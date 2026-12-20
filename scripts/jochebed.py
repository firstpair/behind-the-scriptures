#!/usr/bin/env python3
"""Cross the filename and the namespace in the historical Bava Batra 120a example."""
import argparse
from itertools import product
import json
import os
from pathlib import Path
import subprocess as sp
from tempfile import TemporaryDirectory
from attribution import digest, git_file, require, TOOLCHAIN

ORIGINAL = "6f36bae89559a9d457c78cfd1a703beacc8bb7f9"
RENAMED = "11b648d003c2165abbe54acfdfe35b022ffdd328"
OLD = "JochebedAtOneHundredThirty"
NEW = "JochebedYouthRestored"
SOURCES = {OLD: "8f7e9570f3e934f64db11cb0e3542ff1f6fa8af6152b372e07123cb8519475b7",
           NEW: "6f1dbcd0ad0c2853283e17ed93a68332e395a0d6e1d91f6ccf4a603ebab633f9"}


def material(repo):
    deps = {}
    texts = {}
    for rev, name in ((ORIGINAL, OLD), (RENAMED, NEW)):
        require(git_file(repo, rev, "lean-toolchain").strip() == TOOLCHAIN, "toolchain")
        text = git_file(repo, rev, "VerifiedTalmud/" + name + ".lean")
        require(digest(text) == SOURCES[name], name)
        texts[name] = text
        for dep in ("Person", "Catalog"):
            path = "VerifiedTalmud/" + dep + ".lean"
            obj = git_file(repo, rev, path)
            require(deps.setdefault(path, obj) == obj, "imports changed")
    require(texts[OLD].count(OLD) == 2 and texts[OLD].replace(OLD, NEW) == texts[NEW],
            "the two namespace lines account for the entire edit")
    return deps, texts


def observe(repo):
    deps, texts = material(repo)
    rows = []
    with TemporaryDirectory() as tmp:
        root = Path(tmp).resolve()
        (root / "VerifiedTalmud").mkdir()
        env = dict(os.environ, LEAN_PATH=str(root), ELAN_TOOLCHAIN=TOOLCHAIN, LEAN_NUM_THREADS="1")
        version = sp.check_output(["lean", "--version"], env=env, cwd=root, text=True).strip()
        require("version 4.35.0," in version, version)

        def compile_source(path, text):
            (root / path).write_text(text, encoding="utf8")
            sp.run(["lean", "-j", "1", "-E", "hasSorry", "-o",
                    str(Path(path).with_suffix(".olean")), path],
                   check=True, cwd=root, env=env, stdout=sp.PIPE, timeout=180)

        for path, text in deps.items():
            compile_source(path, text)
        for file, namespace in product([OLD, NEW], repeat=2):
            path = "VerifiedTalmud/" + file + ".lean"
            compile_source(path, texts[namespace])
            module = "VerifiedTalmud." + file
            result = sp.run(["leanchecker", "--fresh", "--verbose", module],
                            cwd=root, env=env, capture_output=True, text=True, timeout=1800)
            require(result.stdout.strip() == "replaying " + module + " with --fresh",
                    result.stdout[:160])
            rows.append(dict(file=file, namespace=namespace, sha256=digest(texts[namespace]),
                             build=0, replay=result.returncode, diagnostic=result.stderr.splitlines()[:3]))
            (root / Path(path).with_suffix(".olean")).unlink()
            (root / path).unlink()
    return dict(earlier=ORIGINAL, later=RENAMED, lean=version,
                imports={k: digest(v) for k, v in deps.items()}, trials=rows)


def check(data, repo=None):
    require(data["earlier"] == ORIGINAL and data["later"] == RENAMED, "Jochebed revisions")
    require("version 4.35.0," in data["lean"] and len(data["trials"]) == 4, "replay settings")
    if repo:
        deps, texts = material(repo)
        require(data["imports"] == {k: digest(v) for k, v in deps.items()}, "Jochebed imports")
    for row, (file, ns) in zip(data["trials"], product([OLD, NEW], repeat=2)):
        require((row["file"], row["namespace"], row["sha256"]) == (file, ns, SOURCES[ns]),
                "trial input")
        require(row["build"] == 0 and row["replay"] == int(ns == OLD), "recorded replay")
        expected = [f"uncaught exception: while replaying declaration 'Talmud.{OLD}.consequence':",
                    "(kernel) application type mismatch", "  id (Eq.refl Bool.true)"]
        require(row["diagnostic"] == (expected if ns == OLD else []), "kernel diagnostic")
    print("Checked the four file and namespace combinations for Jochebed.")


if __name__ == "__main__":
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("talmud", type=Path)
    parser.add_argument("output", type=Path)
    args = parser.parse_args()
    data = observe(args.talmud.resolve())
    with args.output.open("x", encoding="utf8") as out:
        json.dump(data, out, ensure_ascii=False, indent=2)
        out.write("\n")
    check(data, args.talmud.resolve())
