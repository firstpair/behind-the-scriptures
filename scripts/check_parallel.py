#!/usr/bin/env python3
"""Run upstream check.py with independent processes for the final kernel checks.

All preparation, omission checks, statement extraction and axiom checks remain
with the matched upstream driver. Only the final process scheduling differs.
"""

import json
import os
import sys
from importlib.util import module_from_spec, spec_from_file_location
from pathlib import Path

from kernel_pair import accepted, pair, require


def main():
    if len(sys.argv) < 3 or sys.argv[1].startswith("-"):
        raise SystemExit("Expected WORK ANTT NAME...")
    checker = Path(sys.argv[2]).resolve() / "mathlib/tools/check.py"
    spec = spec_from_file_location("mathlib_check", checker)
    upstream = module_from_spec(spec)
    sys.modules[spec.name] = upstream
    spec.loader.exec_module(upstream)
    recheck = upstream.recheck
    work = Path(sys.argv[1]).resolve()
    require((work / "out/draft").is_dir(), "Missing draft directory")
    # A retry invalidates the prior pair alongside the upstream statements.
    (work / "kernels.json").unlink(missing_ok=True)
    upstream.clear(work / "new-kernel")

    def run(call, folder, labels):
        require(call[:3] == ["antt-core", "--kernel", "both"], "Unexpected upstream checker")
        cache = Path(call[-1])
        require(cache == folder.parent / "cache", "Unexpected proof cache")
        jobs = int(os.environ.get("KERNEL_JOBS", os.environ.get("JOBS", "2")))
        require(1 <= jobs <= 64, "Invalid KERNEL_JOBS")
        results = {}
        serial = os.environ.get("SERIAL_KERNELS_REASON", "").strip()

        def verify(kernel):
            command = list(call)
            command[2] = kernel
            command[command.index("-j") + 1] = str(jobs)
            dest = folder
            names = labels
            if kernel == "new":
                # The proved kernel supplies the full printed listings for the
                # upstream statement and axiom checks. Both check every module.
                require(command.count("--show") == len(labels), "Unexpected selection")
                command = command[: command.index("--show")] + [command[-1]]
                dest = folder.parent / "new-kernel"
                names = []
            result = recheck(command, dest, names)
            code, last, items, found = result
            header = (dest / "axioms.txt").read_text()
            stats = accepted(header, kernel, last, code)
            require(stats["items"] == int(items) and len(found) == len(names), "Incomplete reports")
            results[kernel] = result
            return dict(stats, exit=code, threads=jobs)

        report = pair(cache, verify, parallel=not serial)
        if serial:
            report["serial_reason"] = serial
        (folder.parent / "kernels.json").write_text(json.dumps(report, sort_keys=True, indent=2) + "\n")
        print("Kernel reports", json.dumps(report, sort_keys=True), flush=True)
        return results["proved"]

    upstream.recheck = run
    return upstream.main(sys.argv[1:])


if __name__ == "__main__":
    raise SystemExit(main())
