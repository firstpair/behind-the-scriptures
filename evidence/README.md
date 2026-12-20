# Reading the records

[Live run](live-run.json) transcribes the 17 source diagnostics from 16 unsuccessful Lean invocations observed by the Bible follower before the final selection. Each occurrence has its own snapshot identifier and the digest of the file that provoked the diagnostic. A snapshot may include work between commits. These are observations from the conversion session, not a history of every edit. The files in those temporary states are not part of the public book.

[Measurements](measurements.json) records the versions and selected counters used in the narrative. A duration belongs to its own timed stage. The two large-index figures for each imported theorem are taken from the translator’s per-item timing output. The timings are observations from concurrent jobs. They are unsuitable as comparative benchmarks.

Run the arithmetic and incident checks with Python 3.11 or newer.

```sh
python3 scripts/audit.py
```

## Check the source collections

For a deeper check, point the script at clean Git checkouts of the specified versions. A full Git history of the Talmud checkout permits comparison of the original, integrated and published source maps. The imported checkout is the version named in the Bible’s Lake file.

| Input | Revision |
| --- | --- |
| Verified Talmud | [104d87572](https://github.com/firstpair/verifiedtalmud/tree/104d875724e467f272a579a858723d1e6e183a18) |
| Verified Bible, Lean input | [47c31b01](https://github.com/firstpair/verifiedbible/tree/47c31b014bdcd31ff7e5e8c7efe84ee8a9f590a5) |
| Bible’s Talmud dependency | [448b26fa](https://github.com/firstpair/verifiedtalmud/tree/448b26fac52a38d5c1605f9d49daa2af772ae5df) |
| AnTT and bridge tools | [3237c149](https://github.com/anthropics/rattle/tree/3237c1496bb7566637d2bacf51c67d8c984d4e56) |

```sh
python3 scripts/audit.py --talmud ../verifiedtalmud \
  --bible ../verifiedbible \
  --imported ../verifiedbible/.lake/packages/VerifiedTalmud
```

This compares the two Pesachim claims, the two releases’ source locations, the named Talmud register, axiom counts, batch sizes, Bible snapshot, theorem groups, quotation lengths, named dependencies and shared import closures. It reads the local collections and never changes them. It does not rerun the kernels or certify that a model captures every aspect of a passage. Use the verified repositories’ replay instructions to check proof terms.
