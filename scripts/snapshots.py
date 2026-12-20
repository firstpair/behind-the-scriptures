#!/usr/bin/env python3
"""Repeat the historical Bible comparison if the original input archives are available.

Writes one row per dispatch to stdout. The working archives stay with the editors.
"""
from pathlib import Path
import argparse
import collections
import csv
import hashlib
import json
import re
import sys
import tarfile

root=Path(__file__).resolve().parents[1]
pattern=re.compile(r"^theorem (\w+) (.*?)(?=\n\n|\Z)",re.S|re.M)
def statement(body):
    return body.partition(":= by")[0].partition(":=\n")[0].strip()

def main():
    parser=argparse.ArgumentParser(description=__doc__)
    parser.add_argument("directory",type=Path,help="Directory of snapshot .tar files")
    parser.add_argument("--details",type=Path,help="Write the names with differing proof text")
    parser.add_argument("--states",type=Path,help="Record file changes for the repair experiments")
    args=parser.parse_args()
    snapshots=list(csv.DictReader((root/"evidence/snapshots.csv").open()))
    expected=collections.defaultdict(set)
    for r in csv.DictReader((root/"evidence/register.csv").open()):
        expected[r["start"]].update(r["module"]+"."+n for n in r["extra_theorems"].split())
    history={}
    watched={r["file"] for r in json.loads((root/"evidence/live-run.json").read_text())["diagnostics"]}
    last={}
    states=[]
    rows=[]
    writer=csv.writer(sys.stdout,lineterminator="\n")
    writer.writerow(["start","registered","source","new_names","register_only","same_name_new_statement","same_statement_new_proof"])
    for row in snapshots:
        key=row["snapshot"]
        no=row["start"]
        with tarfile.open(args.directory/(key+".tar")) as t:
            meta=json.load(t.extractfile("snapshot.json"))
            assert key==meta["bible"]
            def read(path):
                b=t.extractfile(path).read()
                assert hashlib.sha256(b).hexdigest()==meta["files"][path]
                return b.decode()
            if args.states:
                for path in sorted(watched):
                    digest=meta["files"].get(path)
                    if digest!=last.get(path):
                        if digest:read(path)
                        states.append([no,path,digest or "absent"])
                        last[path]=digest
            register=json.loads(read("statements.json"))
            known={e["theorem"]:e["proof"] for e in register}
            assert len(register)==len(known)==int(row["registered_arguments"])
            actual={}
            for path,digest in meta["files"].items():
                if not (path.startswith("Bible/") and path.endswith(".lean")):continue
                if (path,digest) not in history:
                    src=read(path)
                    module="Bible."+Path(path).stem
                    found=pattern.findall(src)
                    if found:
                        assert "namespace "+module in src
                    items={module+"."+n:"theorem "+n+" "+body for n,body in found}
                    assert len(items)==len(found)
                    history[path,digest]=items
                actual.update(history[path,digest])
            extra=set(actual)-known.keys()
            assert extra==expected[no],(no,extra^expected[no])
            missing=known.keys()-actual.keys()
            changes=collections.Counter()
            for n in sorted(known.keys() & actual.keys()):
                if known[n]==actual[n]:continue
                kind="proof" if statement(known[n])==statement(actual[n]) else "statement"
                changes[kind]+=1
                rows.append([no,n,kind])
            writer.writerow([no,len(known),len(actual),len(extra),len(missing),changes["statement"],changes["proof"]])
            sys.stdout.flush()
    if args.details:
        with args.details.open("w",newline="") as f:
            w=csv.writer(f,lineterminator="\n")
            w.writerow(["start","name","difference"])
            w.writerows(rows)
    if args.states:
        with args.states.open("w",newline="") as f:
            w=csv.writer(f,lineterminator="\n")
            w.writerow(["start","file","sha256"])
            w.writerows(states)

if __name__=="__main__":
    main()
