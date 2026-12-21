"""Rebuild seven equality proofs for long citation lists, retaining their types.

Specific to the two exports in the book. The generated proof compares a head
and then separately compares the entire remaining list at every step. Read
those steps backwards to recover the heads. Reuse each existing comparison
at one coordinate and put each local definition near its use. A definition
used by at least eight entries stays outside the list. That threshold is an
engineering choice. Only subsequent kernel checks can certify the result.
"""
import argparse
import collections
import hashlib
import json
from pathlib import Path
import re

COUNTS = {"gen":247, "exo":309, "lev":544, "num":292, "deu":441, "psa":287, "isa":192}


def flatten(proof, how_many):
    if not __debug__:
        raise RuntimeError("Use normal Python so all shape checks run")
    # The List constructor and its type in this version of the printer.
    assert "let s1 = List {0} Citation in" in proof
    assert "let s2 = List-cons {0} {α = Citation} in" in proof
    anchor = "  let a : ◌≡◌ {0} {A = s1}"
    cut = proof.rindex(anchor)
    assert "one_list" not in proof
    t = " ".join(proof[cut:].split())
    start = t.index(" = λ i. ") + len(" = λ i. ")
    prefixes = list(re.finditer(r"let (x\d+) : s1 = \(let (a\d+) : ◌≡◌ \{0\} \{A = s1\} .*? = λ (i\d+)\. ",t))
    assert len(prefixes) == how_many-1,(how_many,len(prefixes))
    lasts = list(re.finditer(r"s2 ([sx]\d*) List-nil-con in "+prefixes[-1][2]+r"\) ", t))
    assert len(lasts) == 1
    chunks = [t[i:j].strip() for i,j in zip([start]+[m.end() for m in prefixes],
                                           [m.start() for m in prefixes]+[lasts[0].start()])]
    pos=lasts[0].start()
    # Read the returns from the nested proof of the successive tails.
    heads=[None]*how_many
    for k in reversed(range(how_many)):
        rest = prefixes[k][1] if k<how_many-1 else "List-nil-con"
        a = prefixes[k-1][2] if k else "a"
        back = (" "+(prefixes[k-1][3] if k else "i")+" in ") if k<how_many-1 else ""
        match = re.match(back+r"s2 ([sx]\d*) "+rest+" in "+a+(r"\)" if k else "$"),t[pos:])
        assert match, (k,rest,a,back,t[pos:pos+89])
        heads[k]=match[1]
        pos+=match.end()
    assert pos==len(t)
    points=[]
    for k,(x,entry) in enumerate(zip(heads,chunks)):
        # Already a shared term on both sides of the equality.
        if x.startswith("s"):
            assert not entry,(k,entry[:64])
            points.append(x)
            continue
        axis=prefixes[k-1][3] if k else "i"
        m=re.fullmatch(r"let "+x+r" : Citation = (\(let .*\)) "+axis+" in",entry)
        assert m,(k,x,axis,entry[:130],entry[-130:])
        arg=m[1]
        assert not re.search(r"\b"+axis+r"\b",arg)
        points.append("("+arg+" one_list)")
    pre, slots=bindings(proof[:cut])
    needed=closures(slots,points)
    # Factor common expressions out of the individual comparisons.
    freq=collections.Counter(x for chunk in needed for x in chunk)
    common={k for k,v in freq.items() if v>=8}
    # A shared binding's dependencies are included wherever that binding is needed.
    order={k:i for i,k in enumerate(slots)}
    def prefix(chunk):
        return "\n  ".join(slots[k] for k in sorted(chunk,key=order.get))
    pieces=[pre, "  ", prefix(common), "\n  let cons_row = List-cons {0} {α = Citation} in\n  λ one_list.\n"]
    for k,(point,local) in enumerate(zip(points,needed)):
        pieces.extend(["  cons_row (\n  ",prefix(local-common),"\n  ",point,")",
                       " (\n" if k<how_many-1 else " List-nil-con"])
    pieces.append(")"*(len(points)-1))
    return "".join(pieces)

TOKEN = re.compile(r"(?<![\w-])(let|in)(?![\w-])")
SLOT = re.compile(r"(?<![\w-])s\d+(?![\w-])")


def bindings(raw):
    """Split the outer sequence of lets without splitting a nested proof."""
    first = raw.index("  let s1 ")
    pre = raw[:first]
    previous = first
    depth = 0
    mapping = {}
    for m in TOKEN.finditer(raw, first):
        depth += 1 if m[0]=="let" else -1
        if depth < 0: raise AssertionError(str(m.start()))
        if depth==0:
            expr=raw[previous:m.end()].strip()
            b=re.match(r"let (s\d+) ",expr)
            assert b,expr[:76]
            slot=b[1]
            assert slot not in mapping,slot
            mapping[slot]=expr
            previous=m.end()
    assert depth==0 and not raw[previous:].strip(),(depth,raw[previous:previous+100])
    return pre,mapping


def closures(ss,points):
    """Follow references to earlier definitions in the printer’s order."""
    slots=set(ss)
    links = {k:set(SLOT.findall(v)).intersection(slots)-{k} for k,v in ss.items()}
    forward = set()
    for k,v in links.items():
        v.intersection_update(forward)
        forward.add(k)
    def deps(p):
        all_names=set()
        stack=set(SLOT.findall(p))&ss.keys()
        while stack:
            t=stack.pop()
            if t not in all_names:
                all_names.add(t)
                stack.update(links[t]-all_names)
        return all_names
    return [deps(p) for p in points]


def sha(data):
    return hashlib.sha256(data).hexdigest()


def build(drafts, dest):
    """Emit one new file. All other JSONL records remain byte-identical."""
    source = drafts / "Citations.Directory.jsonl"
    dest.mkdir(parents=True, exist_ok=False)
    target = dest / source.name
    records = []
    with source.open("rb") as src, target.open("xb") as out:
        for line in src:
            match = re.match(rb'^\{"name":"citations_([a-z]+)-nat_eq"', line[:110])
            if not match or (key := match[1].decode()) not in COUNTS:
                out.write(line)
                continue
            row = json.loads(line)
            name = "Bible.Citations.citations" + key.title() + ".nat_eq"
            assert row["lean"] == name and row["kind"] == "thm"
            old = row["term"]
            new = flatten(old, COUNTS[key])
            assert new.count("  cons_row (\n") == COUNTS[key]
            assert new.startswith(row["name"] + " =")
            row["term"] = new
            out.write((json.dumps(row, ensure_ascii=False, separators=(",", ":")) + "\n").encode())
            records.append(dict(name=name, symbol=row["name"], entries=COUNTS[key],
                                moving=new.count(" one_list)"), before=sha(old.encode()),
                                after=sha(new.encode()), signature=sha(row["sig"].encode())))
    assert len(records) == len(COUNTS)
    assert {r["entries"] for r in records} == set(COUNTS.values())
    with source.open("rb") as src, target.open("rb") as out:
        result = dict(input_sha256=hashlib.file_digest(src, "sha256").hexdigest(),
                      output_sha256=hashlib.file_digest(out, "sha256").hexdigest(),
                      proofs=records)
    (dest / "citation-paths.json").write_text(json.dumps(result, indent=2) + "\n")
    return result


if __name__ == "__main__":
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("drafts", type=Path, help="Original out/draft")
    parser.add_argument("dest", type=Path, help="New output directory")
    args = parser.parse_args()
    print("Rebuilt", len(build(args.drafts, args.dest)["proofs"]), "proof terms")
