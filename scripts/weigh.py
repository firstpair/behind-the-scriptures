#!/usr/bin/env python3
"""Measure unmodified AnTT --show output in bytes, including both line endings."""
import argparse
import hashlib
import json
import re
import sys


def measure(stream, count=None):
    total, lines, longest, partial = 0, 0, 0, 0
    first, label, tail = b"", b"", b""
    pattern = ('"'+count+'"').encode() if count else b""
    overlap, hits, most = b"", 0, 0
    digest = hashlib.sha256()
    while block := stream.read(1024 * 1024):
        digest.update(block)
        total += len(block)
        tail = tail[-65536:] + block
        parts = block.split(b"\n")
        for piece in parts[:-1]:
            length = partial + len(piece)
            if pattern:
                hits += (overlap+piece).count(pattern)
            if length > longest:
                longest = length
                label = (first + piece[:512])[:512]
                most = hits
            partial, first = 0, b""
            overlap, hits = b"", 0
            lines += 1
        if pattern and parts[-1]:
            # Retain just enough of the previous chunk for a name straddling
            # two blocks. Neither chunk alone would have counted that name.
            piece = overlap + parts[-1]
            hits += piece.count(pattern)
            overlap = piece[1-len(pattern):]
        partial += len(parts[-1])
        first = (first + parts[-1][:512])[:512]
    if partial or not tail:
        raise ValueError("Expected a complete LF-terminated report")
    before, target, footer, empty = tail.rsplit(b"\n", 3)
    if not (before.endswith(b"\n") and target.startswith(b'"ml.') and
            b'" : ' in target and footer.startswith(b"-- it rests on ") and not empty):
        raise ValueError("Expected a statement on the penultimate line and its tally")
    named = re.match(rb'^(?:sealed |symbol )?"([^"]+)"', label)
    result = dict(bytes=total, sha256=digest.hexdigest(), lines=lines,
                before=total-len(target)-len(footer)-2, statement_bytes=len(target),
                statement=target.decode(), footer=footer.decode(),
                longest_line_bytes=longest,
                longest_line_name=named.group(1).decode() if named else None)
    if pattern:
        result["counted"] = dict(name=count, occurrences=most, bytes=most*len(pattern))
    return result


if __name__ == "__main__":
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("report", nargs="?", type=argparse.FileType("rb"), default=sys.stdin.buffer)
    parser.add_argument("--count", help="count a quoted identifier in the longest line")
    args = parser.parse_args()
    print(json.dumps(measure(args.report,args.count), indent=2, ensure_ascii=False))
