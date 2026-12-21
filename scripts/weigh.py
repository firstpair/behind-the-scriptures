#!/usr/bin/env python3
"""Measure unmodified AnTT --show output in bytes, including both line endings."""
import argparse
import hashlib
import json
import re
import sys


def measure(stream):
    total, lines, longest, partial = 0, 0, 0, 0
    first, label, tail = b"", b"", b""
    digest = hashlib.sha256()
    while block := stream.read(1024 * 1024):
        digest.update(block)
        total += len(block)
        tail = tail[-65536:] + block
        parts = block.split(b"\n")
        for piece in parts[:-1]:
            length = partial + len(piece)
            if length > longest:
                longest = length
                label = (first + piece[:512])[:512]
            partial, first = 0, b""
            lines += 1
        partial += len(parts[-1])
        first = (first + parts[-1][:512])[:512]
    if partial or not tail:
        raise ValueError("Expected a complete LF-terminated report")
    before, target, footer, empty = tail.rsplit(b"\n", 3)
    if not (before.endswith(b"\n") and target.startswith(b'"ml.') and
            b'" : ' in target and footer.startswith(b"-- it rests on ") and not empty):
        raise ValueError("Expected a statement on the penultimate line and its tally")
    named = re.match(rb'^(?:sealed |symbol )?"([^"]+)"', label)
    return dict(bytes=total, sha256=digest.hexdigest(), lines=lines,
                before=total-len(target)-len(footer)-2, statement_bytes=len(target),
                statement=target.decode(), footer=footer.decode(),
                longest_line_bytes=longest,
                longest_line_name=named.group(1).decode() if named else None)


if __name__ == "__main__":
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("report", nargs="?", type=argparse.FileType("rb"), default=sys.stdin.buffer)
    print(json.dumps(measure(parser.parse_args().report), indent=2, ensure_ascii=False))
