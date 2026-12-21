#!/usr/bin/env python3
"""Observe two existing counts in a temporary copy of the Lean-to-AnTT translator."""
import argparse
import hashlib
import json
import os
from pathlib import Path
import re
import shutil
import subprocess

ROOT = Path(__file__).resolve().parents[1]
SOURCE = "4a8e79dd62091afb7a2e516a3a4c0c0c1b13f1e2cebaa71d84a145019fa6ab83"

# Before the pass that retains selected slots, count them by original owner.
SLOTS = r"""
        for (k, &item) in all.iter().enumerate() {
            let a = first[k] as usize;
            let b = first.get(k+1).copied().unwrap_or(n) as usize;
            let selected = wanted[a..b].iter().filter(|&&x| x).count();
            let left = kept[a..b].iter().filter(|&&x| x).count();
            eprintln!("slots\t{}\t{}\t{}\t{}", level::show_item(item), b-a, selected, left);
        }
"""
# Wrap the existing predicate at the end of the run. Return its original value.
OUTSIDE = r""";
            if !included {
                let kind = match &decl(c).kind {
                    Kind::Axiom => "axiom", Kind::Quot => "quot",
                    Kind::Thm(_) => "theorem", Kind::Opaque(_) => "opaque",
                    Kind::Def(..) => "definition", Kind::Ind(_) => "inductive",
                    Kind::Ctor {..} => "constructor", Kind::Rec(_) => "recursor"
                };
                let module = &env().modules[decl(c).module as usize].name;
                let state = match texts.get(&c) {
                    None => "absent", Some(t) if t.fail.is_some() => "failed",
                    Some(_) => "empty"
                };
                eprintln!("outside\t{}\t{}\t{}\t{}", show(c), module, kind, state);
            }
            included
        }"""


def digest(path):
    return hashlib.sha256(path.read_bytes()).hexdigest()


def instrument(source, work):
    dst = work/"tr"
    for name in ("src","base"):
        shutil.copytree(source/name, dst/name)
    for name in ("Cargo.toml","Cargo.lock"):
        shutil.copyfile(source/name, dst/name)
    p = dst/"src/run.rs"
    assert digest(p) == SOURCE, "Use the Rattle revision identified in the evidence guide"
    text = p.read_text()
    prefix = "let done = written.iter().filter(|&&c| "
    start = text.index(prefix)+len(prefix)
    stop = text.index(").count();", start)
    text = text[:start]+"{ let included = "+text[start:stop]+OUTSIDE+text[stop:]
    pos = text.rindex("        parallel(",0,text.index("let mut s = first[k];"))
    p.write_text(text[:pos]+SLOTS+text[pos:])
    subprocess.run(["cargo","build","--release","--offline","--locked","-j1"],cwd=dst,check=True)
    return dst/"target/release/tr"


def observe(work, names):
    log = (work/"run.log").read_text()
    slots = {}
    missing = []
    for line in log.splitlines():
        if line.startswith("slots\t"):
            _, n, a, b, c = line.split("\t")
            assert n not in slots
            slots[n] = [int(a),int(b),int(c)]
        elif line.startswith("outside\t"):
            _, n, module, kind, state = line.split("\t")
            missing.append(dict(name=n,module=module,kind=kind,state=state,slots=slots.get(n)))
    m = re.search(r"drafts for (\d+) of (\d+) declarations with a source range", log)
    assert m and int(m[2])-int(m[1]) == len(missing)
    assert not (work/"out/fail.tsv").read_bytes()
    drafts = {p.name:digest(p) for p in sorted((work/"out/draft").glob("*.jsonl"))}
    rows = [json.loads(line) for file in drafts for line in (work/"out/draft"/file).read_text().splitlines()]
    by_name = {r.get("lean") for r in rows}
    assert set(names) <= by_name
    assert not by_name.intersection(s["name"] for s in missing)
    entry, = (r for r in rows if r.get("name") == "List" and r.get("lean") == "List")
    assert "List-cons-con" in entry["sig"]
    return dict(counted=int(m[1]), with_range=int(m[2]), targets=len(names),
                outside=sorted(missing,key=lambda x:x["name"]), drafts=drafts,
                list_signature=entry["sig"])


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("translator",type=Path,help="Rattle's antt/mathlib/tools/translate")
    parser.add_argument("dump",type=Path)
    parser.add_argument("overrides",type=Path)
    parser.add_argument("names",type=Path)
    parser.add_argument("output",type=Path,help="New directory")
    args = parser.parse_args()
    work = args.output.resolve()
    work.mkdir()
    binary = instrument(args.translator.resolve(),work)
    names = args.names.read_text().splitlines()
    assert len(names) == len(set(names)) == 116
    with (work/"run.log").open("w") as f:
        subprocess.run([binary,"run",args.dump.resolve(),"out",work/"tr/base",*names],
                       cwd=work,env=dict(os.environ,TR_THREADS="1",TR_OV=str(args.overrides.resolve())),
                       check=True,stdout=f,stderr=subprocess.STDOUT)
    result = observe(work,names)
    (work/"observation.json").write_text(json.dumps(result,indent=2,ensure_ascii=False)+"\n")
    print("Matched",result["targets"],"requested names. Outside the draft count:",len(result["outside"]))


if __name__ == "__main__":
    main()
