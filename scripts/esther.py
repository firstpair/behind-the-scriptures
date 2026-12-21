#!/usr/bin/env python3
"""Replay five claims with three different edits in disposable copies of the sources."""
import argparse
from hashlib import sha256
import json
import os
from pathlib import Path
import re
import subprocess
import sys

MODULE = "EstherInTheHouseOfIdols"
EXPECTED = {
    "Quotations": "28f21dc097634c5020ee31e72e388df882e5c48d8edb619f954094e690fbd689",
    "Person": "51690d265fbd9b14118d3ba03f5bad7ec2d94b1dd163cd22a39f65a2f5902e3c",
    "Catalog": "5a1fa0ad882d769cc9c2b35e759947b1574110e5df00c05d0a6baf4c49e179ff",
    MODULE: "49cb4aba0359f9a6b5d035d75229277cc198c1334ca3715d96f87d981f9df1da",
}
TURN = """
theorem Workshop.turn :
    (Talmud.EstherInTheHouseOfIdols.paragraph8.drop 15).take 3 =
      ["חזרה", "וקראתו", "אריה"] := by
  decide
"""
EDIT_TURN = ('"וקראתו", "אריה"', '"וקראתו", "כלב"')
EDITS = [
    ("original", "", ""),
    ("comment", "called Haman a dog", "called Ahasuerus a dog"),
    ("narrative", *EDIT_TURN),
    ("quotation", '"מפי", "אריה"', '"מפי", "כלב"'),
    ("with_turn", "", ""),
    ("changed_turn", *EDIT_TURN),
]

def digest(data):
    return sha256(data).hexdigest()

def sources(bible, talmud):
    data = {}
    for name, want in EXPECTED.items():
        directory = bible if name == "Quotations" else talmud/"VerifiedTalmud"
        raw = (directory/(name+".lean")).read_bytes()
        if digest(raw) != want:
            raise ValueError(f"Wrong source revision for {name}")
        data[name] = raw.decode()
    q = data["Quotations"].splitlines()
    # Keep the original module name and its three complete definitions and theorems.
    data["Quotations"] = "\n".join(["import VerifiedTalmud."+MODULE, *q[2503:2505],
                                    "", *q[26352:26375], "", "end Bible.Quotations", ""])
    return data

def trial(work, data, tools, bridge, label, before, after):
    d = work/label
    sub = d/"VerifiedTalmud"
    sub.mkdir(parents=True)
    src = data[MODULE]
    if before:
        if src.count(before) != 1:
            raise ValueError(before)
        src = src.replace(before, after)
    env = dict(os.environ, LEAN_PATH=str(d), TR_THREADS="1", JOBS="1",
               PATH=str(tools.parent.parent/"target/release")+os.pathsep+os.environ["PATH"],
               LEAN_SYSROOT=subprocess.check_output(["lean","--print-prefix"], text=True).strip(),
               LEAN_STACK_SIZE_KB="200000", TR_OV=str(bridge/"overrides.dump"),
               STEPS="500000000", TASK_MEMORY="4GiB")
    def run(log, *args, reject=False):
        r = subprocess.run(args, env=env, cwd=d, text=True, stdout=subprocess.PIPE,
                           stderr=subprocess.STDOUT)
        (d/(log+".log")).write_text(r.stdout)
        if r.returncode != int(reject):
            raise RuntimeError(label+" "+log+"\n"+r.stdout[-1200:])
        return r.stdout
    extra = label in {"with_turn","changed_turn"}
    record = dict(trial=label, source_sha256=digest(src.encode()), extra_test=extra)
    for name in ["Person", "Catalog", MODULE, "Quotations"]:
        file = (d if name=="Quotations" else sub)/(name+".lean")
        text = src if name==MODULE else data[name]
        file.write_text(text + (TURN if extra and name=="Quotations" else ""))
        path = file.relative_to(d)
        reject = name=="Quotations" and label in {"quotation","changed_turn"}
        msg = run(name,"lean","-j1","-E","hasSorry","-o",path.with_suffix(".olean"),path,
                  reject=reject)
        record[name+"_accepted"] = not reject
        if reject:
            errors = re.findall(r"Quotations\.lean:(\d+):\d+: error: (.*)", msg)
            if not errors or (label=="quotation" and
                    (len(errors)!=2 or "verse_Psa_22_22" not in msg or
                     any("mismatch" not in s for _,s in errors))):
                raise ValueError(msg)
            if label=="changed_turn" and (len(errors)!=1 or "decide" not in msg or "false" not in msg):
                raise ValueError(msg)
            record["diagnostics"] = [s for _,s in errors]
            record["lean_message"] = msg.strip()
            return record
    names = ["Talmud."+MODULE+"."+n for n in ["textualCase", "consequence"]]
    names.extend("Bible.Quotations."+n for n in re.findall("^theorem (\\w+) ",data["Quotations"],re.M))
    if len(names)!=5:
        raise ValueError(names)
    if extra:
        names.append("Workshop.turn")
    (d/"names").write_text("\n".join(names)+"\n")
    (d/"out").mkdir()
    dump, translator = bridge/"bin/lean-dump", bridge/"bin/lean-to-antt"
    if not dump.exists():
        dump, translator = bridge/"lean-dump", bridge/"target/release/tr"
    run("export",dump,"lean.dump","-i","Quotations","-f","names")
    record["export_sha256"] = digest((d/"lean.dump").read_bytes())
    run("translate",translator,"run","lean.dump","out",tools/"translate/base",*names)
    checker = Path(__file__).resolve().with_name("check_parallel.py")
    out = run("check", sys.executable,checker,d,tools.parent.parent,*names)
    ok = re.match(r"PASSED: (\d+) of (\d+) declarations; each kernel checked (\d+) items",
                  out.rstrip().splitlines()[-1])
    if not ok or ok[1]!=ok[2] or (d/"left-out.tsv").read_bytes().strip():
        raise ValueError(label+" incomplete translation")
    record.update(declarations=int(ok[1]),items_per_kernel=int(ok[3]))
    record["report_sha256"] = {n:digest((d/"statements"/(n+".txt")).read_bytes()) for n in names}
    return record

def main():
    p = argparse.ArgumentParser(description=__doc__)
    for arg in ("bible", "imported_talmud", "new_directory"):
        p.add_argument(arg, type=Path)
    args = p.parse_args()
    data = sources(args.bible, args.imported_talmud)
    work = args.new_directory.resolve()
    work.mkdir()
    tools = Path(os.environ["ANTT"]).resolve()/"mathlib/tools"
    bridge = Path(os.environ["BRIDGE_DIR"]).resolve()
    if "version 4.35.0," not in subprocess.check_output(["lean","--version"],text=True):
        raise ValueError("Use Lean 4.35.0.")
    trials = []
    for edit in EDITS:
        row = trial(work, data, tools, bridge, *edit)
        trials.append(row)
        print(row["trial"], row.get("items_per_kernel", row.get("diagnostics")), flush=True)
    for path in ["lean.dump", *["statements/"+n+".txt" for n in trials[0]["report_sha256"]]]:
        if (work/"original"/path).read_bytes() != (work/"comment"/path).read_bytes():
            raise ValueError("Different output after editing the commentary at "+path)
    (work/"observations.json").write_text(json.dumps(trials,indent=2,ensure_ascii=False)+"\n")

if __name__ == "__main__":
    main()
