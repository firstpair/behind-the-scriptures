#!/usr/bin/env python3
"""Check the numerical examples and, optionally, their source collections."""
import argparse
import csv
from collections import Counter
from datetime import datetime
import gzip
import hashlib
import json
from pathlib import Path
import re
import statistics
import subprocess
import bible_history
import crossings
import dependencies
import volume_paths
import martini
import citation_copies
import citation_paths
import numbers_path
import positions
import overlap

root = Path(__file__).resolve().parents[1]
def read(p):
    return json.loads(p.read_text(encoding="utf-8"))

def check(test, label):
    if not test:
        raise SystemExit(f"Mismatch in {label}")

def digest(file):
    return hashlib.sha256(file.read_bytes()).hexdigest()

data = read(root / "evidence/measurements.json")
run = read(root / "evidence/live-run.json")

def ledger(name):
    with (root/"evidence"/(name+".csv")).open(newline="") as f:
        return list(csv.DictReader(f))

def verify_batches(folder, names):
    seen=set()
    for name in names:
        for row in ledger(name):
            label=row["batch"]
            check(label not in seen, label)
            seen.add(label)
            b=read(folder/"batches"/(label+".json"))
            check(b["archive_sha256"]==row["archive_sha256"],label)
            check(len(b["targets"])==int(row["targets"]),label)
            count=row["declarations"]
            items=row["items_per_kernel"]
            check(b["verdict"].startswith(
                f"PASSED: {count} of {count} declarations; each kernel checked {items} items"),label)
    check(seen=={f.stem for f in (folder/"batches").glob("*.json")},"batch register")

def check_clocks():
    clock = read(root/"evidence/bible-clock.json")
    check(data["bible_snapshot"].startswith(clock["snapshot"]) and
          len(clock["snapshot"]) == 40, "timed Bible snapshot")
    def utc(t):
        check(t.endswith("Z"), "UTC timestamp")
        return datetime.fromisoformat(t[:-1]+"+00:00").timestamp()
    rows = {}
    times = []
    repaired = read(root/"evidence/reader-proofs.json")
    for group, expected, targets in [("main",164,17374),("extra",95,1851)]:
        block = clock[group]
        stamps = block["receipts"]
        batch = ledger("bible-"+group)
        start, poll = map(utc, (block["start_utc"], block["last_poll_utc"]))
        check(start < poll and len(batch) == len(stamps) == expected and
              sum(int(r["targets"]) for r in batch) == targets, group+" receipts")
        open_at_poll = []
        total = 0
        for row in batch:
            k = row["batch"]
            r = stamps[k]
            check(k not in rows and row["archive_sha256"] == r["archive_sha256"] and
                  int(row["targets"]) == r["targets"], k)
            rows[k] = row
            stamp = utc(r["verified_utc"])
            check(start < stamp, k+" date")
            times.append((stamp,k,r["targets"]))
            if stamp > poll:
                open_at_poll.append(k)
            else:
                total += r["targets"]
            if k in repaired:
                proof = repaired[k]
                check(r["archive_sha256"] == proof["archive_sha256"] and
                      0 < r["original_seconds"] + r["recheck_seconds"] < float(row["seconds"]), k)
                pair = proof["parallel_kernels"]
                a,b = (pair["kernels"][v] for v in ("new","proved"))
                check(pair["parallel"] and max(a["start"],b["start"]) < min(a["end"],b["end"])
                      and max(a["end"],b["end"]) < stamp, k+" measured overlap")
                for kernel in [a,b]:
                    check(kernel["exit"] == 0 and kernel["threads"] == (2 if r["targets"] == 80 else 3)
                          and kernel["items"] == int(row["items_per_kernel"]), k+" check")
        check(total == block["targets_at_poll"] and
              sorted(open_at_poll) == block["outstanding_at_poll"], group+" late arrivals")
    last = sorted(times)[-3:]
    check([n for _,_,n in last] == [64,80,27] and {k for _,k,_ in last[1:]} == set(repaired),
          "last 171 names")
    check(round(last[2][0] - utc(clock["main"]["start_utc"])) == 37380
          and round((last[2][0] - last[0][0]) / 60) == 125, "elapsed time")
    check([int(rows[k]["target_reports_bytes"]) for _,k,_ in last[1:]]
          == [17578751609,19633746710], "last two sets of reports")
    entries = ledger("bible-drafts")
    check(len(entries) == len(rows) and {x["batch"] for x in entries} == rows.keys(),
          "translator logs")
    gaps = {}
    for x in entries:
        k = x["batch"]
        check(rows[k]["targets"] == x["targets"] and int(x["items"]) >= int(x["drafts"]), k)
        gaps[k] = int(x["with_range"]) - int(x["drafts"])
    check(gaps["arguments-Bible.FirstJohn"] == min(gaps.values()) == 101 and
          gaps["indexes-Canon.Library"] == max(gaps.values()) == 627, "ranges and drafts")
    print("Matched 259 translation logs, dated receipts and the two simultaneous kernel runs.")

def check_three_reports():
    d = read(root/"evidence/three-reports.json")
    reports = d["reports"]
    n = "Bible.Maritime."
    names = [n+s for s in ("translated_companion","quotation_companion","excerpt_reading")]
    check(set(reports) == set(names), "maritime reports")
    check(d["shared_lines"] == 290164 and d["shared_bytes_per_report"] == 2035709816,
          "common lines")
    residues = d["first_residue"]
    check([s["line"] for s in residues] == [249125,249126,290167,290168] and
          sum(len(s["text"].encode()) for s in residues) == 1053 and
          all(s["text"].startswith('"ml.Versions.Alignment.Translation-version" ')
              for s in residues[:2]), "four strips left")
    rows = {r["theorem"]:r for r in dependencies.rows("bible") if r["theorem"] in reports}
    for name,size,count in zip(names, [1053,7774,12484], [2,0,0]):
        report,row = reports[name],rows[name]
        check(row["batch"] == "supplement-Editions.he.BZep" and
              row["bytes"] == report["bytes"] == d["shared_bytes_per_report"]+size and
              report["bytes_outside_intersection"] == size and
              report["translation_version_lines"] == count, name)
        check(report["last_line"] == f'-- it rests on {row["other_items"]} other items; '
              f'items that took an answer from native code: {row["native_items"]}; '
              f'axioms: {row["axioms"]}', name+" report")
    check(residues[-1]["text"] == reports[names[0]]["last_line"]+"\n", "first report ending")

def check_history():
    starts=ledger("snapshots")
    check(len(starts)==run["starts"] and len({r["snapshot"]for r in starts})==run["distinct_snapshots"],"starts")
    for field,reported in (("already_verified","already_verified"),("superseded","superseded"),
                           ("discrepancies","register_disagreements")):
        check(sum(int(x[field]) for x in starts)==run[reported],field)
    diagnostics=Counter(d["snapshot"]for d in run["diagnostics"])
    history=ledger("proof-comparison")
    changed=ledger("statement-differences")
    gaps=ledger("register")
    warnings=ledger("warnings")
    check(len(warnings)==96 and len({w["file"]for w in warnings})==86,"warning locations")
    check(sum(w["file"].startswith("VerifiedTalmud/") for w in warnings)==93,"imported warnings")
    kinds=Counter()
    for w in warnings:
        kinds[w["warning"].split(" ")[0]]+=int(w["occurrences"])
    check(kinds=={"Variable":1321,"`simp`":13,"This":1},"warning counts")
    check(sum(int(r["warnings"]) for r in starts)==sum(kinds.values()),"warnings by dispatch")
    check(len(changed)==1935 and len({r["theorem"].rsplit(".",1)[0]for r in changed})==108,
          "changed names")
    counts=Counter(n for r in changed for n in r["starts"].split())
    check(sum(counts.values())==16532 and counts.most_common(1)[0]==("138",350),"comparison totals")
    check(sum(int(r["new_names"])==0 and int(r["same_name_new_statement"])>0 for r in history)==23,
          "names alone")
    check(len(gaps)==471 and len({r["module"]for r in gaps})==68,"register gaps")
    check(len({(r["module"],n) for r in gaps for n in r["extra_theorems"].split()})==507,
          "extra names")
    check([(r["module"],int(r["start"]),r["registered"],r["source"]) for r in gaps if r["registered"]!="0"]
          ==[("Bible.Ruth",i,"17","21")for i in range(56,63)],"Ruth intervals")
    check(len(starts)==len(history),"history lengths")
    for i,(s,h) in enumerate(zip(starts,history),1):
        check(s["start"]==h["start"]==str(i) and h["registered"]==s["registered_arguments"],"dispatch")
        check(int(s["source_diagnostics"])==diagnostics[s["snapshot"]],"diagnostics by start")
        check(int(h["same_name_new_statement"])==counts[str(i)],"differences by start")
        check(int(h["same_statement_new_proof"])==int(h["register_only"])==0,"register-only items")
        gap=[r for r in gaps if r["start"]==s["start"]]
        check(len(gap)==int(s["discrepancies"]),"gap tallies")
        check(sum(len(r["extra_theorems"].split()) for r in gap)==int(h["new_names"])==
              int(h["source"])-int(h["registered"]),"source and register counts")
    check(history[-1]["source"]=="13539" and not counts[history[-1]["start"]],"last register")
    check(data["bible_snapshot"].startswith(starts[-1]["snapshot"]),"last snapshot")

def check_repairs():
    states = ledger("source-states")
    starts = {r["snapshot"]:int(r["start"]) for r in ledger("snapshots")}
    tests = read(root/"evidence/repairs.json")
    check(len(states) == 20 and len(tests) == 19, "repair experiments")
    def version(path, n):
        return max((int(x["start"]), x["sha256"]) for x in states
                   if x["file"] == path and int(x["start"]) <= n)[1]
    def observed(n):
        r, = [x for x in tests if x["start"] == n and x["edit"] == "observed file"]
        return r
    def messages(r):
        return [(x["line"], x["column"], x["diagnostic"]) for x in r["diagnostics"]]
    for r in tests:
        n = r["start"]
        check(r["imports_sha256"] == observed(n)["imports_sha256"], f"imports at {n}")
        check(r["exit"] == int(bool(r["diagnostics"])), f"exit code at {n}")
        if r["edit"] == "observed file":
            check(r["sha256"] == version(r["file"], n), f"original file at {n}")
    for d in run["diagnostics"]:
        n = starts[d["snapshot"]]
        check(version(d["file"], n) == d["sha256"], f"observed diagnostic at {n}")
        x, = [r for r in tests if r["sha256"] == d["sha256"] and r["edit"] == "observed file"]
        check((d["line"], d["column"], d["diagnostic"]) in messages(x), f"diagnostic at {n}")
    for start, after in [(74,84),(105,124),(134,135),(145,146),(157,167)]:
        old = observed(start)
        check(old["exit"] == 1 and observed(after)["exit"] == 0, old["case"])
        changes = [int(s["start"]) for s in states if s["file"] == old["file"] and int(s["start"]) > start]
        check(min(changes) == after, "next revision of "+old["file"])
    edits = {(r["start"],r["edit"]):r for r in tests if r["edit"] != "observed file"}
    check(all(edits[k]["exit"] == 0 for k in [(74,"replace theorem gog"),(105,"replace one key"),
          (134,"restore the earlier definition"),(145,"make both changes"),(157,"replace one key")]),
          "isolated changes")
    check(observed(133)["exit"] == 0 and messages(edits[134,"turn off autoImplicit"]) ==
          [(38,i,"Unknown identifier `richFlock`") for i in [46,58,74]], "flock experiment")
    check(messages(edits[145,"replace voyage proof only"]) == [(45,16,"No goals to be solved")] and
          messages(edits[145,"replace dry branch only"]) == messages(observed(145))[:1] and
          edits[145,"make both changes"]["sha256"] == observed(146)["sha256"], "two separate repairs")
    print("Matched 19 repair experiments to the file history and all 17 live diagnostics.")

def check_volumes():
    record = read(root / "evidence/volume-paths.json")
    check(digest(root / "scripts/volume_paths.py") == record["regenerated_with"] and
          record["helper_script_sha256"] == "def56c1e077b0e8408c1e159573b814bb1c429f8f71edb92aa9bf6018537eaf3",
          "reconstruction script")
    cases = record["cases"]
    expected = {f"Bible.Versions.{lang}.{name}.volume.nat_eq":chapter
                for lang, group in volume_paths.TARGETS.items() for name, chapter in group.items()}
    check(len(cases) == len(expected) == 16, "volume proofs")
    check({r["name"]:r["chapter"] for r in cases} == expected, "missing comparisons")
    for row in cases:
        for key in ("before", "after", "signature", "input_sha256", "output_sha256"):
            check(re.fullmatch("[a-f0-9]{64}", row[key]), row["name"])
        check(row["before"] != row["after"] and row["input_sha256"] != row["output_sha256"], row["name"])
        check(row["before_accepted"] + 1 == row["after_accepted"] and
              row["before_rejected"] == "TypeMismatch", row["name"])
    check(sum(r["after_accepted"] for r in cases) == 3732, "isolated report")
    check(sum(r["translation_calls"] for r in cases) == 487, "line comparisons")
    job, = [r for r in cases if ".it.BJob." in r["name"]]
    check([job[k] for k in ("chapters", "chapter", "translation_calls", "before_accepted")] ==
          [42, 14, 22, 173], "Job 14")
    print("Checked the paired diagnostic reports for sixteen volume equalities.")


def check_citation_limits():
    d = read(root/"evidence/citation-limits.json")
    check(d["unchanged_translator_output_after_repairs"]["files"] == 4016 and
          re.fullmatch("[0-9a-f]{64}", d["unchanged_translator_output_after_repairs"]["sha256"]),
          "matched translation output")
    check((d["declarations"], d["targets"], d["modules"]) == (138265, 80, 4116),
          "translation reader, first kernel attempt")
    check((d["task_gib"], d["status"], d["kernel"]) == (6,3,"proved"), "kernel memory limit")
    hits = {"ml.Citations.Directory.citations_"+r["book"].lower()+"-nat_eq.@unfolding"
            for r in d["lists"][:7]}
    check(len(hits) == len(d["affected"]) == 7 and set(d["affected"]) == hits, "seven largest lists")
    check([r["book"] for r in d["lists"][:8]] ==
          ["Lev", "Deu", "Exo", "Num", "Psa", "Gen", "Isa", "Pro"], "order by quotation count")
    sizes = [r["entries"] for r in d["lists"]]
    check(len(sizes)==39 and sizes == sorted(sizes, reverse=True) and
          sum(sizes)==3472 and sum(sizes[:7])==2312 and sizes[:8]==[544,441,309,292,287,247,192,168],
          "sizes of the citation lists")
    print("Matched the seven memory limits with the seven largest lists of quotations.")


def check_leviticus():
    lab = read(root/"evidence/leviticus.json")
    check(digest(root/"scripts/citation_paths.py") == lab["helper_script_sha256"], "list reconstruction")
    check((lab["name"], lab["entries"], lab["task_gib"], lab["steps"], lab["jobs"]) ==
          ("Bible.Citations.citationsLev.nat_eq", 544, 6, 500000000, 1), "Leviticus pilot")
    original = gzip.decompress((root/"evidence/leviticus-term.txt.gz").read_bytes())
    rebuilt = citation_paths.flatten(original.decode(), lab["entries"]).encode()
    before, after = lab["before"], lab["after"]
    for row, proof in ((before, original), (after, rebuilt)):
        check(hashlib.sha256(lab["declaration"].encode()).hexdigest() == row["signature"] and
              hashlib.sha256(proof).hexdigest() == row["proof"] and len(proof) == row["bytes"],
              "unchanged declaration and recorded proof bytes")
        check((row["declarations_kept"], row["left_out"], row["modules"]) == (15549, 0, 4116),
              "isolated Leviticus experiment")
    check((before["kernel"], before["status"], after["status"], after["items_per_kernel"]) ==
          ("proved", 3, 0, 22214) and "6GiB per task" in before["diagnostic"], "proof outcomes")
    check(len(rebuilt)-len(original) == after["source_module_bytes"]-before["source_module_bytes"]
          == 533568 and rebuilt.count(b" one_list)") == after["changed_entries"] == 495 and
          rebuilt.count(b"  cons_row (\n") == 544, "same length list, different proof")
    check(after["report_bytes"] == 192778466 and "19566 other items" in after["report_ending"][-1],
          "Leviticus report")
    print("Rebuilt all 544 entries of the Leviticus comparison and matched the checked proof.")


def check_readers():
    copies = read(root/"evidence/citation-copies.json")["copies"]
    records = read(root/"evidence/reader-proofs.json")
    check([r["batch"] for r in copies] == citation_copies.CASES and
          [(r["names"], r["bytes"]) for r in copies] ==
          [(80,23253229),(81,23254497),(39394,300627126),(39395,300621252)], "four directories")
    check(copies[1]["single_addition"] == "directory" and not any(r["lost_names"] for r in copies[1:])
          and copies[2]["new_names"] == {"auxiliary":39233, "equation":40, "twin":40}
          and copies[3]["single_addition"] == "citations_psa-nat_eq-aux3629", "two differences of one")
    check(set(records)==set(citation_copies.CASES[2:]), "the two repaired readers")
    volumes = []
    masks = []
    totals = [(volume_paths.TARGETS,80,16,909,487,2176),(volume_paths.MARITIME,27,18,961,564,2177)]
    for copy, (table,n,editions,chapters,lines,moving) in zip(copies[2:],totals,strict=True):
        record = records[copy["batch"]]
        check(record["task_memory"]=="6GiB" and record["targets"]==n, copy["batch"])
        scripts = ["volume_paths.py","citation_paths.py"]
        if n==27:
            scripts.append("numbers_path.py")
        check(record["scripts"] == {name:digest(root/"scripts"/name) for name in scripts},
              "reconstruction tools")
        check(copy["leviticus_auxiliaries"] == 6286, "Leviticus helpers")
        changes = record["proof_repairs"]
        check((len(changes),sum(r["chapters"] for r in changes),
               sum(r["translation_calls"] for r in changes)) == (editions,chapters,lines),
              "volume operations")
        check({r["name"]:r["chapter"] for r in changes} ==
              {f"Bible.Versions.{lang}.{book}.volume.nat_eq":number
               for lang, books in table.items() for book,number in books.items()}, "chapter inventory")
        volumes.append({r["name"]:r for r in changes})
        directory = copy["comparisons"]
        proofs = record["citation_proofs"]["proofs"]
        check(len(proofs)==len(directory)==7 and sum(p["entries"] for p in proofs)==2312 and
              sum(p["moving"] for p in proofs)==moving, "lists and cards")
        mask = set()
        for p in proofs:
            d = directory[p["symbol"]]
            for k in ("signature","after","entries"):
                check(d[k]==p[k],(p["name"],k))
            fixed = set(d["stationary"])
            check(d["entries"] - p["moving"] == len(fixed) and
                  all(1 <= i <= d["entries"] for i in fixed), "cards shared at both ends")
            mask.update((p["symbol"],i) for i in fixed)
        masks.append(mask)
    left,right = volumes
    both = left.keys() & right.keys()
    check(len(both)==14 and len(left.keys() | right.keys())==20 and
          all(left[n][k]==right[n][k] for n in both for k in ("signature","before","after")),
          "fourteen repeatable volume repairs")
    for row in read(root/"evidence/volume-paths.json")["cases"]:
        check(left[row["name"]].items() <= row.items(), "isolated volume hashes")
    marine = read(root/"evidence/maritime-paths.json")
    check(marine["batch"]==copies[3]["batch"] and
          marine["helper_script_sha256"]==digest(root/"scripts/volume_paths.py") and
          marine["checker"]==read(root/"evidence/volume-paths.json")["checker"], "second volume experiment")
    check({r["name"] for r in marine["cases"]}==right.keys() and
          sum(r["before_accepted"] for r in marine["cases"])==3934 and
          sum(r["after_accepted"] for r in marine["cases"])==3952, "eighteen comparisons")
    for row in marine["cases"]:
        check(right[row["name"]].items() <= row.items() and row["before_rejected"]=="TypeMismatch"
              and row["after_accepted"]==row["before_accepted"]+1, row["name"])
    pilot = read(root/"evidence/leviticus.json")
    lev, = [p for p in records[copies[2]["batch"]]["citation_proofs"]["proofs"] if p["name"]==pilot["name"]]
    check(all(lev[side]==pilot[side]["proof"] for side in ("before","after")), "Leviticus pilot and reader")
    psa = "citations_psa-nat_eq"
    check(masks[0]^masks[1] == {(psa,82)} and (psa,82) in masks[0], "one different journey")
    a,b = (c["comparisons"][psa]["sword"] for c in copies[2:])
    check(a["position"]==b["position"]==82 and a["references"]==b["references"]==[[44,4],[44,5],[45,4]]
          and a["auxiliaries"]==[3607,3616,3621] and b["auxiliaries"]==[1094,1103,1108,1109]
          and not a["twin_arguments"] and a["comparisons"]==0 and b["comparisons"]==7 and
          b["twin_arguments"]==["rabbi-eliezer_b_hyrcanus","shmuel__amora_","rabbi_chiyya_b_abba",
                                "Talmud-Catalog-abaye","rav_dimi","rav_avya","rav_yosef_b_chiyya"],
          "the sword, its addresses and seven people")
    print("Compared four quotation directories, 34 volume repairs and 2,312 pairs of cards.")


def check_positions():
    d = read(root/"evidence/positions.json")
    check(d["name"] == numbers_path.NAME and d["card"]==97 and
          d["task_gib"]==6 and d["step_limit"]==500000000, "Numbers question")
    record = read(root/"evidence/reader-proofs.json")[d["batch"]]
    target, = [r for r in record["citation_proofs"]["proofs"] if r["name"]==d["name"]]
    check(target["after"]==numbers_path.AFTER and target["intermediate"]==numbers_path.BEFORE,
          "card 97 in the maritime batch")
    term = gzip.decompress((root/"evidence/numbers-term.txt.gz").read_bytes()).decode()
    final = numbers_path.amended(term)
    check(len(final.encode())-len(term.encode()) == 300, "word positions repair")
    for name, candidate in {"num-bad":term, "fixed":final, **positions.controls(final)}.items():
        trial = d["directory"][name]
        check((trial["bytes"],trial["proof_sha256"]) ==
              (len(candidate.encode()),hashlib.sha256(candidate.encode()).hexdigest()), name)
        check(trial["accepted"]+trial["rejected"]==3540 and
              trial["rejected"]==trial["code"]==int(name!="fixed"), name)
        if name!="fixed":
            check(trial["diagnostic"]=="BoundaryMismatch" and "one_list = 1" in trial["summary"],name)
    before,mid,after=d["isolated"]
    check(all(r["requested"]==10313 for r in (before,mid,after)) and
          [r["omissions"] for r in (before,mid,after)]==[1,1,0] and
          [r["diagnostic"] for r in (before,mid)]==["TypeMismatch","BoundaryMismatch"] and
          after["items_per_kernel"]==16294, "two failures and the checked term for Numbers")
    print("Rebuilt the Numbers proof and all three single omissions on card 97.")


def check_reports(book, files, expected):
    batches = {r["batch"]:r for f in files for r in ledger(f)}
    lean = dependencies.lean(book)
    categories = Counter()
    disappeared = set()
    replays = {r["theorem"]:r for r in read(root/"evidence/replays.json")
               if r["batch"] in batches}
    names = set()
    counts, sizes, ax, depths = Counter(), Counter(), Counter(), Counter()
    for row in dependencies.rows(book):
        name, group = row["theorem"], row["batch"]
        check(name not in names and group in batches, name)
        names.add(name)
        module, lean_ax = lean[name]
        if book == "talmud" or module.startswith("Bible."):
            categories[lean_ax == "none", row["axioms"] == "none"] += 1
            if lean_ax == "none" and row["axioms"] != "none":
                check(row["axioms"] == '"Prim.Axiom.lem"', name)
            if lean_ax != "none" and row["axioms"] == "none":
                disappeared.add(name)
        limit = int(batches[group]["items_per_kernel"])
        check(0 <= row["native_items"] <= row["other_items"]+1 <= limit, name)
        counts[group] += 1
        sizes[group] += row["bytes"]
        depths[row["other_items"]] += 1
        ax[row["axioms"], row["native_items"] == 0] += 1
        if name in replays:
            sample = replays.pop(name)
            check(all(row[k] == sample[k] for k in ("batch", "other_items", "native_items", "axioms")), name)
            check(limit == sample["items_per_kernel"] and
                  row["native_items"] <= sample["batch_native_items"] <= limit, name)
    check(not replays and ax == expected, f"{book} dependency totals {ax}")
    check(names == lean.keys(), book+" matching Lean and AnTT names")
    if book == "bible":
        check(categories == {(True, True):1056, (True, False):6711,
                             (False, True):3, (False, False):5769}, "Bible axiom comparison")
        check(disappeared == {"Bible.Nile.frogs", "Bible.SirachChoices.choice",
                              "Bible.SirachNeighbours.twoWorkers"}, "three examples")
    else:
        check(categories == {(True, True):2, (True, False):55377, (False, False):52711},
              "Talmud axiom comparison")
        check(lean["Talmud.Shema.onTime_mono"][1] == "none", "evening rule in Lean")
    check(counts == {k:int(v["targets"]) for k,v in batches.items()}, book+" report counts")
    check(sizes == {k:int(v["target_reports_bytes"]) for k,v in batches.items()}, book+" report sizes")
    if book == "talmud":
        check(sorted(depths)[:2] == [18,42] and depths[18] == 2, "shortest dependency lists")
    print(f"Matched {len(names):,} {book.title()} reports to {len(batches):,} batch totals.")

def compare_reports(repo, book, idx):
    samples = {s["theorem"]:s for s in read(root/"evidence/replays.json")}
    for r in dependencies.rows(book):
        name = r["theorem"]
        batch, path, sym, ax = idx[name]
        check((batch, ax) == (r["batch"], r["axioms"]), name)
        if name in samples:
            manifest = read(repo/"AnTT"/"batches"/(batch+".json"))
            mod = path.removeprefix("sources/src/").removesuffix(".antt").replace("/",".")
            check(samples[name]["translated"] == ".".join([manifest["project"]["name"],mod,sym]),name)

def check_martini():
    d = read(root / "evidence/martini.json")
    check(d["bible"] == martini.REV and "version 4.35.0," in d["lean"], "Martini inputs")
    check(d["inputs"] == dict(zip(martini.MODULES, martini.WITNESSES)), "Italian reading")
    trials = d["trials"]
    check([(t["trial"],t["word"],t["douay"]) for t in trials] ==
          [("edition","Leone",[21,22]),("word","cane",[21,22]),("link","Leone",[21,21])],
          "lion controls")
    for t in trials:
        check(t["cell"]["exit"] == 0, "Italian Psalter cell")
        check([c["module"] for c in t["checks"]] ==
              [m.replace("/",".") for m in martini.MODULES], "Italian reader checks")
        link = t["trial"] == "link"
        check([c["exit"] for c in t["checks"]] == [0,0,0,int(link)], t["trial"])
        if link:
            check("reading" not in t and "verifiedPlaces reader Book.Psa = true\nis false"
                  in t["checks"][-1]["diagnostic"], "wrong verse")
        else:
            check(t["reading"]["exit"] == 0, "read back through the library")
    print("Checked the two substitutions in the Italian Psalter and the unaltered control.")


def check_esther():
    trials = read(root/"evidence/esther.json")
    check([r["trial"] for r in trials] == [
        "original","comment","narrative","quotation","with_turn","changed_turn"
    ], "six Esther experiments")
    original, comment, narrative, quotation, turn, changed = trials
    check(all(r["EstherInTheHouseOfIdols_accepted"] for r in trials), "both Esther results")
    check([r["Quotations_accepted"] for r in trials] == [True,True,True,False,True,False],
          "the two deliberate rejections")
    check([r["extra_test"] for r in trials] == [False]*4+[True]*2, "extra proposition")
    check(len({r["source_sha256"] for r in trials})==4 and
          turn["source_sha256"]==original["source_sha256"] and
          changed["source_sha256"]==narrative["source_sha256"], "Esther controls")
    for k in ("export_sha256","report_sha256"):
        check(original[k] == comment[k] != narrative[k], "effect of each edit on "+k)
    names = set(original["report_sha256"])
    check(len(names)==5 and set(narrative["report_sha256"])==names and
          all(original["report_sha256"][n]!=narrative["report_sha256"][n] for n in names),
          "a word outside the selected quotations changes all five reports")
    check(set(turn["report_sha256"]) == names | {"Workshop.turn"}, "sixth theorem")
    for r in (original,comment,narrative,turn):
        check((r["declarations"],r["items_per_kernel"]) ==
              ((273,4699) if r["extra_test"] else (272,4696)), r["trial"])
    check(len(quotation["diagnostics"])==2 and "verse_Psa_22_22" in quotation["lean_message"]
          and "is false" in changed["lean_message"], "damaged verse and damaged narrative")
    print("Checked six trials with the two lions in Megillah.")

def check_first_john():
    folder = root/"evidence/first-john"
    obs = read(folder/"observation.json")
    batch = "arguments-Bible.FirstJohn"
    target = (folder/"targets.txt").read_text().splitlines()
    check(len(target) == len(set(target)) == obs["targets"] == 116 and
          target[0] == "Bible.FirstJohn.light" and "Bible.GospelBoats.leave" in target, batch)
    check(sum(n.startswith("Bible.FirstJohn.") for n in target) == 23 and
          len({n.rsplit(".",1)[0] for n in target}) == 6, "six modules")
    check(set(target) == {r["theorem"] for r in dependencies.rows("bible") if r["batch"]==batch},
          "requests and results in First John")
    receipt, = [r for r in ledger("bible-main") if r["batch"] == batch]
    check((receipt["declarations"], receipt["items_per_kernel"]) == ("1349","6062"), batch)
    outside = {r["name"]:r for r in obs["outside"]}
    check(obs["with_range"] == 1206 and obs["counted"] == 1105 and
          len(outside)==len(obs["outside"])==obs["with_range"]-obs["counted"], "draft count")
    check(set(target).isdisjoint(outside) and all(x["module"].startswith("Init.") and
          x["state"]=="empty" and x["slots"][1:]==[0,0] for x in outside.values()), "origins")
    check(Counter(r["kind"] for r in outside.values()) ==
          {"constructor":24,"theorem":14,"inductive":7,"definition":56}, "Lean kinds")
    counts = [x["slots"][0] for x in outside.values()]
    check(counts.count(0)==8 and sum(counts)==105, "unselected declarations")
    check(outside["List.cons"]["kind"] == "constructor" and
          "List-cons-con : α → List α → List α" in obs["list_signature"], "list constructor")
    check(len(obs["drafts"])==38 and all(re.fullmatch("[a-f0-9]{64}",s) for s in obs["drafts"].values()),
          "draft fingerprints")
    print("Matched the First John requests and accounted for all 101 names outside the draft count.")

def batch_source(folder, manifest, key):
    location, expected = manifest["files"][key]
    packs = read(folder/"packs.json")
    pack, start, length = packs.get(location,(location,None,None))
    path = (folder/pack).resolve()
    check(path.is_relative_to(folder.resolve()), "source location")
    if location in packs:
        content = subprocess.check_output(["zstd", "-qdc", path])[start:start+length]
    else:
        content = path.read_bytes()
    check(hashlib.sha256(content).hexdigest()==expected, key)
    return content

def check_statement():
    report = read(root/"evidence/statement.json")
    check(report["theorem"] == "Bible.Versions.Library.shared_translation"
          and report["batch"] == "supplement-Variants.Search", "translation report")
    check(report["statement"].startswith('"ml.Versions.Alignment.Library-shared-translation" : ')
          and len(report["statement"].encode()) == report["statement_bytes"] == 4631
          and len(report["footer"].encode()) == 131, "last two lines in the Italian example")
    check(report["before"] == 1498800958
          and report["before"] + report["statement_bytes"] + len(report["footer"].encode()) + 2
          == report["bytes"] == 1498805722, "bytes including line endings")
    check(report["longest_line_name"] == "ml.Citations.Directory.citations_lev"
          and report["longest_line_bytes"] == 33478915 and report["lines"] == 239401,
          "the long line from Leviticus")
    check(report["source"]["bytes"] == 23254497 < report["longest_line_bytes"]
          and report["source"]["path"] == "src/Citations/Directory.antt", "directory source")
    freq = report["counted"]
    check(freq["name"] == "ml.Init.Prelude.List-cons-con" and freq["occurrences"] == 278403
          and freq["occurrences"] * (len(freq["name"].encode())+2) == freq["bytes"] == 8630493,
          "bytes for a repeated quoted name")
    check(report["footer"] == '-- it rests on 82452 other items; items that took an answer from native code: 68922; axioms: "Prim.Axiom.lem", "ml.Base.Choice.eps"',
          "the tally in the translation report")

def check_kernel_times():
    t = read(root/"evidence/kernel-times.json")
    pos = read(root/"evidence/positions.json")
    check(t["theorem"] == pos["name"] and t["step_limit"] == pos["step_limit"]
          and t["task_gib"] == pos["task_gib"], "Numbers timing inputs")
    first = t["initial"]
    check([int(re.match(r"\[(\d+) s\]", line)[1]) for line in first["driver_lines"]]
          == [145, 194] and first["kernel_option"] == "both", "before the concurrent runs")
    items = pos["isolated"][-1]["items_per_kernel"]
    check(items == 16294 and first["terminal"].endswith(f"each kernel checked {items} items"),
          "Numbers items in the first run")
    trials = t["trials"]
    check(len(trials) == 3 and len({r["cache_sha256"] for r in trials}) == 1, "one cache")
    check(t["report"]["bytes"] == 116671199 and t["report"]["sha256"] ==
          "7fcc0f9ebe42eb2413b37e15152c4ec79d86ee487b3647ee956b90a801f2aa28", "proved report")
    readings = []
    for r in trials:
        check(r["parallel"] and set(r["kernels"]) == {"new","proved"}
              and r["report_sha256"] == t["report"]["sha256"], "independent reports")
        pair = [r["kernels"][k] for k in ["new", "proved"]]
        check(all(a["items"] == items and a["modules"] == 4211 for a in pair), "full replay")
        check(r["command_start"] <= min(a["start"] for a in pair)
              <= max(a["start"] for a in pair) < min(a["end"] for a in pair)
              <= max(a["end"] for a in pair) <= r["command_end"], "kernel overlap")
        readings.append([r["workers_per_kernel"], r["cpu_quota"],
                         *[round(a["end"] - a["start"], 1) for a in pair],
                         round(r["command_end"] - r["command_start"], 1)])
    check(readings == [[1,2,16.3,38.3,40.6],[2,4,9.5,25.7,27.8],[3,5,8.5,24.0,26.0]], "timing table")


def check_parallel_replays():
    data = read(root/"evidence/parallel-replays.json")
    single = {s["theorem"]:s for s in read(root/"evidence/replays.json")}
    check(single.keys() == data.keys(), "parallel replays cover exactly the selected results")
    changed = set()
    for n,d in data.items():
        check(set(d["reports"]) == {"new","proved"}, n)
        a,b = [d["reports"][k] for k in ("new","proved")]
        check(all(a[k] == b[k] for k in ("listing_sha256", "axioms", "other_items")), n)
        check(all(0 <= r["native_items"] <= r["other_items"]+1 <= d["items_per_kernel"]
                  and r["native_items"] <= r["batch_native_items"] <= d["items_per_kernel"]
                  for r in (a,b)), n)
        if n in single:
            check(all(single[n][k] == d[k] for k in ("translated","items_per_kernel"))
                  and all(single[n][k] == b[k] for k in
                          ("other_items","native_items","batch_native_items","axioms")), n)
        if n.startswith("Talmud.") and a["native_items"] != b["native_items"]:
            changed.add(n)
    same = {n for n in data if n.startswith("Talmud.")} - changed
    check(len(changed) == 8 and same == {"Talmud.InscribedStones.successful_copy",
          "Talmud.BundledLeaf.restrict_conclusion","Talmud.FieldVegetables.same_years"}
          and all(data[n]["reports"]["new"]["native_items"] == 0 for n in same),
          "the three agreements at zero")
    for n,table in [("Talmud.Shema.onTime_mono",[[3541,29,285],[4704,47,285]]),
                    ("Bible.TwoSamuelMighty.according",[[1699,0,4],[2374,2,4]])]:
        pair = data[n]["reports"]
        check([[pair[k][a] for a in ("batch_native_items","native_items","other_items")]
               for k in ("new","proved")] == table, n)
    for n,items,rest in [("Bible.Nile.frogs",5983,8), ("Bible.FirstJohn.light",6062,13),
                         ("Bible.SirachChoices.choice",7987,6)]:
        check(data[n]["items_per_kernel"] == items and all(
            r["native_items"] == 0 and r["axioms"] == "none" and r["other_items"] == rest
            for r in data[n]["reports"].values()), n)


def check_bible_replay(repo=None):
    record = overlap.check(root/"evidence/bible-replay.jsonl",
                           root/"evidence/bible-replay-times.jsonl", bible=repo)
    check(record["batches"] == 259 and record["targets"] == 19225 and
          record["items_per_kernel"] == 3349513 and record["peak_workers"] == 6 and
          record["overlap_seconds"] > 0, "released Bible replay")


def local():
    check_bible_replay()
    check_parallel_replays()
    check_clocks()
    check_three_reports()
    check_kernel_times()
    check_history()
    check_repairs()
    check_esther()
    check_martini()
    check_first_john()
    check_statement()
    bible_history.stages()
    crossings.check(read(crossings.RESULTS))
    trials=read(root/"evidence/frog-runs.json")
    check([r["constants"] for r in trials] == [571,571,572,1499,1499,592,571],"frog exports")
    check(len({r["type_sha256"] for r in trials}) == 1 and
          len({r["proof_sha256"] for r in trials}) == 2, "one type and two proofs")
    for r in trials:
        short=r["run"] in {"forwards","dreams","dreams-export-only"}
        check(r["missing_names"] == ([] if short else ["Eq.mp"]), r["run"])
        check(r["proof_sha256"] == trials[2 if short else 0]["proof_sha256"],r["run"])
        check((r["other_items"],r["native_items"],r["axioms"]) ==
              ((8,0,"none") if short else (298,15,'"Prim.Axiom.lem"')), r["run"])
    check(trials[3]["export"] == trials[4]["export"] and trials[3]["targets"] != trials[4]["targets"]
          and trials[4]["targets"] == trials[0]["targets"] == ["Workshop.frogs"],"frog controls")
    print("Checked the seven export comparisons with a single printed theorem type.")
    check_volumes()
    check_citation_limits()
    check_leviticus()
    check_readers()
    check_positions()
    lem, both = '"Prim.Axiom.lem"', '"Prim.Axiom.lem", "ml.Base.Choice.eps"'
    check_reports("bible", ["bible-main","bible-extra"], {
        (lem,True):811, (lem,False):14190, (both,False):3158, ("none",True):777, ("none",False):289})
    check(dependencies.counts(r for r in dependencies.rows("bible")
          if not r["batch"].startswith("supplement-")) == {
        (lem,True):811, (lem,False):13512, (both,False):1992, ("none",True):770, ("none",False):289},
        "first selection")
    check(sum(r["bytes"] for r in dependencies.rows("bible")) == 176842541785,
          "size of individual Bible reports")
    check_reports("talmud", ["talmud-batches"], {
        (lem,True):76, (lem,False):79742, (both,False):28270, ("none",True):2})
    samples = read(root/"evidence/replays.json")
    check(len({r["theorem"] for r in samples}) == len(samples) == 15, "fresh replays")
    overlap = read(root/"evidence/overlap.json")
    check([overlap["worker_GiB"],overlap["raised_to_GiB"],overlap["oom_kills"]] == [28,36,2], "worker limits")
    check(len(overlap["jobs"]) == 2, "overlapping translations")
    for job, amount, size, items in zip(overlap["jobs"], (24,28), (150116130,152998224), (86636,87990)):
        check(job["targets"] == amount and job["early_translator_return"] == -9, job["batch"])
        check(job["lean.dump"]["bytes"] == size, "matching exports")
        for key in ("lean.dump","names"):
            sample = job[key]
            check(sample["equal"] and sample["early"] < sample["scheduled"] and
                  re.fullmatch("[a-f0-9]{64}", sample["sha256"]), job["batch"])
        check(f"each kernel checked {items} items" in job["scheduled_result"]["verdict"], job["batch"])
    check(len(run["diagnostics"]) == 17, "diagnostic count")
    records = run["diagnostics"]
    check(len({(r["file"],r["snapshot"]) for r in records}) == run["lean_invocation_failures"] == 16,
          "failed invocations")
    check(sorted(Counter(r["diagnostic"] for r in records).values()) == [1,1,1,1,6,7], "recurrences")
    check(sum(data["bible_groups"].values()) == 19225, "target inventory")
    check(sum(data["bible_groups"][g] for g in ("Bible","Quotations","Canon","Register")) == 17374,
          "first selection")
    check(sum([35811,23213,7957,35809,35761,35589]) == 174140, "verses")
    check(20042+61751 == 81793 and 8749+3503 == 12252 and 81793+12252 == 94045, "paragraphs")
    areas = [400**2 * 60**i for i in range(6)]
    check(areas == [160000,9600000,576000000,34560000000,2073600000000,124416000000000],
          "areas")
    check(areas[-1] == areas[2]*60**3 and not 0 < 60*0, "pot lid")
    check([sum(0 <= n <= 9 for n in range(t,t+12,3)) for t in [0,1]] == [4,3], "fleet")
    check([sum(t < d for d in [4,6,12]) for t in [0,4,6,12]] == [3,2,1,0], "night")
    for inclusive in [False, True]:
        rows=[[t<d or (inclusive and t==d) for d in [4,6,12]] for t in [0,4,6,12]]
        check(all(row==sorted(row) for row in rows) and rows[2][1]==inclusive,"midnight test")
    tm=sorted(ledger("talmud-batches"),key=lambda r:float(r["seconds"]))
    check(len(tm)==2104 and sum(int(r["targets"]) for r in tm)==108090,"Talmud timings")
    check(tm[0]["batch"]=="VerifiedTalmud.WorldAsALidForGehenna-lemmas","fastest batch")
    check([float(r["seconds"]) for r in [tm[0],tm[-3],tm[-2],tm[-1]]]==[7,132.6,137.9,143.5],"timings")
    check(statistics.median(float(r["seconds"]) for r in tm)==35.2,"Talmud median")
    bible=ledger("bible-main")
    check(len(bible)==164 and sum(int(r["targets"]) for r in bible)==17374,"Bible timings")
    args=[r for r in bible if r["batch"].startswith("arguments-")]
    check(len(args)==137 and statistics.median(float(r["seconds"]) for r in args)==33,"Bible median")
    main=data["bible_main"]
    check(sum(sorted(int(r["archive_bytes"]) for r in args)[:60]) < main["water_report_bytes"],"water report")
    ends=main["steps"]
    n=main["targets"]-ends[0]["passed"]
    check(n==60 and round(n*ends[0]["seconds"]/ends[0]["passed"])==main["first_60_estimate"],"estimate")
    check(ends[-1]["seconds"]-ends[0]["seconds"]==main["last_60_observed"],"tail")
    print("Checked the incident tally, batch timings, counts and arithmetic examples.")

def git(repo,*args):
    return subprocess.check_output(["git","-C",str(repo),*args])

def talmud(repo):
    folder = repo / "AnTT"
    verify_batches(folder,["talmud-batches"])
    idx = read(folder/"theorems.json")
    compare_reports(repo, "talmud", idx)
    printed = (root/"book/06-the-second-reading.md").read_text().split("```text\n")[1].split("```")[0]
    original = (folder/idx["Talmud.Shema.onTime_mono"][1]).read_text()
    check(" ".join(printed.split()) in " ".join(original.split()), "Shema proof body")
    registered = [r["theorem"] for f in (repo/"statements").glob("*.json") for r in read(f)]
    check(set(registered) == idx.keys() and len(registered)==108090, "Talmud register")
    check(len({row[1] for row in idx.values()})==50354, "Talmud source locations")
    check(Counter(v[3] for v in idx.values()) ==
          {'"Prim.Axiom.lem"':79818,'"Prim.Axiom.lem", "ml.Base.Choice.eps"':28270,'none':2}, "axioms")
    check({n for n,v in idx.items() if v[3]=="none"} ==
          {"Talmud.FieldVegetables.same_years","Talmud.InscribedStones.successful_copy"},"two exceptions")
    batches = [len(read(p)["targets"]) for p in (folder/"batches").glob("*.json")]
    check((len(batches),min(batches),statistics.median(batches),max(batches)) == (2104,2,50,99), "batches")
    check(len(list((folder/"sources").rglob("*.antt")))==50554 and len(read(folder/"packs.json"))==22287,
          "source storage")
    path="VerifiedTalmud/WorldAsALidForGehenna.lean"
    old=git(repo,"show",data["talmud_base"]+":"+path).decode()
    new=(repo/path).read_text()
    for n in ("textualCase","consequence"):
        claim=lambda s:s.split("theorem "+n,1)[1].split(":= by",1)[0]
        check(claim(old)==claim(new), n)
    check(old.split("theorem textualCase")[0]==new.split("theorem scale2")[0], "word list and definitions")
    before=read_from_git(repo,"d22f7d206a307632a41fdbc45bc66fc33e2f2582","AnTT/theorems.json")
    moved=[row[1] for n,row in before.items() if row[1]!=idx[n][1]]
    check((len(moved),len(set(moved)))==(844,265),"promoted sources")
    print("Checked the Talmud register, batch distribution, axiom reports and unchanged claims.")

def read_from_git(repo,rev,name):
    return json.loads(git(repo,"show",rev+":"+name))

def bible(repo):
    if (repo/"AnTT/theorems.json").is_file():
        check_bible_replay(repo)
    brothers = (repo/"Versions/Readings.lean").read_text().splitlines()
    check("theorem brothers" in brothers[333] and "passed (rule _ stature)" in brothers[336],
          "Psalm 151 and the inferred brother")
    sea = (repo/"Canon/Books/B1Ch.lean").read_text().splitlines()[704]
    check("Solomon made the brazen sea" in sea and "1Ch.18.8" in sea
          and "Solomon’s Sea" in sea and "Seas & shores" not in sea, "the basin in Chronicles")
    trial_data = read(root/"evidence/martini.json")
    for module,h in trial_data["inputs"].items():
        check(digest(repo/(module+".lean")) == h, module)
    text = (repo/"Versions/it/BPsa.lean").read_text()
    check(text.count(martini.CELL) == 1 and text.splitlines()[359] == martini.CELL, "Italian cell")
    for r in trial_data["trials"]:
        cell = martini.CELL.replace("Leone,",r["word"]+",").replace("(21,22)",f"(21,{r['douay'][1]})")
        check(martini.digest(text.replace(martini.CELL,cell)) == r["sha256"], r["trial"])
    paths = git(repo,"ls-files","-z","--","*.lean","statements.json","quotations.json",
                "lean-toolchain","lakefile.toml").decode().split("\0")
    hashes = {p:digest(repo/p) for p in paths if p}
    check(hashlib.sha256(json.dumps(hashes,sort_keys=True).encode()).hexdigest()==data["bible_snapshot"],
          "Bible snapshot")
    groups=Counter()
    for p in hashes:
        if p.endswith(".lean"):
            count=len(re.findall(r"^theorem\s+",(repo/p).read_text(),re.M))
            if count:
                groups[p.removesuffix(".lean").split("/")[0]]+=count
    check(groups==data["bible_groups"],"Bible group counts")
    card = (repo/"Citations/Directory.lean").read_text().splitlines()[2496]
    sword = "shared_WeaponsInTheMessianicAge_paragraph13_33"
    check(sword in card and "Shabbat 63a:12–13" in card and
          read(repo/"Citations/Douay.json")["Psa.45.4@0+7"]==["Psa.44.4","Psa.44.5"], "sword card")
    quotes = (repo/"Quotations.lean").read_text().splitlines()
    check(sword in quotes[26724] and "paragraph13.drop 33).take 7" in quotes[26726] and
          " ".join(json.loads(quotes[26722].split(" := ")[1]))=="חגור חרבך על ירך גבור הודך והדרך",
          "Hebrew words of Psalm 45")
    directory = (repo/"Citations/Directory.lean").read_text().splitlines()
    repeated = "shared_YishmaelAndAkivaOnTheRepeatedQuestion_words_8"
    check("def citationsNum" in directory[1126] and repeated in directory[1126+97] and
          "Chullin 17a:6" in directory[1126+97] and repeated in quotes[22128] and
          " ".join(json.loads(quotes[22126].split(" := ")[1])[:4])=="הצאן ובקר ישחט להם" and
          "words.drop 8).take 4" in quotes[22130], "card 97 and Numbers 11:22")
    verse = (repo/"Canon/Books/BNum.lean").read_text().splitlines()[480].split('"')[1]
    check(verse in (root/"book/14-the-clock.md").read_text(), "Douay quotation on the fish")
    english = (repo/"Canon/Books/BPsa.lean").read_text().splitlines()
    check("Gird thy sword upon thy thigh, O thou most mighty." in english[824] and
          "With thy comeliness and thy beauty set out, proceed prosperously, and reign." in english[825],
          "two verses of the Douay Psalter")
    lev=(repo/"Citations/Directory.lean").read_text().split("def citationsLev :",1)[1].split("theorem pairedLev",1)[0]
    lists = re.findall(r"^def citations(\w+) : List Citation := (.*?)^theorem paired",
                       (repo/"Citations/Directory.lean").read_text(), re.M | re.S)
    check([dict(book=k, entries=v.count("excerpt%")) for k,v in
           sorted(lists, key=lambda r:(-r[1].count("excerpt%"),r[0]))] ==
          read(root/"evidence/citation-limits.json")["lists"], "citation frequency by book")
    entries=[s for s in lev.splitlines() if "excerpt%" in s]
    check(len(entries)==544 and "Eruvin 96b:7" in entries[0] and ".«Lev»,1,2" in entries[0]
          and "Bekhorot 31b:18" in entries[-1] and ".«Lev»,27,33" in entries[-1], "Leviticus register")
    bible_history.indices(repo)
    crossings.compare(repo)
    entries=read(repo/"statements.json")
    lean = dependencies.lean("bible")
    check(all(lean[r["theorem"]][1] == (", ".join(r["axioms"]) or "none") for r in entries),
          "Lean axiom reports in the Bible argument register")
    first_proof = (root/"evidence/Frogs.lean").read_text().split("namespace Workshop\n")[1]
    check(first_proof.split("theorem frogsByCases")[0].strip() in (repo/"Bible/Nile.lean").read_text(),
          "first proof about frogs")
    dreams = first_proof.split("theorem twoDreams ")[1].split("\n\n")[0]
    check("theorem twoDreams "+dreams in (repo/"Bible/Nile.lean").read_text(),"two dreams")
    nile = [r for r in dependencies.rows("bible") if r["theorem"] == "Bible.Nile.frogs"]
    check(len(nile) == 1 and nile[0]["other_items"] == 8 and nile[0]["native_items"] == 0
          and nile[0]["batch"]=="arguments-Bible.NeighborsAndElders","released frogs")
    indexed={e["theorem"]:e["proof"]for e in entries}
    proofs={}
    for p in (repo/"Bible").glob("*.lean"):
        for n,b in re.findall(r"^theorem (\w+) (.*?)(?=\n\n|\Z)",p.read_text(),re.S|re.M):
            proofs["Bible."+p.stem+"."+n]="theorem "+n+" "+b
    check(indexed==proofs and len(entries)==len(proofs)==13539,"printed argument declarations")
    for change in read(root/"evidence/ruth.json")["moves"]:
        n=change["later"]
        check(hashlib.sha256(change["body"].encode()).hexdigest()==change["sha256"],n)
        check(proofs["Bible.Ruth."+n]=="theorem "+n+" "+change["body"],n)
        check(": Bool)" in proofs["Bible.Ruth."+change["former"]].splitlines()[0],change["former"])
    q=read(repo/"quotations.json")
    esther = [r for r in q if "EstherInTheHouseOfIdols" in r["theorem"]]
    check([(r["hebrew"],len(r["words"])) for r in esther] ==
          [("Psa.22.2",4),("Psa.22.21",6),("Psa.22.22",3)], "Esther's Psalms")
    check(all(r["source"]=="Megillah 15b:7–8" and r["links"]==[
          "Talmud.EstherInTheHouseOfIdols.textualCase","Talmud.EstherInTheHouseOfIdols.consequence"
          ] for r in esther), "Esther's Talmud references")
    check(len(q)==3472 and len({r["hebrew"] for r in q})==2422, "quotation records and addresses")
    check(sum("abbreviation" in r for r in q)==62,"abbreviations")
    links=[s for r in q for s in r["links"]]
    check((len(links),len(set(links)))==(6965,5014),"quotation dependencies")
    lengths=[len(r["words"]) for r in q]
    check((min(lengths),lengths.count(3),max(lengths))==(3,993,27),"quotation lengths")
    if (repo/"AnTT"/"theorems.json").exists():
        folder = repo/"AnTT"
        verify_batches(folder, ["bible-main","bible-extra"])
        check(citation_copies.from_release(folder) == read(root/"evidence/citation-copies.json"),
              "four directory files in the public release")
        for label,proofs in read(root/"evidence/reader-proofs.json").items():
            batch = read(folder/"batches"/(label+".json"))
            check(proofs["checked"] == batch["verdict"]
                  and proofs["archive_sha256"] == batch["archive_sha256"]
                  and proofs["parallel_kernels"] == batch["parallel_kernels"],
                  label + " original archive, kernel times and verdict")
            check(all(batch[k]==proofs[k] for k in ("proof_repairs","citation_proofs","task_memory"))
                  and all(batch["repair_tools"][k]==v for k,v in proofs["scripts"].items()), label)
        report = read(root/"evidence/statement.json")
        manifest = read(folder/"batches"/(report["batch"]+".json"))
        record = report["source"]
        _, sha = manifest["files"][record["path"]]
        check(sha == record["sha256"] and manifest["archive_sha256"] == report["archive_sha256"],
              "citation directory revision")
        content = batch_source(folder, manifest, record["path"])
        check(len(content)==record["bytes"] and b"citations_lev =" in content, "citation directory")
        first = read(folder/"batches/arguments-Bible.FirstJohn.json")
        signature = read(root/"evidence/first-john/observation.json")["list_signature"]
        check(signature.encode() in batch_source(folder,first,"src/Init/Prelude.antt"),
              "List.cons in the checked source")
        index = read(folder/"theorems.json")
        compare_reports(repo, "bible", index)
        def declaration(name, line, width):
            _, p, sym, _ = index[name]
            lines = (folder/p).read_text(encoding="utf-8").splitlines()
            check(lines[line-1].startswith("pub "+sym+" :"), (name, line))
            return lines[line-1:line-1+width]
        shore = declaration("Bible.Canon.basin_is_not_shore",1569,5)
        check("solomon’s_sea" in shore[1] and "seas_&_shores" in shore[3]
              and shore[-1].endswith("→ ⊥)"), "kept out of the second list")
        siblings = declaration("Bible.Versions.Readings.brothers",978,4)
        check("passed (rule brother stature')" in siblings[3], "name supplied in AnTT")
        for name, line in [("Nile.frogs",165),("FirstJohn.light",99),
                           ("SirachChoices.choice",296),("TwoSamuelMighty.according",1459)]:
            declaration("Bible."+name,line,1)
        check(len(index)==sum(groups.values()), "Bible AnTT coverage")
        paths = {v[1] for v in index.values()}
        packs = read(folder/"packs.json")
        check(len(paths) == 1485 and all(p.startswith("sources/src/") for p in paths)
              and len(list((folder/"sources").rglob("*.antt"))) == 4233
              and len(packs) == 20343 and len({v[0] for v in packs.values()}) == 132,
              "direct locations and packed alternatives")
    print("Checked the Bible source snapshot, inventory and quotation analysis.")

def shared(bible_repo, talmud_repo, imported):
    check(git(imported,"rev-parse","HEAD").decode().strip()==data["talmud_imported_by_bible"],"dependency revision")
    sword = (imported/"VerifiedTalmud/WeaponsInTheMessianicAge.lean").read_text()
    paragraph = [json.loads(l.split(" := ")[1]) for l in sword.splitlines()
                 if l.startswith(("def paragraph12 ", "def paragraph13 "))]
    check(list(map(len,paragraph))==[31,40] and
          " ".join((paragraph[0]+paragraph[1])[64:71])=="חגור חרבך על ירך גבור הודך והדרך" and
          "words.drop 64).take 7" in sword and sword.count("if p = «")==7, "two starting places for the sword")
    repeat = (imported/"VerifiedTalmud/YishmaelAndAkivaOnTheRepeatedQuestion.lean").read_text()
    raw = json.loads(repeat.splitlines()[5].split(" := ")[1])
    words = [re.sub("[^א-ת]","",w) for w in raw]
    got = [i for i in range(len(words)) if words[i:i+4]=="הצאן ובקר ישחט להם".split()]
    record = read(root/"evidence/positions.json")
    check(got==record["positions"]==[8,16] and record["akiva"]==14 and words[14]=="עקיבא" and
          got[0]+4<=14<got[1] and words[10]!=words[20] and words[11]==words[21]=="להם",
          "the repeated question in Chullin")
    def imports(path):
        return set(re.findall(r"^import\s+(VerifiedTalmud\.[\w.]+)",path.read_text(),re.M))
    def path(m):
        return Path(m.replace(".","/")+".lean")
    todo=set()
    for f in git(bible_repo,"ls-files","-z","--","*.lean").decode().split("\0"):
        if f:todo.update(imports(bible_repo/f))
    graph={}
    while todo:
        name=todo.pop()
        graph[name]=imports(imported/path(name))
        todo.update(graph[name]-graph.keys())
    # The two special registers also name Damages, Payment, Muad, Attribution,
    # KalVachomer and Shema. Derive the actual target modules from the index.
    names=read(talmud_repo/"AnTT"/"theorems.json")
    counts=Counter(loc.removeprefix("sources/src/").removesuffix(".antt").replace("/",".")
                   for _,loc,_,_ in names.values())
    targets=set(graph)&counts.keys()
    same={m for m in graph if digest(imported/path(m))==digest(talmud_repo/path(m))}
    def compatible(m):
        return m in same and all(compatible(n) for n in graph[m])
    reusable={m for m in targets if compatible(m)}
    observed=dict(imports=len(graph),identical_text=len(same),target_modules=len(targets),
                  identical_target_text=len(same&targets),identical_closures=len(reusable),
                  targets_in_matching_closures=sum(counts[m] for m in reusable))
    check(observed==data["shared"], f"overlap {observed}")
    print("Matched the import graph and the two unchanged closures.")

if __name__=="__main__":
    parser=argparse.ArgumentParser(description=__doc__)
    for opt in ("bible","talmud","imported"):
        parser.add_argument("--"+opt,type=Path)
    a=parser.parse_args()
    local()
    if a.talmud:talmud(a.talmud)
    if a.bible:bible(a.bible)
    if a.imported:
        if not a.bible or not a.talmud:parser.error("--imported needs both source checkouts")
        shared(a.bible,a.talmud,a.imported)
