"""Make three experimental controls for the Numbers path.

Give this script the isolated Citations/Directory.antt with the revised
proof of citationsNum.nat_eq. Each control reverts one pair of edits to
test the effect on the proof. Outputs are intentionally incomplete.
"""
from pathlib import Path
import argparse
import hashlib

import numbers_path

CASES = ("length", "first", "last")


def controls(revised):
    assert hashlib.sha256(revised.encode()).hexdigest() == numbers_path.AFTER
    pieces = revised.split("  cons_row (\n")
    entry = pieces[97]
    h = numbers_path.SYMBOL
    edits = {
        "length": [(h + "-nat).fst", h + ").fst"),
                   ("x4 (" + h + "-nat_eq i3)", "x4 " + h)],
        "first": [("Nat-add-nat (s3692 " + h + "-nat 0) 4", "Nat-add-nat s3693 4"),
                  ("x6 (s3692 (" + h + "-nat_eq i4) 0) 4", "x6 s3693 4")],
        "last": [("Andᵖ s10880 (s461 14 (s3696 (s3697 " + h + "-nat) 0))", "Andᵖ s10880 s3698"),
                 ("Andᵖ x4 (s461 14 (s3696 (s3697 (" + h + "-nat_eq i2)) 0))", "Andᵖ x4 s3698")],
    }
    def reversion(names):
        trial = pieces.copy()
        for name in names:
            for old, new in edits[name]:
                assert trial[97].count(old) == 1
                trial[97] = trial[97].replace(old, new)
        return "  cons_row (\n".join(trial)

    assert entry.count(h + "-nat_eq") == 3
    assert hashlib.sha256(reversion(CASES).encode()).hexdigest() == numbers_path.BEFORE
    return {k: reversion([k]) for k in CASES}


if __name__ == "__main__":
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("directory", type=Path)
    parser.add_argument("out", type=Path)
    args = parser.parse_args()
    text = args.directory.read_text()
    start = text.index("\ncitations_num-nat_eq =\n") + 1
    end = text.find("\n\n", start)
    if end < 0:
        end = len(text.rstrip("\n"))
    args.out.mkdir(parents=True, exist_ok=False)
    for case, proof in controls(text[start:end]).items():
        (args.out / (case + ".antt")).write_text(text[:start] + proof + text[end:])
