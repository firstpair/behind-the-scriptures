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


def lean(book):
    table = {}
    with gzip.open(EVIDENCE / (book + '-lean.csv.gz'), 'rt',
                   encoding='utf-8', newline='') as f:
        for row in csv.DictReader(f):
            name = row['theorem']
            if name in table:
                raise ValueError(name)
            table[name] = (row['module'], row['lean_axioms'])
    return table


def compare(book, entries, arguments=False):
    index = lean(book)
    result = Counter()
    for row in entries:
        module, axioms = index[row['theorem']]
        if not arguments or module.startswith('Bible.'):
            result[axioms, row['axioms']] += 1
    return result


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
    parser.add_argument('--compare', action='store_true', help='Compare reported Lean and AnTT axiom lists')
    parser.add_argument('--arguments', action='store_true', help='Only the Bible argument modules')
    a = parser.parse_args()
    if a.arguments:
        if a.book == 'talmud':
            parser.error('The Bible argument subset requires --book bible.')
        a.book = 'bible'
    missing = set(a.names)
    for book in [a.book] if a.book else ['talmud', 'bible']:
        records = list(rows(book))
        if a.arguments:
            lookup = lean(book)
            records = [r for r in records if lookup[r['theorem']][0].startswith('Bible.')]
        if a.names:
            records = [r for r in records if r['theorem'] in missing]
            missing.difference_update(r['theorem'] for r in records)
        if a.order:
            records.sort(key=lambda r: -r[a.order])
            records = records[:10]
        if a.compare:
            print(book.title(), '·', len(records), 'matches')
            print(f"{'Lean':42} {'AnTT':45} {'Count':>7}")
            for (source, target), n in sorted(compare(book, records).items()):
                print(f"{source:42} {target:45} {n:>7,}")
        elif a.order or a.names:
            for record in records:
                print('   '.join(f"{k}={v}" for k, v in record.items()))
        else:
            summary(book, records)
    if missing:
        parser.error('Name absent from this selection: ' + ', '.join(sorted(missing)))


if __name__ == '__main__':
    main()
