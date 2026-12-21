#!/usr/bin/env python3
"""Compare one AnTT source path in the Bible's three different uses of Citations."""
import argparse
from collections import Counter
import hashlib
import json
from pathlib import Path
import re
import subprocess


KEY = "src/Citations/Directory.antt"
CASES = ["supplement-Versions.ru.BZec", "supplement-Variants.Search",
         "supplement-Variants.Books.BZep"]
PUBLIC = re.compile(rb"^(?:abbrev )?pub ([^\s:]+)[ \t]*:", re.M)


def digest(buf):
    return hashlib.sha256(buf).hexdigest()


def inventory(read):
    rows = []
    previous = None
    for batch in CASES:
        archive, sha, buf = read(batch)
        if digest(buf) != sha:
            raise ValueError(f"Source mismatch in {batch}")
        names = [n.decode() for n in PUBLIC.findall(buf)]
        current = set(names)
        if len(names) != len(current):
            raise ValueError(f"Repeated public name in {batch}")
        info = dict(batch=batch, archive_sha256=archive, sha256=sha, bytes=len(buf),
                    names=len(current), names_sha256=digest(("\n".join(sorted(current)) + "\n").encode()))
        if previous is not None:
            extra = current - previous
            kinds = Counter("auxiliary" if "-nat_eq-aux" in s else
                            "equation" if s.endswith("-nat_eq") else
                            "twin" if s.endswith("-nat") else s for s in extra)
            info["new_names"] = dict(sorted(kinds.items()))
            info["lost_names"] = sorted(previous - current)
        pages = {int(n.split("-aux")[-1]) for n in current if n.startswith("citations_lev-nat_eq-aux")}
        if pages != set(range(1, len(pages) + 1)):
            raise ValueError(f"Unexpected Leviticus numbering in {batch}")
        info["leviticus_auxiliaries"] = len(pages)
        helpers = Counter(n.split("-nat_eq-aux")[0] for n in current if "-nat_eq-aux" in n)
        info["helpers_by_name"] = dict(sorted(helpers.items()))
        rows.append(info)
        previous = current
    return dict(path=KEY, copies=rows)


def from_release(folder):
    root = Path(folder)
    packs = json.loads((root / "packs.json").read_text())

    def read(batch):
        manifest = json.loads((root / "batches" / (batch + ".json")).read_text())
        loc, sha = manifest["files"][KEY]
        pack, start, size = packs.get(loc, (loc,None,None))
        path = (root / pack).resolve()
        if not path.is_relative_to(root.resolve()):
            raise ValueError(pack)
        if loc in packs:
            buf = subprocess.check_output(["zstd", "-qdc", path])[start:start+size]
        else:
            buf = path.read_bytes()
        return manifest["archive_sha256"], sha, buf

    return inventory(read)


if __name__ == "__main__":
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("folder", type=Path, help="Verified Bible AnTT directory")
    args = parser.parse_args()
    print(json.dumps(from_release(args.folder), indent=2))
