#!/usr/bin/env python3
"""Read the two sets of measurements made from AnTT's --show reports."""
from collections import Counter
import argparse
import csv
import gzip
from pathlib import Path
import statistics

EVIDENCE = Path(__file__).resolve().parents[1] / 'evidence'
FIELDS = ['theorem', 'batch', 'other_items', 'native_items', 'bytes', 'axioms']


def rows(book):
    with gzip.open(EVIDENCE / (book + '-dependencies.csv.gz'), 'rt',
                   encoding='utf-8', newline='') as f:
        src = csv.DictReader(f)
        if src.fieldnames != FIELDS:
            raise ValueError(src.fieldnames)
        for row in src:
            for k in ('other_items', 'native_items', 'bytes'):
                row[k] = int(row[k])
            yield row


def counts(entries):
    return Counter((r['axioms'], r['native_items'] == 0) for r in entries)


def summary(book, entries):
    print(f"{book.title()} · {len(entries):,} targets · {len(set(r['batch'] for r in entries)):,} batches")
    print(f"{'Axioms':45} {'Zero native':>12} {'Some native':>12}")
    c = counts(entries)
    for ax in sorted({a for a, _ in c}):
        print(f"{ax:45} {c[ax,True]:>12,} {c[ax,False]:>12,}")
    for k in ('other_items', 'native_items', 'bytes'):
        v = [r[k] for r in entries]
        print(f"{k:15} min {min(v):,}   median {statistics.median(v):,}   max {max(v):,}")
    print(f"Total bytes in individual reports {sum(r['bytes'] for r in entries):,}")


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument('names', nargs='*', help='Exact theorem names')
    parser.add_argument('--book', choices=['talmud', 'bible'])
    parser.add_argument('--order', choices=FIELDS[2:5], help='Show the ten largest values in this column')
    a = parser.parse_args()
    missing = set(a.names)
    for book in [a.book] if a.book else ['talmud', 'bible']:
        records = list(rows(book))
        if a.names:
            records = [r for r in records if r['theorem'] in missing]
            missing.difference_update(r['theorem'] for r in records)
        if a.order:
            records.sort(key=lambda r: -r[a.order])
            records = records[:10]
        if a.order or a.names:
            for record in records:
                print('   '.join(f"{k}={v}" for k, v in record.items()))
        else:
            summary(book, records)
    if missing:
        parser.error('Name absent from this selection: ' + ', '.join(sorted(missing)))


if __name__ == '__main__':
    main()
