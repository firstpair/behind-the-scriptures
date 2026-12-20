# Evidence for the Talmud chapters

The five chapters run from [The rabbi who was a small yoke](../book/09a-small-yoke.md) to [Where the page turns](../book/09e-the-turn.md). The new experiments belong to this account. The totals for Verified Talmud 1.0 and the conversion retain their original scope.

## Start with the book alone

Run the following from the root of the book repository with Python 3.11 or newer.

```sh
python3 -B scripts/talmud_chapters.py
```

This checks the local records, their arithmetic, the chapter table of dates and the correspondence between the recorded trials and the offline exercise. Without the original collections it cannot independently recount the underlying editions or establish that a prover ran. The audit itself never invokes Lean.

* [Catalogue](catalogue.json) follows all local imports of the 2,514 selected Talmud modules used by Verified Bible. The historical comparison unit is a source file, including the transitive files on which it depends. The two counts obtained by ignoring catalogues describe hypothetical changes to that counting rule. They authorise no reuse of proof results. The later name count uses distinct keys per result in the 1.0 export. `direct` names occur in a type. `people` includes editorial links.
* [The two owners](attribution.json) records two untouched historical files with their own imports. Then come twelve controlled variants in one later environment. A change to the claims changes both theorems together. The recorded failures preserve the first diagnostic line and the line number for each of the two errors. Each successful row means Lean compiled it. The accompanying editorial judgements come from the chosen text and catalogue.
* [The comma](TwoColons.lean) imports the actual eighteen positions in the release model. [Four checks](two-colons.json) record the input digest, version, imports, axiom reports, build and fresh replay. The first two bounds quantify over all functions with the stated inputs. The next result exhibits rules attaining the bounds. The last uses the established lookup by position. The Python audit independently groups these same rows and sums the largest vote for any answer in each group. These selected rows cannot estimate the quality of a translation as a whole.
* [Jochebed](jochebed.json) crosses two filenames with two internal namespaces. It retains the opening three diagnostic lines for each failed fresh replay. The observations concern Lean 4.35.0 on the recorded platform. The cause of the difference remains open.
* [Ten registers](talmud-history.json) uses the first register of 402 results, the last first-parent revision of each day in that history through the 1.0 tag, and the two preceding rounds. The clock is the committer’s time in California. Each result is one statement record. Each paragraph is counted once under the 1.0 divisions, retrospectively. A name here means a distinct key in the `people` fields, including editorial associations. The last change compares those lists in order across all 50,352 register files. The count of 79 revisits requires every numbered address in a new file to have had an earlier citation.
* [Positions](excerpts.json) counts the union of the indexed half-open word intervals in each paragraph. `listed` includes repetitions, `distinct` counts occupied positions and `tokens` counts positions in the source after its own published text cleaning and whitespace splitting. `single` means at least one individual citation. `range_only` means a paragraph covered exclusively by ranges. `all`, `part` and `none` refer to the positions included in indexed excerpts. No paragraph had zero tokens. Only the two consecutive lists in Jerusalem Yevamot 10:7:8 jointly cover a paragraph for which no individual list suffices. This study uses the existing index of verified words. It adds no linguistic judgement about the text. Other unindexed references and snippets can exist.
* [Folios](folios.json) compares the 37 Babylonian tractates to the `amudSegCounts` arrays from [Bernard Aceituno’s project](https://github.com/baceituno/lean-talmud/tree/0de9d47a1ff420f051ff4a0fbb1666dbf3eb0d9d). Omit zero counts. Sort the triples of tractate, side and count, write compact JSON in UTF-8 and take its SHA-256. This compares addresses. No external Lean code from that project is run.

## Sources for the recount

Use separate checkouts at the recorded revisions. The Talmud checkout needs its history. These commands assume a fresh working directory next to the book, and leave existing repositories alone. The register and Sefaria exports are needed only for the additional name and word counts.

```sh
git clone https://github.com/firstpair/verifiedtalmud.git ../talmud-current
git -C ../talmud-current checkout --detach 104d875724e467f272a579a858723d1e6e183a18
git -C ../talmud-current worktree add --detach ../talmud-import 448b26fac52a38d5c1605f9d49daa2af772ae5df
git clone https://github.com/firstpair/verifiedbible.git ../bible-snapshot
git -C ../bible-snapshot checkout --detach 47c31b014bdcd31ff7e5e8c7efe84ee8a9f590a5
git clone --bare https://github.com/baceituno/lean-talmud.git ../aceituno.git
mkdir -p build
curl --fail --location --output build/statements.json.gz \
  https://github.com/firstpair/verifiedtalmud/releases/download/v1.0.0/verified-talmud-1.0.0-statements.json.gz
python3 ../talmud-current/scripts/fetch_sources.py build/talmud-sources
python3 -B scripts/talmud_chapters.py --talmud ../talmud-current \
  --bible ../bible-snapshot --imported ../talmud-import \
  --register build/statements.json.gz --sources build/talmud-sources \
  --aceituno ../aceituno.git
```

The recount checks the decompressed register digest. It uses the three pinned Python modules for citation ranges, witness identity and text extraction after checking their digests. The [index guide](https://github.com/firstpair/verifiedtalmud/blob/104d875724e467f272a579a858723d1e6e183a18/index/README.md) identifies the sources, permissions and versions and describes how to repeat the original compiled-word checks. The book supplies counts, excerpts and addresses. It does not redistribute the reading editions.

The French excerpts at [Bet Sherai](https://talmud.name/#read/73-8-3?cite=29&lang=fr) and in [the caravan examination](https://talmud.name/#read/74-16-5?cite=5&lang=fr) are from Moïse Schwab. The [German](https://talmud.name/#read/7-3b?cite=15&lang=de) is Lazarus Goldschmidt’s. The [Russian](https://talmud.name/#read/7-3b?cite=15&lang=ru&original=1) is a machine rendering preserved alongside the reading version. The English comparisons in Jerusalem use the unrevised wording in the project’s copy of Heinrich W. Guggenheimer. The [sample](https://github.com/firstpair/verifiedtalmud/blob/104d875724e467f272a579a858723d1e6e183a18/VerifiedTalmud/NameWitnesses.lean) preserves punctuation and distinct Unicode spellings. Its names are catalogue labels. The single dissent in the Venice column has been retained.

## Repeat the experiments

The HTML file [attribution.html](attribution.html) works when saved and opened locally. Rebuild it from [the script](../scripts/attribution_reader.py) with `python3 scripts/attribution_reader.py`. To test with a local Playwright installation run `node scripts/check-attribution.cjs`. The optional `CHROME` variable names a Chromium executable. `BROWSER=firefox` and `BROWSER=webkit` select the other Playwright engines.

To repeat the two historical experiments on a Lean host, install the project’s pinned toolchain with Elan. Use new output paths. The scripts compile in temporary directories, record failed variants as data and check the expected decisions. An unexpected result merits inspection. Neither script changes the proof collection.

```sh
mkdir -p build
python3 -B scripts/attribution.py ../talmud-current build/owners-again.json
python3 -B scripts/jochebed.py ../talmud-current build/jochebed-again.json
```

To check the new book proof alone, start in the book repository with the same checkout and toolchain.

```sh
book=$PWD
mkdir -p "$book/build"
cp evidence/TwoColons.lean "$book/build/"
cd ../talmud-current
lake build VerifiedTalmud.OccurrenceLookup
export ELAN_TOOLCHAIN="$(cat lean-toolchain)"
export LEAN_PATH="$book/build:$PWD/.lake/build/lib/lean"
cd "$book/build"
lean -j 1 -E hasSorry -o TwoColons.olean TwoColons.lean
leanchecker --fresh --verbose TwoColons
```

The four labelled results are new work for these chapters. Their [record](two-colons.json) reports only Lean. They were never counted among the 108,090 targets translated into AnTT.
