# Working on Formalising the Bible and the Talmud

## AnTT verification

Run both AnTT kernels in parallel whenever the machine can accommodate them. Build the cache once, freeze it read-only and start separate `antt-core --kernel new` and `antt-core --kernel proved` processes on that same cache. The pinned checker runs `--kernel both` sequentially. Increasing `-j` alone does not overlap the kernels.

Reserve at least two CPU workers per active pair and use the available cores across independent batches. Budget for both processes, concurrent elaboration and peak memory. Reduce simultaneous batches first if memory is tight. Use a serial fallback only when necessary and record why. Measure elapsed time before claiming a speedup.

Use identical proof limits, native extensions and axiom policy for both kernels. Require both to exit successfully, report the expected item count and zero omissions, and leave the cache unchanged. A missing, interrupted or failed kernel leaves the batch unverified.

Use `BUILD.md` for book tests. See `evidence/README.md` for the exact runs behind the tables. Preserve historical timings when testing a different worker count.
