#!/usr/bin/env python3
"""Rebuild the path from Martini's Psalm 21 to the Bible reader in private copies."""
import argparse
import hashlib
import json
import os
from pathlib import Path
import re
import subprocess
import sys
import tempfile

MODULES = ["Versions/it/BPsa", "Versions/Tables/BPsa", "Versions/Library", "Versions"]
WITNESSES = ["6fe8d087928c4e404edc08e3905358a366209a324ac0f9ade43f15cfd3f2fc0d",
             "fa52a7122072eee16b935e741a1d53001a0d2b38f1bc187bc73e63d9dd148059",
             "9d745afaece33f698e8b6ab2581f197feeac76211a93b34f67aa9d1de8a991b4",
             "81e8534c1128fb352ebe29fa28427570b9ad13cd596c9e06cd4a67f88b1c2cb7"]
CELL = '  some (translation "Salvami dalla gola del Leone, e dalle corna degli unicorni la mia miseria." [(21,22)]),'
REV = "47c31b014bdcd31ff7e5e8c7efe84ee8a9f590a5"

def digest(s):
    return hashlib.sha256(s.encode()).hexdigest()


def copy_objects(objects, work):
    # Reuse only unchanged imports. An empty private path is reserved for
    # each of the four modules under test. Never write into the input tree.
    for src in objects.rglob("*.olean"):
        rel = src.relative_to(objects)
        if rel.with_suffix("").as_posix() not in MODULES:
            dest = work/rel
            dest.parent.mkdir(exist_ok=True,parents=True)
            dest.symlink_to(src)


def run(work, label, output=False):
    print("Checking",label,file=sys.stderr,flush=True)
    args = ["lean","-j1","-E","hasSorry"]
    if output:
        args+=["-o",label+".olean"]
    result = subprocess.run(args+[label+".lean"],cwd=work,text=True,
        env=dict(os.environ,LEAN_PATH=os.pathsep.join(filter(None,[str(work),os.getenv("LEAN_PATH")]))),
        stdout=subprocess.PIPE,stderr=subprocess.STDOUT)
    errors = [s for s in result.stdout.splitlines() if re.search(r"\d+:\d+: error",s)]
    if result.returncode:
        print(result.stdout[:700],file=sys.stderr,flush=True)
    if result.returncode not in (0,1) or (result.returncode and not errors):
        raise RuntimeError(f"Unexpected Lean exit {result.returncode} in {label}")
    row = dict(module=label.replace("/","."),exit=result.returncode,errors=errors)
    if errors:
        row["diagnostic"] = result.stdout.strip()
    return row


def test(originals, objects, label, word, link):
    line = CELL.replace("Leone,",word+",").replace("(21,22)",f"(21,{link})")
    text = line.split('"')[1]
    src = originals[0].replace(CELL,line)
    row = dict(trial=label, word=word, douay=[21,link], sha256=digest(src), checks=[])
    with tempfile.TemporaryDirectory(prefix="martini-") as tmp:
        work=Path(tmp)
        copy_objects(objects, work)
        for module, code in zip(MODULES,[src]+originals[1:]):
            path=work/(module+".lean")
            path.parent.mkdir(parents=True,exist_ok=True)
            path.write_text(code)
            check=run(work,module,True)
            row["checks"].append(check)
            if check["exit"]: break
            if module == MODULES[0]:
                probe = f"""import Versions.it.BPsa
open Bible.Versions.it.BPsa
example : ((chapter21[20]?).join.map (fun l => (l.wording.opening, l.parallels))) =
    some ("{text}", [(21,{link})]) := by rfl
"""
                (work/"Cell.lean").write_text(probe)
                row["cell"]=run(work,"Cell")
                assert row["cell"]["exit"]==0
        if not check["exit"]:
            probe = f"""import Versions
set_option maxRecDepth 32768
set_option maxHeartbeats 64000000
open Bible.Versions
example : ((Bible.Editions.find reader.texts .it ⟨.Psa,21,21⟩).map
    (fun l => (l.wording.opening, l.parallels))) =
    some ("{text}", [(21,{link})]) := by rfl
#check Bible.Versions.translation_reading
"""
            (work/"ReadBack.lean").write_text(probe)
            row["reading"]=run(work,"ReadBack")
            assert row["reading"]["exit"]==0
    print(json.dumps(row,ensure_ascii=False),file=sys.stderr,flush=True)
    return row


def main():
    parser=argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--bible",type=Path,required=True)
    parser.add_argument("--objects",type=Path,required=True)
    options=parser.parse_args()
    version=subprocess.check_output(["lean","--version"],text=True).strip()
    assert "version 4.35.0," in version,version
    originals=[(options.bible/(name+".lean")).read_text() for name in MODULES]
    assert list(map(digest,originals)) == WITNESSES
    assert originals[0].count(CELL)==1 and originals[0].splitlines()[359]==CELL
    objects=options.objects.resolve()
    assert (objects/"Versions/Alignment.olean").exists()
    data=dict(bible=REV,lean=version,inputs=dict(zip(MODULES,WITNESSES)),trials=[])
    for label,word,link in [("edition","Leone",22),("word","cane",22),("link","Leone",21)]:
        data["trials"].append(test(originals,objects,label,word,link))
    for row in data["trials"]:
        assert [c["module"] for c in row["checks"]] == [m.replace("/",".") for m in MODULES]
        assert [c["exit"] for c in row["checks"]] == [0,0,0,int(row["trial"] == "link")]
    assert "verifiedPlaces reader Book.Psa = true" in data["trials"][-1]["checks"][-1]["diagnostic"]
    print(json.dumps(data,indent=2,ensure_ascii=False))

if __name__ == "__main__":
    main()
