"""Read one two-kernel listing from kernel_pair.py --show-both CACHE NAME."""

import argparse
import hashlib
import json
import re
from pathlib import Path

from kernel_pair import accepted, require


def inspect_report(text, symbol):
    log, new, proved = re.split(r"^kernel: (?:new|proved)\n", text, flags=re.M)
    prefix = "Kernel verification "
    require(log.startswith(prefix), "Missing verifier record")
    record = json.loads(log[len(prefix) :])
    require(record["parallel"] and set(record["kernels"]) == {"new", "proved"}, "Incomplete pair")
    a, b = record["kernels"].values()
    require(max(a["start"], b["start"]) < min(a["end"], b["end"]), "No overlap")
    require(a["items"] == b["items"] and a["modules"] == b["modules"], "Different counts")
    require(re.findall(r"^kernel: (\w+)$", text, re.M) == ["new", "proved"], "Unexpected order")
    rows = {}
    for k, report in (("new", new), ("proved", proved)):
        counts = accepted(f"kernel: {k}\n" + report, k, report.strip().splitlines()[-1])
        require(all(record["kernels"][k][key] == v for key, v in counts.items()), k)
        part, native, shown = re.split(
            r"^native extensions enabled: nat; items that took an answer from native code: (\d+)\n",
            report,
            flags=re.M,
        )
        listing, rest, local, axioms = re.split(
            r"^-- it rests on (\d+) other items; items that took an answer from native code: (\d+); axioms: (.*)\npassed\n\Z",
            shown,
            flags=re.M,
        )[:4]
        require('"' + symbol + '" ' in listing, "Unexpected theorem")
        rows[k] = dict(
            batch_native_items=int(native),
            native_items=int(local),
            other_items=int(rest),
            axioms=axioms,
            listing_sha256=hashlib.sha256(listing.encode()).hexdigest(),
        )
    return dict(
        cache_sha256=record["cache_sha256"],
        modules=a["modules"],
        items_per_kernel=a["items"],
        translated=symbol,
        reports=rows,
    )


if __name__ == "__main__":
    p = argparse.ArgumentParser(description=__doc__)
    p.add_argument("file", type=Path)
    p.add_argument("symbol")
    args = p.parse_args()
    print(json.dumps(inspect_report(args.file.read_text(), args.symbol), indent=2))
