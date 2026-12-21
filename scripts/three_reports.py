#!/usr/bin/env python3
"""Measure repeated complete lines in three original maritime statement reports."""

import argparse
from collections import Counter
import hashlib
import json
from pathlib import Path
import zipfile

NAMES = ["Bible.Maritime." + name for name in (
    "translated_companion", "quotation_companion", "excerpt_reading")]


def measure(stream):
    h = hashlib.sha256()
    counts = Counter()
    size = 0
    definition = 0
    last = b""
    for line in stream:
        size += len(line)
        h.update(line)
        if line.startswith(b'"ml.Versions.Alignment.Translation-version" '):
            definition += 1
        # Match exact bytes, including the final newline and repeated blank lines.
        counts[(len(line), hashlib.sha256(line).digest())] += 1
        last = line
    if not last.startswith(b"-- it rests on ") or not last.endswith(b"\n"):
        raise ValueError("Incomplete statement report")
    return counts, dict(bytes=size, lines=sum(counts.values()), sha256=h.hexdigest(),
                        translation_version_lines=definition,
                        last_line=last.decode().rstrip("\n"))


def compare(open_report):
    records = {}
    common = None
    for name in NAMES:
        with open_report(name + ".txt") as f:
            lines, record = measure(f)
        records[name] = record
        common = lines if common is None else common & lines
    size = sum(n * count for (n, _), count in common.items())
    for r in records.values():
        r["bytes_outside_intersection"] = r["bytes"] - size
    # Show the residue of the first listing in reading order. Use up each
    # line's allowance at its earliest occurrences, including blank lines.
    remaining = common.copy()
    short = []
    with open_report(NAMES[0] + ".txt") as f:
        for number, line in enumerate(f, 1):
            key = len(line), hashlib.sha256(line).digest()
            if remaining[key]:
                remaining[key] -= 1
            else:
                if len(line) > 4096 or len(short) >= 25:
                    raise ValueError("Unexpected content in the first listing")
                short.append(dict(line=number, text=line.decode()))
    if any(remaining.values()):
        raise ValueError("Changed file")
    return dict(reports=records, shared_lines=sum(common.values()),
                shared_bytes_per_report=size, first_residue=short)


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("source", type=Path, help="statements directory or original batch ZIP")
    path = parser.parse_args().source
    if path.is_dir():
        result = compare(lambda name: (path / name).open("rb"))
    else:
        with zipfile.ZipFile(path) as zf:
            result = compare(lambda name: zf.open("statements/" + name))
    print(json.dumps(result, indent=2))


if __name__ == "__main__":
    main()
