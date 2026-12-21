# Reading the records

[Live run](live-run.json) transcribes the 17 source diagnostics from 16 unsuccessful Lean invocations observed by the Bible follower before the final selection. Each occurrence has its own snapshot identifier and the digest of the file that provoked the diagnostic. A snapshot may include work between commits. These are observations from the conversion session, not a history of every edit. The files in those temporary states are not part of the public book.

[Measurements](measurements.json) records the versions and selected counters used in the narrative. A duration belongs to its own timed stage. The two large-index figures for each imported theorem are taken from the translator’s per-item timing output. The timings are observations from concurrent jobs. They are unsuitable as comparative benchmarks.

Run the arithmetic and incident checks with Python 3.11 or newer.

```sh
python3 scripts/audit.py
```

## Reconstructing the failures

[Source states](source-states.csv) records each first appearance and change of the four files with a captured diagnostic, as seen at the start numbers in [snapshots.csv](snapshots.csv). [Repairs](repairs.json) records 19 new Lean runs. The five first failures match the six distinct source messages down to the line and column. Hurl and Appaim recur in the live log. A fresh trial with the same file digest can therefore account for several recorded occurrences.

The `observed file` rows are controls taken from the corresponding starts. Other rows are experiments in a fresh directory, using one edit or the combination indicated. The import digest covers the sorted mapping of project module names to source digests. It excludes Lean’s own library, held fixed at 4.35.0. The diagnostic text preserves the first line. An exit status of 1 records a rejected file.

To repeat the historical experiments the editors need the original trusted snapshots. [repairs.py](../scripts/repairs.py) expects their contents unpacked in directories named for the snapshot identifiers. It compiles the imported modules from source in temporary directories. The public audit checks the observations, controls and changes against one another without those private inputs.

```sh
python3 scripts/repairs.py UNPACKED evidence/snapshots.csv > build/repairs.json
cmp build/repairs.json evidence/repairs.json
python3 scripts/snapshots.py ARCHIVES --states build/source-states.csv > build/history.csv
cmp build/source-states.csv evidence/source-states.csv
cmp build/history.csv evidence/proof-comparison.csv
```

## Check the source collections

For a deeper check, point the script at clean Git checkouts of the specified versions. A full Git history of the Talmud checkout permits comparison of the original, integrated and published source maps. The imported checkout is the version named in the Bible’s Lake file.

| Input | Revision |
| --- | --- |
| Verified Talmud | [104d87572](https://github.com/firstpair/verifiedtalmud/tree/104d875724e467f272a579a858723d1e6e183a18) |
| Verified Bible, Lean input | [47c31b01](https://github.com/firstpair/verifiedbible/tree/47c31b014bdcd31ff7e5e8c7efe84ee8a9f590a5) |
| Verified Bible, same Lean input with AnTT proofs | [871e5ff1](https://github.com/firstpair/verifiedbible/tree/871e5ff16cc5a01081caace9b12b58c1e5f4f412) |
| Bible’s Talmud dependency | [448b26fa](https://github.com/firstpair/verifiedtalmud/tree/448b26fac52a38d5c1605f9d49daa2af772ae5df) |
| AnTT and bridge tools | [3237c149](https://github.com/anthropics/rattle/tree/3237c1496bb7566637d2bacf51c67d8c984d4e56) |

```sh
python3 scripts/audit.py --talmud ../verifiedtalmud \
  --bible ../verifiedbible \
  --imported ../verifiedbible/.lake/packages/VerifiedTalmud
```

Use the Bible checkout with AnTT proofs for the full audit. It contains the unchanged Lean snapshot. The earlier checkout still supports the source comparisons alone.

This compares the two Pesachim claims, the two releases’ source locations, the named Talmud register, axiom counts, batch sizes, Bible snapshot, theorem groups, quotation lengths, named dependencies and shared import closures. It reads the local collections and never changes them. It does not rerun the kernels or certify that a model captures every aspect of a passage. Use the verified repositories’ replay instructions to check proof terms.

## Reading the clock

The [Talmud table](talmud-batches.csv) contains all 2,104 accepted batches, including the revised pair from Pesachim. The [Bible main table](bible-main.csv) contains 164 batches covering the first 17,374 names. The three progress observations near the end of that run are in [measurements.json](measurements.json). The queue count excluded jobs already running.

The [second selection](bible-extra.csv) adds 1,851 names in 95 batches. [The clock](bible-clock.json) records the two start times, the last observation by each dispatcher and the modification time of each original `verified.json` on the worker, in UTC. We matched each timestamp to its original ZIP digest. The second dispatcher had counted 1,744 successes at its last poll. The last two receipts were made separately after repairing generated helpers. Intervals measured from the two starts overlap. The interval from the earlier start to the last receipt includes the time spent on the unsuccessful attempts and repairs for this edition.

Each row describes **one successful batch**. Ordinarily the timer starts before creating the attempt directory, after Lean compilation. It includes export, translation, checking, statement reports and making and hashing the ZIP file. For the last two rows by time of arrival we combined the original export and translation interval, the check of the amended drafts and the recording of the archive. The first two components appear separately in the clock record. Failed attempts have no row among successful ones. The Talmud’s resource refusals appear separately in the measurements file.

The report size sums the uncompressed lengths of the individual targets’ text reports. Each includes the supporting definitions printed for that target. Two additional batch files, `eps_exists.txt` and `axioms.txt`, are excluded. The archive size is the byte length of the complete ZIP including other materials. The SHA-256 column identifies that original archive. The public collections distribute the source, verdicts and replay manifests. The raw ZIPs and the full statement dumps remain working records. The repository check can match the digest on a receipt to a published manifest. The original durations and file lengths are observations from that run.

The tables use UTF-8, a header row and decimal seconds. The last column provides a key for matching the worker record to the published batch even when a storage location changes.

## Two questions about one proof

The [Talmud](talmud-dependencies.csv.gz) and [Bible](bible-dependencies.csv.gz) tables give one line per requested theorem. They include the last line of each `--show` report in separate columns and the uncompressed length of the whole report in bytes. The Bible file covers both selections. Use the batch prefix `supplement-` to separate the second. Read them without unpacking them first.

```sh
python3 scripts/dependencies.py
python3 scripts/dependencies.py Talmud.Shema.onTime_mono Bible.TwoSamuelMighty.according
python3 scripts/dependencies.py --book bible --order bytes
```

The [report writer](https://github.com/anthropics/rattle/blob/3237c1496bb7566637d2bacf51c67d8c984d4e56/antt/crates/antt-core/src/shown.rs#L217) subtracts one from the size of the set for `other_items`. It measures `native_items` over the whole set, **including** the target. Each item taking an answer from native code counts once. The axiom column preserves the original spellings and quotation marks. An empty axiom list prints as `none`. A proof can have an empty axiom list and a positive count of items using native code.

[Fresh checks](replays.json) record the results of extracting eleven Talmud and four Bible batches, checking from empty caches and asking both kernels about the named targets. The item counts agree. The native figures in these rows come from `proved`, which prints the listings at the end of the upstream combined command.

### Two reports from one cache

The [second reading](parallel-replays.json) gives each examiner a column of its own. After a fresh elaboration we set the cache read-only, fingerprinted its contents and ran `new` and `proved` concurrently. We required success, zero omissions, the expected count and unchanged cache contents. We then asked each for the same named theorem in the same cache. To see both outputs in the [reader’s exercise](../book/15-a-readers-bench.md#a-difference-of-eighteen), run these commands from the book directory with `work` still set.

```sh
symbol=ml.VerifiedTalmud.Shema.OnTime_mono
ITEMS=10438 python3 scripts/kernel_pair.py --show-both \
  "$work/shema/cache" "$symbol" > shema.log
python3 scripts/replay_details.py shema.log "$symbol"
```

The listing digest covers the UTF-8 bytes between the newline ending the batch’s native count and the start of `-- it rests on`. It includes the definitions and the theorem’s printed type. It excludes both native counts, timings and paths. The cache fingerprint covers one local elaboration. It is used for the before-and-after comparison on that machine. Rebuilding elsewhere can change cache metadata.

The [driver](https://github.com/anthropics/rattle/blob/3237c1496bb7566637d2bacf51c67d8c984d4e56/antt/crates/antt-core/src/lib.rs#L387-L405) prints the detailed counts only from the last kernel in a combined run. The [mark attached to an item](https://github.com/anthropics/rattle/blob/3237c1496bb7566637d2bacf51c67d8c984d4e56/antt/crates/antt-core/src/direct.rs#L674-L681) records a native answer in that examination. Our comparison cannot identify which individual calls led to a difference.

[Overlapping jobs](overlap.json) compares the two pairs of identical exports and selections, their UTC file times, translator exit codes, the change in the worker’s memory limits and the successful receipts for the scheduled copies. The last terms visible in the early logs locate the jobs when the messages were printed. The memory counters cover the entire worker.

The self-contained audit compares every batch’s target count and total report length with the individual rows. With the source checkouts, it compares target names, batch assignments and axiom lists against the released maps. To repeat the original extraction in the workshop, point [read-reports.py](../scripts/read-reports.py) at the directories of verified batches. It checks the ZIP digests and omissions, reads each statement to its end and compares the printed axioms with the structured report. We sort the resulting rows by name and compress the CSV with gzip.

## The 101 names in the First John batch

The [draft counts](bible-drafts.csv) come from `translation.log` in all 259 archives. The [extraction script](../scripts/read-reports.py) with `--draft-counts` reads the items, drafts and declarations with source ranges, checks the requested names and requires empty failure and omission files. Subtract `drafts` from `with_range`. Only the First John batch received the separate instrumentation below.

The worker’s [list of 116 requests](first-john/targets.txt) begins with `Bible.FirstJohn.light`. The [observation](first-john/observation.json) records all the names outside the draft count, the signature of `List` and the SHA-256 digests of the 38 original draft files. We compared the output of [a copy of the translator with two counters added](../scripts/draft-count.py) with those files. Every digest agreed. The copy reads the selection immediately before the translator removes unneeded entries. It also prints names rejected by the original final counting predicate, returning that predicate’s value unchanged.

For each name, `slots` gives three counts for the item under that name. How many entries had it been assigned? How many were reachable from the selected results? How many survived after the pass that can put auxiliary proofs back into their users? An empty list of printed lines for an item gives `state` equal to `empty`. A field or a constructor can have a home inside a larger definition. The experiment counts entries under particular names. It does not assign a reason to each absence.

To repeat this run, first prepare the bridge tools as in [the experiment about frogs](#the-frogs-and-the-dreams). Use the pinned Bible revision, its compiled Lean objects and a fresh directory. Run these commands in Bash from the book root with `ANTT` pointing to Rattle’s `antt` directory. For the standard tools set `bridge` to the directory of the frogs experiment. For a pre-built installation, set `dump` and `overrides` to the paths of `lean-dump` and `overrides.dump`.

```sh
work=$(mktemp -d)
bridge=$PWD/river
dump=$bridge/lean-dump
overrides=$bridge/overrides.dump
names=$PWD/evidence/first-john/targets.txt
(
  cd ../verifiedbible &&
  export LEAN_SYSROOT="$(lean --print-prefix)" LEAN_STACK_SIZE_KB=200000 &&
  lake build Bible.FirstJohn Bible.FirstPeter Bible.FirstTimothy \
    Bible.Galatians Bible.GalatiansReadings Bible.GospelBoats &&
  lake env "$dump" "$work/first.dump" \
    -i Bible.FirstJohn -i Bible.FirstPeter -i Bible.FirstTimothy \
    -i Bible.Galatians -i Bible.GalatiansReadings -i Bible.GospelBoats -f "$names"
)
python3 scripts/draft-count.py "$ANTT/mathlib/tools/translate" \
  "$work/first.dump" "$overrides" "$names" "$work/count"
diff -u evidence/first-john/observation.json "$work/count/observation.json"
```

The checked source of the same declaration is in `src/Init/Prelude.antt` in the extracted batch for `Bible.FirstJohn.light`. The extra counts belong to this experiment. No instrumented translator was used to make the release.

## A statement and its directory

[The last two lines](statement.json) of the report on `Bible.Versions.Library.shared_translation` are reproduced in full, with the archive and report digests, the number of line endings, the byte counts and the name on the longest line. The title of the batch is `supplement-Variants.Search`. The entry in the original ZIP is `statements/Bible.Versions.Library.shared_translation.txt`. To measure it without holding the whole report in memory, use the following command with that archive.

```sh
unzip -p "$archive" statements/Bible.Versions.Library.shared_translation.txt |
  python3 scripts/weigh.py --count ml.Init.Prelude.List-cons-con
```

The same script accepts a file containing the plain `--show` report. Keep the final LF and use the original, unwrapped output. It counts bytes in UTF-8. The lengths of the two lines in the JSON exclude the line endings, which the chapter counts separately when adding up the total. The audit also checks the number and endpoints of the entries in the Lean directory for Leviticus.

The comparison is with `tree/src/Citations/Directory.antt` in **that same archive**, measured before compression. The book’s audit checks the SHA-256 and length against the batch manifest and source location when the proof package is present. To read those bytes in the distribution, extract the batch for `Bible.Versions.Library.shared_translation` and look in `src/Citations/Directory.antt`. Another batch may have a different copy under the same name.

## Lean and AnTT by name

The [Lean Talmud table](talmud-lean.csv.gz) and [Lean Bible table](bible-lean.csv.gz) come from a separate reading with Lean 4.35.0 and `#print axioms`. Each row identifies a theorem, the module imported to make it available, and its printed list, with line wrapping removed. We used the revised pot-lid module for both of its targets. The Bible argument comparison in [What happened to the frogs?](../book/06b-frogs.md) uses just the 13,539 arguments from the modules under `Bible.`, excluding the separate `Quotations`, `Canon` and `Register` jobs.

```sh
python3 scripts/dependencies.py --compare --arguments
python3 scripts/dependencies.py --compare --book talmud
lean -j1 -E hasSorry evidence/Frogs.lean
```

The third command runs both proofs on the identical proposition. It also checks the two new results about the switches in the browser edition. The file needs no project imports. The two new results belong to the book and are excluded from the Bible inventory.

For the full sets of printed names, run [lean-axioms.py](../scripts/lean-axioms.py) with the matching compiled Lean modules available. Here is a short check in the Talmud project.

```sh
book=$PWD
cd ../verifiedtalmud
lake env python3 "$book/scripts/lean-axioms.py" \
  "$book/evidence/talmud-lean.csv.gz" --only VerifiedTalmud.Shema
```

For the complete table, leave out `--only` and compare the results by theorem name. Run the Bible check separately, with the Talmud revision pinned in that project. A theorem can mention another publication through an import. The tables report its own list in the project where it was checked.

To follow the route through the evening rule, extract its batch as in [A reader at the bench](../book/15-a-readers-bench.md). In that batch `src/Init/Prelude.antt` has digest `2904004b1ef192e69c46bf90f3e7415ed620f1bd57b459725e76449ebdeb0f3d`. Follow the definition of `inst_le_nat` at line 501 back to `Nat-Leᵖ` at line 21. Then read `src/Base/Logic.antt` at line 22 and `src/Base/Prop.antt` at lines 32–34. Another batch’s prelude can put these definitions on different lines.

## The frogs and the dreams

The [small Lean file](Frogs.lean) includes the original proofs `frogs` and `twoDreams` from [Bible/Nile.lean](https://github.com/firstpair/verifiedbible/blob/47c31b014bdcd31ff7e5e8c7efe84ee8a9f590a5/Bible/Nile.lean). The surrounding namespace is `Workshop`. The alternative proof and the two results about the display are original to the book.

On Linux use Lean 4.35.0, a C compiler, Rust with Cargo, Python 3.11 or later and a complete checkout of [the pinned Rattle revision](https://github.com/anthropics/rattle/tree/3237c1496bb7566637d2bacf51c67d8c984d4e56). The translation uses just its AnTT project. With a new checkout next to this book, run the following from the book directory.

```sh
export ANTT="$(cd ../rattle/antt && pwd)"
(cd "$ANTT" && cargo build --release -p antt -p antt-core)
lean --version
bash scripts/translate-frogs.sh river
diff -u evidence/frog-runs.json river/observations.json
```

The [shell script](../scripts/translate-frogs.sh) builds the two bridge programs and the table of overrides, then compiles `Frogs.lean` once. If the three are installed together as `bin/lean-dump`, `bin/lean-to-antt` and `overrides.dump`, set `BRIDGE_DIR` to their absolute parent directory to use them. The output directory must be new. No Bible or Talmud checkout is needed.

The [experiment](../scripts/compare-frogs.py) passes different lists to the exporter and the translator. The [parallel driver](../scripts/check_parallel.py) runs the upstream `check.py` with one change to its final check. It starts `new` and `proved` together on a single read-only cache. Both have to pass on the same number of items. The upstream code reads the printed listings from `proved` and checks the axioms. We require an empty omission file and a report for each requested theorem. The same procedure applies to the Esther trials below.

Compare the [seven observations](frog-runs.json). The columns `other_items`, `native_items` and `axioms` always concern `Workshop.frogs`. The fields `declarations` and `items_per_kernel` concern the batch.

The declaration counts in the exporter’s log describe Lean. The seven names are the prerequisites for the bridge’s [shortening rules](https://github.com/anthropics/rattle/blob/3237c1496bb7566637d2bacf51c67d8c984d4e56/antt/mathlib/tools/translate/src/lines.rs#L17). We checked the name table of each export using the [layout at this revision](https://github.com/anthropics/rattle/blob/3237c1496bb7566637d2bacf51c67d8c984d4e56/antt/mathlib/tools/translate/src/env.rs#L361). A spelling by itself does not establish that a declaration was loaded. Adding `Eq.mp` increases the exporter’s count by one, adding the already present `Eq.mpr` leaves it unchanged, and we observe the resulting proof in each case.

We split the generated declaration before the line beginning `frogs `, fold runs of whitespace to a single space, and hash the printed type and proof separately. In `dreams` and `dreams-export-only` the two export files agree byte for byte. The two runs ask for different results. In the latter the only requested theorem is about frogs. The counts in the original collection still refer to its own 76-target batch, `arguments-Bible.NeighborsAndElders`. None of these workshop checks adds a target to that register.

## The two lions

The [six Esther trials](esther.json) use copies of the exact Lean sources. [The programme](../scripts/esther.py) checks four input digests before taking the three Psalm quotations, their verse definitions and the definition of `holds` from the Bible file. It imports the original Talmud module and asks for both of its theorems. This is an experiment on five selected results. It does not run the full Bible or modify a checkout.

Use the pinned Lean, translator and checkers from the previous section. Keep `ANTT` set. For `BRIDGE_DIR` use either the installed directory described there or the `river` directory from a fresh build of the frogs experiment. With the sources checked out as above and the Bible’s dependencies fetched, choose a new directory for the results.

```sh
ulimit -s unlimited
BRIDGE_DIR="${BRIDGE_DIR:-$PWD/river}" python3 scripts/esther.py \
  ../verifiedbible ../verifiedbible/.lake/packages/VerifiedTalmud esther-trials
diff -u evidence/esther.json esther-trials/observations.json
```

Compare `observations.json` in the new directory with the six records. The first pair must have identical exports and five identical reports. The next pair changes one word at a time, with a fresh copy of the original paragraph each time. The last pair adds a sixth theorem, `Workshop.turn`, for the narrator’s three words. Two experiments should stop with the recorded Lean errors. All the others require an empty omission list, a verdict from both kernels and an individual report for each requested name. These experiments belong to the book. They are excluded from the release counts.

In [measurements.json](measurements.json) the entries for the two extremes of the Judith batch give a theorem name, the size of its report in bytes and the number of other items named by the checker.

## The Italian Psalter

The [three Martini trials](martini.json) kept the edition, then changed the one word, then restored the word and changed only the address in the [Italian Psalter](https://github.com/firstpair/verifiedbible/blob/47c31b014bdcd31ff7e5e8c7efe84ee8a9f590a5/Versions/it/BPsa.lean#L360). The [programme](../scripts/martini.py) builds four modules from source for each trial. It checks the exact text and address at the cell itself by `rfl`. When the build succeeds it checks the pair again through `reader.texts`. No trial writes to a source checkout or to the original compiled library.

With the book directory as the starting directory and a separate checkout of Verified Bible, use

```sh
book="$PWD"
cd ../verifiedbible
lake build Versions
lake env python3 "$book/scripts/martini.py" --bible "$PWD" \
  --objects "$PWD/.lake/build/lib/lean"
```

We used Lean 4.35.0 on Linux with the checked imports of the frozen Bible. Allow room for the tables. Our first trial under a 6 GiB limit could not finish the build. We ran all three trials in a container with a 12 GiB limit and one CPU. The final diagnostic points to `decide +kernel` at [line 54](https://github.com/firstpair/verifiedbible/blob/47c31b014bdcd31ff7e5e8c7efe84ee8a9f590a5/Versions.lean#L54). The checks make no claim about the quality of Martini’s original translation.

## The two copies of Job

The [sixteen comparisons](volume-paths.json) come from two isolated `antt report` runs with an identical list of imports. The project imported the sixteen language modules from a private copy of the translator’s tree. We regenerated each module from all its draft declarations with the standard `check.write` function. One run read the original drafts, the other read the reconstructed ones. No holes were enabled. The counts refer to the sixteen modules alone. The commands shared a private cache. These are front-end diagnostics. The release check starts separately with a fresh cache and both kernels.

The [reconstruction](../scripts/volume_paths.py) is specific to the export containing `Versions` in batch `supplement-Variants.Books.BZep`. To repeat the edit on archived **original** drafts, run

```sh
python3 scripts/volume_paths.py /path/to/original/out/draft /new/directory
```

It writes sixteen JSONL files and a list of hashes. The recorded `before`, `after` and `signature` are SHA-256 digests of the UTF-8 JSON string values after decoding. The input and output digests cover whole JSONL files. Only the equality’s `term` and its dependency list `term_uses` may differ. The script checks the shapes of the two versions of the chapter and the volume, applies `translation-nat_eq` at each occurrence of the line constructor, then uses all the chapter equalities together. It adds no declaration. The original drafts remain in the working archive.

We retired the first batch check after its log reported four, eight and four refusals in three groups. The short diagnostic log names only some of them. The isolated reports identify all sixteen. The [translator code](https://github.com/anthropics/rattle/blob/3237c1496bb7566637d2bacf51c67d8c984d4e56/antt/mathlib/tools/translate/src/twin.rs) explains why twins arise. Which part of the translator lost those particular comparisons remains an open question.

## The seven slips

[The memory record](citation-limits.json) matches the `proved` kernel’s seven `not checked` lines to [the thirty-nine quotation lists](https://github.com/firstpair/verifiedbible/blob/47c31b014bdcd31ff7e5e8c7efe84ee8a9f590a5/Citations/Directory.lean). The first run on the amended drafts retained every requested declaration. The `new` kernel checked 4,116 modules. The `proved` kernel reported seven per-task memory limits and the combined command exited with status 3. We counted this as a failed attempt.

For the next run we compared all 4,016 files under `out`, including the two TSV files. The recorded digest is SHA-256 over the concatenation, in sorted relative path order, of each lowercase SHA-256 digest, two spaces, the path starting with `out/`, and a newline. Both passes used one task at a time, a step limit of 500,000,000 and the same arguments to `check.py`. The per-task memory allowance went from 6 GiB to 30 GiB. The latter is an allowance, not a measurement of peak use.

We stopped that fresh run before it reached the kernels. A separate attempt using `antt-core --kernel proved` on the earlier cache with the raised per-task limit stopped at the process limit of 28,569 MiB. Neither attempt tells us whether the older proof would fit in 30 GiB per task on a larger machine.

## Trying the proof for Leviticus

The [Leviticus experiment](leviticus.json) compares two runs of `check.py` with the sole requested name `Bible.Citations.citationsLev.nat_eq`. Each had its own empty cache. We supplied the original and revised sets of seven list proofs to the two runs. Only Leviticus was selected. Among 4,090 files under `tree/src`, only `Citations/Directory.antt` changed. Its size increased by the exact difference between the two proof lengths. The first run in the table is the control. We ran it after the successful trial.

Try the reconstruction with the [original term](leviticus-term.txt.gz) from the eighty-name translation. Its declaration appears separately in the JSON. The compressed file contains the UTF-8 definition exactly as the translator wrote it, with no final newline. In the repository root run

```sh
python3 - <<'PY'
import gzip, hashlib, json
from pathlib import Path
from scripts.citation_paths import flatten

trial = json.loads(Path("evidence/leviticus.json").read_text())
old = gzip.decompress(Path("evidence/leviticus-term.txt.gz").read_bytes())
new = flatten(old.decode(), trial["entries"]).encode()
for name, proof in [("before", old), ("after", new)]:
    assert hashlib.sha256(proof).hexdigest() == trial[name]["proof"]
    print(name, len(proof))
PY
```

The two lengths are 5,166,520 and 5,700,088 bytes. This exercise tests the reconstruction. It uses the digests from the kernel runs. The [list script](../scripts/citation_paths.py) can also read an entire old draft directory and produce a new `Citations.Directory.jsonl` alongside the seven pairs of digests.

The third arrangement in the chapter was an independent test in the eighty-name tree, keeping all the original shared bindings before the list. We changed the same seven comparisons, ran `antt report`, and checked the resulting cache with the `proved` kernel at 6 GiB. This used the rest of the earlier cache and checked 168,228 items. Only the two runs in the table isolate Leviticus. The alternative arrangement was never used in the release.

The maritime batch uses the `--maritime` option of [the volume script](../scripts/volume_paths.py). The original diagnostic records the hash of its first version. The field `regenerated_with` names the version that handles both batches. On the earlier export this version reproduced the original sixteen repairs byte for byte.

The [maritime comparison](maritime-paths.json) follows the same procedure for eighteen volumes. On this export the initial full run reached `Citations.Directory` in its second group. The log reported a type mismatch at `Bible.Citations.citationsNum.nat_eq`. We stopped that attempt. The count of eighteen comes from running the volume imports separately, with one refusal in each. We wrote each revised volume again from the fresh drafts and checked that its bytes agreed with the corresponding file in the complete check.

## A difference of one, twice

[Four directories](citation-copies.json) compares the file `src/Citations/Directory.antt` from four different exports of the same Lean snapshot. The first three appear in [The proof behind the link](../book/12-the-last-mile.md#a-difference-of-one). The [sword on the eighty-second card](../book/14-the-clock.md#the-sword-on-the-eighty-second-card) supplies the fourth. Byte counts use the uncompressed source. A name is the identifier immediately after `pub` at the start of a declaration, including an abbreviated definition. Names are unique within each file. For each set of names the digest uses lexicographic order and a newline after every name. The first and last differences of one are set differences. At each step the earlier set is contained in the later one.

The [reader proofs](reader-proofs.json) preserve the original and revised proof digests and the unchanged signatures from the two long exports. Fourteen of the volume proofs have the same name, signature and both proof digests in the two exports. The whole draft files need not match. The seven list proofs deal with the same 2,312 positions in each export.

The [recount](../scripts/citation_copies.py) reads the reconstructed proofs directly. It recovers the ordered list of cards from the 544, 441, 309, 292, 287, 247 and 192 uses of the constructor `cons_row` in their respective proofs. A card is stationary if the printed proof reuses a common term, with no application to `one_list` at that position. We compare ordinals starting at one. The only change of status is position 82 in the Psalms. This test says nothing about the number of other differences in spelling, local names, helper order or proof structure. The script finds the sword independently by the name of the quotation proof. For the card digest it takes the exact bytes between two consecutive constructor lines, excluding both lines. It records the references, the distinct locally mentioned auxiliary numbers and applications of the twin of `inPassage` in that part of each term.

Check the starting positions against the [pinned Talmud file](https://github.com/firstpair/verifiedtalmud/blob/448b26fac52a38d5c1605f9d49daa2af772ae5df/VerifiedTalmud/WeaponsInTheMessianicAge.lean). The section of the proof that identifies the words starts 64 words into the concatenation of paragraphs 12 and 13. The quotation names paragraph 13 alone. Adding the length of paragraph 12 to its offset gives 31 + 33 = 64.

## The repeated question

[Card 97](../book/14-the-clock.md#a-question-asked-twice) belongs to the maritime export of the Numbers list. There are two levels of evidence in [the record](positions.json).

* Under `isolated` are three fresh `check.py` runs with the sole requested name `Bible.Citations.citationsNum.nat_eq`. Each starts from 10,313 declarations. The original translator’s proof and the first attempt to reconstruct the list each lose that declaration. The third run, with the comparison of positions in place, keeps every declaration and reaches both kernels.
* Under `directory` are the front-end experiments on the isolated `Citations.Directory` module. They use `antt report`, one job, a shared experimental cache, a limit of 6 GiB per task and 500,000,000 steps. The counts 3,539 and 3,540 refer only to that module. The same final module was checked with a fresh cache in the third run above.

The [saved term](numbers-term.txt.gz) is the first reconstruction, which produces `BoundaryMismatch` at the second endpoint. The [repair](../scripts/numbers_path.py) is specific to the symbols in that export. It moves the length and both ends of the list along the existing `hits-nat_eq` proof. For each use it changes the target expression and the expression giving its path. The generated proof’s dependency list gains references to `hits-nat` and `hits-nat_eq`. Neither is a new declaration. The [three controls](../scripts/positions.py) undo one pair of edits at a time. Run `python3 scripts/audit.py` to rebuild all four terms and compare their digests with the records.

To reconstruct from the complete maritime drafts, use the list script first. Supply its output to the second command. Each output directory must be new.

```sh
python3 scripts/citation_paths.py /path/to/original/out/draft lists
python3 scripts/numbers_path.py lists positions
```

The second output is the final directory draft. The separate volume repairs are still needed. The book’s release checks use all the declarations of the complete batches with their requested targets and the original per-task limits.

## Running the kernels together

[Four readings of the clock](kernel-times.json) refer to the accepted, isolated Numbers proof above. The first is the difference between two whole-second messages from the upstream driver. Its `--kernel both` loop ran `new`, then `proved`. The three later readings are wall times for separate processes on one frozen set of checked files. For a trial subtract each start from its own end. The enclosing command includes hashing, changing permissions and restoring them. The clock readings are Unix seconds.

The input was the same 4,211 modules in all three replays. The cache digest uses SHA-256 of a JSON list in sorted path order with each entry holding a relative path and its file digest, or null for a directory. The check ran with the natural-number extension, the same three permitted axioms, 6 GiB per task, 500,000,000 steps and 1,073,741,823 arena nodes. The `proved` process printed `ml.Base.Choice.eps_exists` and `ml.Citations.Directory.citations_num-nat_eq`. Its complete output, starting with `kernel: proved` and ending with `passed` and a newline, matched the corresponding part of the first run. The individual target’s file in [positions.json](positions.json) excludes the header, axioms, choice lemma and final verdict.

The processor quotas were 0.95, 2, 4 and 5 cores respectively. The last trial allowed six worker threads to share five cores. Other jobs shared the virtual machine. We report one observation in each configuration. The comparison changes both scheduling and processor allocation. It cannot estimate the gain from either change alone. The [Talmud runner](https://github.com/firstpair/verifiedtalmud/blob/e1d601e05098562690584c2c913fbd828dc2dcc5/AnTT/check.py) supplied the method.

For the [last two batches](reader-proofs.json) the front end completed all its passes on the corrected drafts. We paused the automatic sequential kernel command, kept its input cache, then ran the two kernel commands separately on that cache at the same time. We retired the paused command after validating both independent results. Its interruption is excluded from the verdict. The records show start and end times in Unix seconds, exit codes, worker counts and cache digests. Both processes saw every module. Only `proved` wrote the full statement listings, as in a combined run. Consequently the time difference includes printing and does not measure a difference in kernel speed alone.

### Checking the released Bible from empty caches

Could a reader check every proof from the files on GitHub? We tried it with [Verified Bible at 871e5ff1](https://github.com/firstpair/verifiedbible/tree/871e5ff16cc5a01081caace9b12b58c1e5f4f412/AnTT). The original translation had produced two kinds of evidence. Each kernel could say whether the proof passed, and the printer could tell us which statement we had checked. This time we asked for the verdicts alone. The test began with the released AnTT files. It skipped the Lean export, the translation and the long statement listings.

The [receipts](bible-replay.jsonl) give one result for each of the 259 batches. Their 19,225 target names occur once each across the manifests. Each kernel checked 3,349,513 items across those batches. A shared dependency gets counted again each time it appears. To compare a receipt with the public source, use its `sha256` for the batch manifest. The `cache_sha256` in the [timings](bible-replay-times.jsonl) identifies the single read-only cache shared by the two processes in that run. We sorted both files by batch name.

To check the records from this repository without running proofs, use

```sh
python3 scripts/overlap.py
```

With a checkout of the linked revision next door, add `--bible ../verifiedbible` to compare the manifests and memory limits. To run the proofs, follow the [Linux setup instructions](https://github.com/firstpair/verifiedbible/blob/871e5ff16cc5a01081caace9b12b58c1e5f4f412/AnTT/README.md). Our run had a quota of seven CPU cores, a 41 GiB container limit and the AnTT library at `/opt/antt`. We used this command in the **Verified Bible** checkout.

```sh
python3 -B AnTT/check.py --all --jobs 3 --elab-workers 1 \
  --parallel-kernels --timing > fresh.jsonl 2> fresh-timing.log &&
python3 -B AnTT/check.py --compare fresh.jsonl &&
python3 ../behind-the-scriptures/scripts/overlap.py --bible . \
  --receipts fresh.jsonl --times fresh-timing.log
```

The runner allowed three smaller batches at once, with one worker per kernel. It took the nine batches of at least 70,000 items singly, with three workers per kernel. In the `indexes-Canon.Books.BWis` batch, `new` took 49.9 seconds and `proved` took 69.0. Their intervals overlapped for 49.9 seconds. The two kernel calls therefore occupied about 69 seconds of wall time together. Preparing the cache had already taken several minutes.

[The timing check](../scripts/overlap.py) subtracts the later start from the earlier finish in each pair. All 259 differences were positive. The times in Unix seconds bracket the kernel calls. They exclude the front end and the cache comparisons. Different batches can overlap with one another, so adding up the intervals cannot tell us the elapsed time of the run or how long a serial run would have taken.

## Three maritime reports

[Three reports](three-reports.json) preserves the final counts, lengths and SHA-256 digests of three `proved` listings and the four lines left from the first after removing all complete lines shared by the three. The [script](../scripts/three_reports.py) reads the original ZIP for `supplement-Editions.he.BZep`, or its `statements` directory. We ran the comparison on both copies and compared the results byte for byte.

```sh
python3 scripts/three_reports.py "$archive" > three.json
diff -u evidence/three-reports.json three.json
```

Each key is a byte length and a SHA-256 digest of a full line including its newline. For each key take the smallest of its three counts. Subtract that many copies from each report. For repeated lines we remove the earliest available copies first. The comparison ignores ordering between the three files. It does not estimate repeated computation. In the first listing two of the four lines left over give the type and body of `Translation-version`. We checked separately for the two declaration lines in the other listings.

The [public replay](../book/15-a-readers-bench.md#a-clean-desk) normally omits the large printouts. To ask for one, extract the corresponding maritime batch with `AnTT/replay.py` and use the translated name from its index. A saved full kernel transcript contains headers and other information outside the individual report. [The upstream driver](https://github.com/anthropics/rattle/blob/3237c1496bb7566637d2bacf51c67d8c984d4e56/antt/mathlib/tools/check.py) writes each requested listing separately. The three working files alone occupied 6,107,150,759 bytes.

## The moving register

The [sequence of starts](snapshots.csv) gives each worker dispatch a consecutive number. A repeat of a snapshot is a separate start. The final snapshot starts at 174. A zero in the superseded column says only that the log did not record supersession for that start. Output streams can interleave. We counted the phrase `Already verified` anywhere in the output. Requiring a line break before it loses fifteen occurrences.

- [Source ahead of register](register.csv) lists all 471 module comparisons in which the named selection differed, with the names found only in the source. These were temporary observations.
- [Text comparison](proof-comparison.csv) counts the register’s Bible arguments at each start against the exact source declaration text in the matching archive. The source count excludes quotations and auxiliary registers. The script uses the register writer’s textual separation of a statement from its proof. This is a comparison of strings, including internal white space. A change need not be mathematically significant.
- [Statement differences](statement-differences.csv) gives each affected name and the starts at which the printed statement differed. No name in the register was missing from the source at any of these starts. At the last start every full argument declaration matched.
- [Four arguments in Ruth](ruth.json) preserves the text carried from four old names to four new ones between starts 55 and 56. The audit compares it with the public Lean source. The old register still had the earlier descriptions through start 62.
- [Warning locations](warnings.csv) folds identical warning headers, including path, line and column. It covers the log of the main Bible follower, including the imported sources. Multiple observations of a warning can refer to one line of unchanged text.

The editors can repeat the archive comparison using `python3 scripts/snapshots.py DIRECTORY`, with the original tar files named after the snapshot identifiers. A public checkout can check the derived tallies, the four matching proof bodies and the final text independently using the audit instructions above. The unpublished intermediate files are not recoverable from a Git commit or a digest.

## What the book count can establish

[The book small enough to lose](../book/03-whole.md#the-book-small-enough-to-lose) follows [the traditional grouping of the Tanakh](https://www.chabad.org/library/article_cdo/aid/4269745/jewish/What-Is-In-Tanakh.htm) and the order of the Catholic collection in [Verified Bible](https://github.com/firstpair/verifiedbible/blob/47c31b014bdcd31ff7e5e8c7efe84ee8a9f590a5/Canon/Kinds.lean#L157). The grouping is supplied by the editor. This check reads the actual Hebrew and Aramaic volumes. It compares identifiers after expanding the groups and ignoring order. The seven extra identifiers witness strict inclusion in the Old Testament at this level. The check makes no claim of identical wording, verse boundaries, sequence or religious authority.

To repeat the check in a compiled Verified Bible checkout, run

```sh
LEAN_PATH=.lake/audit lean --stdin -DwarningAsError=true -E hasSorry <<'LEAN'
import Editions.Library
open Bible.Canon Bible.Editions
set_option maxHeartbeats 8000000
set_option maxRecDepth 8192
example :
    let torah : List (List Book) := [[.Gen],[.Exo],[.Lev],[.Num],[.Deu]]
    let prophets : List (List Book) := [[.Jos],[.Jdg],[.«1Sa»,.«2Sa»],[.«1Ki»,.«2Ki»],
      [.Isa],[.Jer],[.Ezk],[.Hos,.Jol,.Amo,.Oba,.Jon,.Mic,.Nam,.Hab,.Zep,.Hag,.Zec,.Mal]]
    let writings : List (List Book) := [[.Psa],[.Pro],[.Job],[.Sng],[.Rut],[.Lam],
      [.Ecc],[.Est],[.Dan],[.Ezr,.Neh],[.«1Ch»,.«2Ch»]]
    let groups := torah ++ prophets ++ writings
    let titles := groups.flatten
    let ot := Book.all.take 46
    [torah.length, prophets.length, writings.length] = [5,8,11] ∧
    [torah.flatten.length, prophets.flatten.length, writings.flatten.length] = [5,21,13] ∧
    groups.length = 24 ∧ titles.length = 39 ∧ titles.Nodup ∧ Book.all.length = 73 ∧
    (Book.all.filter fun b => !(heBooks b).isEmpty) = (Book.all.filter fun b => titles.contains b) ∧
    titles.all (fun b => ot.contains b) = true ∧
    (ot.filter fun b => !(titles.contains b)) = [.Tob,.Jdt,.Wis,.Sir,.Bar,.«1Ma»,.«2Ma»] ∧
    (Book.all.drop 46).length = 27 := by
  decide +kernel
LEAN
```

## Seven stops in the Bible register

[The fish I filed under A](../book/08a-the-fish.md#where-i-began) gives seven snapshots of the argument register in December 2026. These count distinct English addresses found in `statements.json`. They measure something different from the verse texts in the canon and from the target counts of the AnTT worker. Both of the last two totals in the table can stay fixed while the proofs become available at the addresses.

The [recount](../scripts/bible_history.py) reads the commit links from the chapter, checks the local times against Git and opens the corresponding files with `git show`. Use a checkout of Verified Bible containing all seven commits, including the earliest on 15 December. The paths here and below assume that the proof checkout is a sibling of this repository.

```sh
python3 scripts/bible_history.py ../verifiedbible
```

The same script compares the names and links with the [canon](https://github.com/firstpair/verifiedbible/blob/47c31b014bdcd31ff7e5e8c7efe84ee8a9f590a5/Canon/manifest.json) and [concordance](https://github.com/firstpair/verifiedbible/blob/47c31b014bdcd31ff7e5e8c7efe84ee8a9f590a5/Concordance/manifest.json), checks the direct readings from the argument register, then counts the overlapping verses in [the stories](https://github.com/firstpair/verifiedbible/blob/47c31b014bdcd31ff7e5e8c7efe84ee8a9f590a5/Canon/Episodes.lean). The [maritime inventory](https://github.com/firstpair/verifiedbible/blob/47c31b014bdcd31ff7e5e8c7efe84ee8a9f590a5/Maritime/manifest.json) gives the six sets of figures behind 444 episode selections and 446 selected addresses. The main audit runs the index comparisons with `--bible` even on a checkout without the earlier commits.

The count of 560 replacements in 522 English verses is from one pass in the reader’s editorial records. That list has 544 instructions in 33 books. Some specify several replacements in one verse. The [English input](https://github.com/jesuslovestyler/Catholic-Bible/tree/080adc55a71f3e8a3700fcff7fc20943c530f5be) and final [Lean text](https://github.com/firstpair/verifiedbible/tree/47c31b014bdcd31ff7e5e8c7efe84ee8a9f590a5/Canon/Books) also differ for reasons outside this pass, including separate corrections to the fish and the bates. Summing every difference between the files would give a different measure.

## Following a quotation out of the water index

[Seven more by asking for less](../book/08e-seven-more.md#try-the-two-searches) gives the question. The book adds two Lean files. Both use Lean 4.35.0 against the Bible revision above and its own earlier Talmud dependency. They are separate from the AnTT release and add no entries to either register.

The [first file](Crossings.lean) reads the compiled `Citations` directory. Its theorem `carries_iff` identifies a supported quotation. The recorded words agree, the quotation check uses the named Talmud result, and one Bible reading using that result is present at every English address of the quotation. The reading carries a proof of its claim. The theorem `crossings_iff` specifies exactly when the search returns a triple of two quotations and a shared Talmud result. One quotation must be wholly inside the chosen set of verses, the other wholly outside. A quotation straddling the line is left out. The two Bible readings may differ.

The [second file](OneLetter.lean) checks three particular comparisons from the published word lists. The two Talmud discussions quote the same three words of Esther. The two words from Genesis agree in Rosh Hashanah. In Zevachim one word requires an extra vav. In Bava Batra the four agreeing words from Ezekiel end just before a similar difference. The proofs enumerate the insertion points in the individual words. They make no general rule about spelling.

Build the [Bible prerequisites](https://github.com/firstpair/verifiedbible/blob/47c31b014bdcd31ff7e5e8c7efe84ee8a9f590a5/README.md#check-from-source) through `citations.py` for the first experiment and through `editions.py` for the second. From this repository run

```sh
mkdir -p build
book="$PWD"
(
  cd ../verifiedbible || exit 1
  export LEAN_PATH=.lake/audit
  lean -DwarningAsError=true -E hasSorry "$book/evidence/OneLetter.lean" &&
    lean -DwarningAsError=true -E hasSorry --run "$book/evidence/Crossings.lean" > "$book/build/crossings.tsv"
) &&
  python3 scripts/crossings.py ../verifiedbible --lean build/crossings.tsv
```

[The Python search](../scripts/crossings.py) independently starts with the Talmud theorem names in the exported declarations. It recovers English addresses from the Hebrew verse, offset and length. It checks links to the quoted declarations and the actual Bible arguments. The comparison includes every supporting reading on both sides of every triple. To verify only against the saved [result](crossings.json), omit `--lean build/crossings.tsv`. To regenerate the file, add `--write` to the full comparison with Lean.

| Set of English verses | Triples | Quotation pairs | Address pairs | Pairs with separate readings |
| --- | ---: | ---: | ---: | ---: |
| Any water subject | 230 | 192 | 181 | 113 |
| In a maritime episode | 29 | 23 | 21 | 6 |

The final column counts quotation pairs for which no shared result has a Bible reading in common at both ends. Sixteen quotation pairs occur in both searches. The seven additions have an outside verse with a water subject but no place in the ninety episodes. No use of the word *outside* implies an absence of water in the text.

The [saved file](crossings.json) holds one record for each pair in each search, keyed by quotation proof names. Under `via` each Talmud proof gives two lists of Bible readings, inside first. The offline edition carries the English text at 262 addresses, 294 Hebrew quotation windows and the titles of 239 Bible arguments. Hebrew references and Douay addresses sometimes differ. The windows reproduce the normalised words from [Verified Bible](https://github.com/firstpair/verifiedbible/blob/47c31b014bdcd31ff7e5e8c7efe84ee8a9f590a5/Quotations.lean), with sources and licences in [Sources and acknowledgements](../book/17-sources.md). The browser filters these records locally. Opening a source file on GitHub needs a network connection.
