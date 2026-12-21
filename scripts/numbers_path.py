"""Repair the comparison of word positions on card 97 of Numbers.

Apply to the output of citation_paths.py for the maritime export only.
The right side uses the alternative list of positions. At three uses of the
list (length, first item, last item) carry it along the equality provided
by the translator. The generated statement and the other 291 cards stay
as they were. This reconstruction is specific to one archived draft.
"""
import argparse
import hashlib
import json
from pathlib import Path

SYMBOL = "Talmud-YishmaelAndAkivaOnTheRepeatedQuestion-hits"
HOME = "ml.VerifiedTalmud.YishmaelAndAkivaOnTheRepeatedQuestion"
NAME = "Bible.Citations.citationsNum.nat_eq"
INPUT = "8b9faf2b024c71e8005648682e6e2ae6b934114934f77be75e0ef61e6ef87805"
BEFORE = "f011c37c4f33d57faee79478dd7dfb514ff4c3218dae37e38d74b6f573bc5ebb"
AFTER = "51321e48020e051052940f730783e78fff191e332e4147dcafcb0da19e8f251f"
ADDITIONS = [[SYMBOL + suffix, HOME] for suffix in ("-nat", "-nat_eq")]


def amended(term):
    if not __debug__:
        raise RuntimeError("Use normal Python so all shape checks run")
    assert hashlib.sha256(term.encode()).hexdigest() == BEFORE
    parts = term.split("  cons_row (\n")
    assert len(parts) == 293
    entry = parts[97]
    assert entry.count(SYMBOL) == 5 and SYMBOL + "-nat" not in entry
    assert "shared_yishmael_and_akiva_on_the_repeated_question_words_8" in entry
    end = SYMBOL + "-nat"

    def step(i):
        return "(" + SYMBOL + "-nat_eq " + i + ")"

    def last(positions):
        return "(s461 14 (s3696 (s3697 " + positions + ") 0))"

    changes = [
        (SYMBOL + ").fst", end + ").fst"),
        ("Nat-add-nat s3693 4", "Nat-add-nat (s3692 " + end + " 0) 4"),
        ("Andᵖ s10880 s3698", "Andᵖ s10880 " + last(end)),
        ("x4 " + SYMBOL, "x4 " + step("i3")),
        ("x6 s3693 4", "x6 (s3692 " + step("i4") + " 0) 4"),
        ("Andᵖ x4 s3698", "Andᵖ x4 " + last(step("i2"))),
    ]
    for old, new in changes:
        assert entry.count(old) == 1, old
        entry = entry.replace(old, new)
    parts[97] = entry
    result = "  cons_row (\n".join(parts)
    assert hashlib.sha256(result.encode()).hexdigest() == AFTER
    return result


def digest(file):
    with file.open("rb") as stream:
        return hashlib.file_digest(stream, "sha256").hexdigest()


def build(drafts, dest):
    if not __debug__:
        raise RuntimeError("Use normal Python so all shape checks run")
    filename = "Citations.Directory.jsonl"
    source = drafts / filename
    data = json.loads((drafts / "citation-paths.json").read_text())
    assert data["output_sha256"] == digest(source) == INPUT
    case, = [r for r in data["proofs"] if r["name"] == NAME]
    assert case["after"] == BEFORE
    dest.mkdir(parents=True, exist_ok=False)
    output = dest / filename
    changes = 0
    with source.open("rb") as src, output.open("xb") as out:
        for line in src:
            if line.startswith(b'{"name":"citations_num-nat_eq"'):
                row = json.loads(line)
                assert row["lean"] == NAME and [SYMBOL, HOME] in row["term_uses"]
                assert all(ref not in row["term_uses"] for ref in ADDITIONS)
                row["term"] = amended(row["term"])
                row["term_uses"] = sorted(row["term_uses"] + ADDITIONS)
                line = (json.dumps(row, ensure_ascii=False, separators=(",", ":")) + "\n").encode()
                changes += 1
            out.write(line)
    assert changes == 1
    case["intermediate"] = BEFORE
    case["after"] = AFTER
    data["output_sha256"] = digest(output)
    (dest / "citation-paths.json").write_text(json.dumps(data, indent=2) + "\n")
    return data


if __name__ == "__main__":
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("drafts", type=Path, help="Maritime output of citation_paths.py")
    parser.add_argument("dest", type=Path, help="New output directory")
    args = parser.parse_args()
    print(build(args.drafts, args.dest)["output_sha256"])
