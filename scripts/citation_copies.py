#!/usr/bin/env python3
"""Compare four occurrences of the Bible's quotation directory, down to one card."""
import argparse
from collections import Counter
import hashlib
import json
from pathlib import Path
import re
import subprocess


KEY = "src/Citations/Directory.antt"
CASES = ["supplement-Versions.ru.BZec", "supplement-Variants.Search",
         "supplement-Variants.Books.BZep", "supplement-Editions.he.BZep"]
PUBLIC = re.compile(rb"^(?:abbrev )?pub ([^\s:]+)[ \t]*:", re.M)
LONG_LISTS = ("gen", "exo", "lev", "num", "deu", "psa", "isa")


def digest(buf):
    return hashlib.sha256(buf).hexdigest()


def comparisons(buf):
    """Read the seven reconstructed terms, without assuming equal local names."""
    result = {}
    for name in LONG_LISTS:
        symbol = "citations_" + name + "-nat_eq"
        start = buf.index(b"pub " + symbol.encode() + b" :")
        stop = buf.index(b"\n\n", start)
        sig, proof = buf[start:stop].split(b"\n", 1)
        rows = proof.split(b"  cons_row (\n")[1:]
        if not rows or any(t.count(b" one_list)") > 1 for t in rows):
            raise ValueError(f"Unexpected list layout in {symbol}")
        stationary = [i for i,t in enumerate(rows, 1) if b" one_list)" not in t]
        result[symbol] = dict(signature=digest(sig), after=digest(proof), entries=len(rows),
                              stationary=stationary)
        if name != "psa":
            continue
        # Match by the name of the theorem independently of the card number.
        match = b"shared_weapons_in_the_messianic_age_paragraph13_33"
        ((position, card),) = [(i,t) for i,t in enumerate(rows, 1) if match in t]
        prefix = b"Talmud-WeaponsInTheMessianicAge-in_passage"
        persons = [x.decode() for x in re.findall(prefix + rb"-nat\s+(\S+)", card)]
        helpers = sorted(set(map(int, re.findall(rb"citations_psa-nat_eq-aux([0-9]+)", card))))
        refs = sorted({(int(c),int(v)) for c,v in
                       re.findall(rb"book = Book-psa-con;\s*chapter = (\d+); verse = (\d+)", card)})
        result[symbol]["sword"] = dict(position=position, card_sha256=digest(card),
            references=list(map(list, refs)), auxiliaries=helpers, twin_arguments=persons,
            comparisons=card.count(prefix + b"-nat_eq "))
    return result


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
            if len(extra) == 1:
                info["single_addition"], = extra
        pages = {int(n.split("-aux")[-1]) for n in current if n.startswith("citations_lev-nat_eq-aux")}
        if pages != set(range(1, len(pages) + 1)):
            raise ValueError(f"Unexpected Leviticus numbering in {batch}")
        info["leviticus_auxiliaries"] = len(pages)
        helpers = Counter(n.split("-nat_eq-aux")[0] for n in current if "-nat_eq-aux" in n)
        info["helpers_by_name"] = dict(sorted(helpers.items()))
        if batch in CASES[2:]:
            info["comparisons"] = comparisons(buf)
        rows.append(info)
        previous = current
        del buf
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
