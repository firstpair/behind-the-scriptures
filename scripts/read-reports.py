#!/usr/bin/env python3
"""Extract final dependency tallies or per-batch draft counts from the workers' ZIPs.

Give one or more directories of batch directories containing verified.json.
Raw archives stay in the workshop. Rows are written as CSV to stdout.
"""
from pathlib import Path
import argparse
import csv
import hashlib
import json
import re
import sys
from zipfile import ZipFile

pattern=re.compile(rb"^-- it rests on (\d+) other items?; items that took an answer from native code: (\d+); axioms: (.+)$")
def main():
    ap=argparse.ArgumentParser(description=__doc__)
    ap.add_argument('roots',nargs='+',type=Path)
    ap.add_argument('--only',help='Include only batch labels with this prefix')
    ap.add_argument('--skip',type=Path,help='Skip labels already processed in this CSV file')
    ap.add_argument('--draft-counts',action='store_true',help='Read the translation log instead of individual reports')
    a=ap.parse_args()
    writer=csv.writer(sys.stdout,lineterminator='\n')
    done=set()
    header=['theorem','batch','other_items','native_items','bytes','axioms']
    if a.draft_counts:
        header=['batch','targets','items','drafts','with_range']
    if a.skip:
        with a.skip.open(newline='') as f:
            done={row['batch'] for row in csv.DictReader(f)}
    else:
        writer.writerow(header)
    total=0
    seen=set()
    for root in a.roots:
        for p in sorted(root.glob('*/verified.json')):
            label=p.parent.name
            if label=='split' and root.name=='geh-test':label='VerifiedTalmud.WorldAsALidForGehenna-lemmas'
            if label in done or (a.only and not label.startswith(a.only)):continue
            d=json.loads(p.read_text())
            assert Path(d['archive']).name==d['archive']
            assert d['verdict'].startswith("PASSED:")
            path=p.parent/d["archive"]
            with path.open('rb') as f:
                assert hashlib.file_digest(f,'sha256').hexdigest()==d['sha256']
            rows=[]
            with ZipFile(path) as z:
                assert not z.read('left-out.tsv').strip()
                recorded=json.loads(z.read("axioms.json"))
                assert set(recorded)==set(d["targets"])
                if a.draft_counts:
                    assert not z.read("out/fail.tsv").strip()
                    names=z.read("names").decode().splitlines()
                    assert len(names)==len(recorded) and set(names)==set(recorded)
                    matches=re.findall(rb"tr: (\d+) items, \d+ MB, drafts for (\d+) of (\d+) declarations with a source range, failures by kind \{\}",z.read("translation.log"))
                    match,=matches
                    writer.writerow([label,len(names),*map(int,match)])
                    total+=1
                    continue
                for name in sorted(d['targets']):
                    assert name not in seen
                    seen.add(name)
                    info=z.getinfo('statements/'+name+'.txt')
                    tail=b''
                    with z.open(info) as source:
                        while chunk:=source.read(512*1024):
                            tail=tail[-600:]+chunk[-600:]
                    last=tail.rstrip().splitlines()[-1]
                    m=pattern.fullmatch(last)
                    assert m,(name,last[:220])
                    dep,native=int(m[1]),int(m[2])
                    axioms=m[3].decode()
                    assert axioms==recorded[name]
                    rows.append([name,label,dep,native,info.file_size,axioms])
            writer.writerows(rows)
            sys.stdout.flush()
            total+=len(rows)
            if total//1000!=(total-len(rows))//1000:print(total,file=sys.stderr,flush=True)
    print('Total',total,file=sys.stderr)
if __name__=='__main__':
    main()
