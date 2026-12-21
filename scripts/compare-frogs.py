#!/usr/bin/env python3
"""Driver for translate-frogs.sh, using a single compiled Frogs.olean."""
from pathlib import Path
from hashlib import sha256
import json
import re
import struct
import subprocess
import sys

# See the pinned translator's src/lines.rs, RULES, and src/env.rs, Env::read.
REQUIRED = {"Eq.mp", "Eq.mpr", "congrArg", "Eq.refl", "True.intro", "Iff.mp", "Iff.mpr"}
F = "Workshop.frogs"
D = "Workshop.twoDreams"
SCENARIOS = [
    ("alone", [F], [F]),
    ("backwards", [F,"Eq.mpr"], [F]),
    ("forwards", [F,"Eq.mp"], [F]),
    ("dreams", [F,D], [F,D]),
    ("dreams-export-only", [F,D], [F]),
    ("switches", [F,"Workshop.frogsByCases","Workshop.sameReading","Workshop.relief"],
                 [F,"Workshop.frogsByCases","Workshop.sameReading","Workshop.relief"]),
    ("alone-again", [F], [F]),
]


def digest(data):
    return sha256(data).hexdigest()


def symbols(buf):
    if buf[:8] != b"LNDUMP1\0":
        raise ValueError("Expected a Lean dump from the specified Rattle revision")
    offset = 8 * struct.unpack_from("<Q",buf,24)[0]
    count = struct.unpack_from("<I",buf,offset)[0]
    ends = struct.unpack_from(f"<{count}I",buf,offset+4)
    data = buf[offset+4*count+4:]
    return {data[i:j].decode() for i,j in zip([0,*ends],ends)}


def experiment(work, antt, dump, translator):
    tools = antt/"mathlib/tools"
    compiled = digest((work/"Frogs.olean").read_bytes())
    reports = []
    for label, exports, targets in SCENARIOS:
        folder = work/label
        folder.mkdir()
        (folder/"out").mkdir()
        (folder/"names").write_text("".join(n+"\n" for n in exports))
        def run(log,command):
            outfile = folder/(log+".log")
            with outfile.open("wb") as f:
                result = subprocess.run(command, cwd=folder, stdout=f, stderr=subprocess.STDOUT)
            text = outfile.read_text()
            if result.returncode:
                raise RuntimeError(label+" "+log+"\n"+text[-900:])
            return text

        info = run("dump",[dump,"lean.dump","-i","Frogs","-f","names"])
        raw = (folder/"lean.dump").read_bytes()
        missing = sorted(REQUIRED-symbols(raw))
        count = int(re.search(r"(\d+) constants, \d+ nodes",info)[1])
        run("translation",[translator,"run","lean.dump","out",tools/"translate/base",*targets])
        checker = Path(__file__).resolve().with_name("check_parallel.py")
        text = run("check",[sys.executable,checker,folder,antt,*targets])
        ok = re.match(r"PASSED: (\d+) of (\d+) declarations; each kernel checked (\d+) items",
                      text.rstrip().splitlines()[-1])
        if not ok or ok[1]!=ok[2] or (folder/"left-out.tsv").read_bytes().strip():
            raise RuntimeError(label+" failed completeness check")
        for name in targets:
            report = folder/"statements"/(name+".txt")
            if "axioms:" not in report.read_text().splitlines()[-1]:
                raise ValueError(name)
        last = (folder/"statements"/(F+".txt")).read_text().splitlines()[-1]
        m = re.fullmatch(r"-- it rests on (\d+) other items; items that took an answer from native code: (\d+); axioms: (.+)",last)
        src = (folder/"tree/src/Frogs.antt").read_text()
        decl = re.search(r"^pub frogs : .*?(?=\n\n|\Z)",src,re.M|re.S)[0]
        head,body = decl.split("\nfrogs ",1)
        if digest((work/"Frogs.olean").read_bytes()) != compiled:
            raise RuntimeError("The Lean object changed")
        reports.append(dict(run=label,export=exports,targets=targets,constants=count,missing_names=missing,
                            declarations=int(ok[1]),items_per_kernel=int(ok[3]),
                            type_sha256=digest(" ".join(head.split()).encode()),
                            proof_sha256=digest(" ".join(body.split()).encode()),
                            other_items=int(m[1]),native_items=int(m[2]),axioms=m[3]))
        print(label,count,missing,last,flush=True)
    if len({r["type_sha256"] for r in reports})!=1:
        raise ValueError("Different printed AnTT types")
    if (work/"dreams/lean.dump").read_bytes()!=(work/"dreams-export-only/lean.dump").read_bytes():
        raise ValueError("The paired dumps differ")
    (work/"observations.json").write_text(json.dumps(reports,indent=2,ensure_ascii=False)+"\n")


if __name__ == "__main__":
    experiment(*(Path(arg).resolve() for arg in sys.argv[1:]))
