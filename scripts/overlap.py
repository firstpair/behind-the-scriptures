#!/usr/bin/env python3
"""Compare a timed two-kernel Bible replay with the published batch ledgers."""
import argparse
import csv
import hashlib
import json
import math
from pathlib import Path
import re

EVIDENCE = Path(__file__).resolve().parents[1] / "evidence"


def require(ok, message):
    if not ok:
        raise ValueError(message)


def records(path):
    rows = {}
    with path.open(encoding="utf-8") as source:
        for line in source:
            row = json.loads(line)
            key = row["batch"]
            require(key not in rows, f"{path} repeats {key}")
            rows[key] = row
    return rows


def check(receipts, times, *, bible=None):
    """Compare by batch name. Concurrent processes can finish in either order."""
    passed, timed = records(receipts), records(times)
    ledger = {}
    for part in ("main", "extra"):
        with (EVIDENCE / f"bible-{part}.csv").open(encoding="utf-8", newline="") as source:
            for row in csv.DictReader(source):
                name = row["batch"]
                require(name not in ledger, f"Duplicated ledger entry for {name}")
                ledger[name] = int(row["targets"]), int(row["items_per_kernel"])
    require(ledger.keys() == passed.keys() == timed.keys(), "Batch names differ")
    overlap = 0.0
    events = []
    for name, (targets, items) in ledger.items():
        r, t = passed[name], timed[name]
        require(r["both"] == "passed" and (r["count"], r["each"]) == (targets, items),
                f"{name} disagrees with the published checks")
        require(re.fullmatch("[0-9a-f]{64}", r["sha256"]) and
                re.fullmatch("[0-9a-f]{64}", t["cache_sha256"]), f"{name} digest")
        if bible:
            manifest = (bible / "AnTT" / "batches" / (name + ".json")).read_bytes()
            require(hashlib.sha256(manifest).hexdigest() == r["sha256"] and
                    r["limit"] == json.loads(manifest).get("task_memory", "8GiB"),
                    f"{name} manifest or task limit")
        pair = t["kernels"]
        require(t["parallel"] is True and set(pair) == {"new", "proved"}, f"{name} kernels")
        workers = t["workers"]
        require(type(workers) is int and workers > 0, f"{name} workers")
        a, b = pair["new"], pair["proved"]
        require(a["items"] == b["items"] == items and a["modules"] == b["modules"] > 0,
                f"{name} kernel counts")
        for k in (a, b):
            start, end = k["start"], k["end"]
            require(math.isfinite(start) and math.isfinite(end) and 0 < start < end,
                    f"{name} kernel times")
            events.extend([(start, workers), (end, -workers)])
        shared = min(a["end"], b["end"]) - max(a["start"], b["start"])
        require(shared > 0, f"{name} kernel intervals did not overlap")
        overlap += shared

    active = peak = 0
    for _, delta in sorted(events):
        active += delta
        peak = max(peak, active)
    return dict(batches=len(ledger), targets=sum(n for n, _ in ledger.values()),
                items_per_kernel=sum(n for _, n in ledger.values()),
                overlap_seconds=round(overlap, 3), peak_workers=peak)


if __name__ == "__main__":
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--receipts", type=Path, default=EVIDENCE / "bible-replay.jsonl")
    parser.add_argument("--times", type=Path, default=EVIDENCE / "bible-replay-times.jsonl")
    parser.add_argument("--bible", type=Path, help="compare with the pinned Verified Bible checkout")
    args = parser.parse_args()
    try:
        print(json.dumps(check(args.receipts, args.times, bible=args.bible), indent=2))
    except (KeyError, OSError, TypeError, ValueError) as exc:
        parser.error(str(exc))
