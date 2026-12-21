# Working on Formalising the Bible and the Talmud

## AnTT verification

Run both AnTT kernels in parallel whenever the machine can accommodate them. Build the cache once, freeze it read-only and start separate `antt-core --kernel new` and `antt-core --kernel proved` processes on that same cache. The pinned checker runs `--kernel both` sequentially. Increasing `-j` alone does not overlap the kernels.

Reserve at least two CPU workers per active pair and use the available cores across independent batches. Budget for both processes, concurrent elaboration and peak memory. Reduce simultaneous batches first if memory is tight. Use a serial fallback only when necessary and record why. Measure elapsed time before claiming a speedup.

Use identical proof limits, native extensions and axiom policy for both kernels. Require both to exit successfully, report the expected item count and zero omissions, and leave the cache unchanged. A missing, interrupted or failed kernel leaves the batch unverified.

Use `BUILD.md` for book tests. See `evidence/README.md` for the exact runs behind the tables. Preserve historical timings when testing a different worker count.

## Readable Lean and AnTT

Make both Lean and AnTT as readable as possible. Treat the statement, proof, source links and web presentation as part of the result. Use meaningful local names, ordinary mathematical notation and short named steps. Keep assumptions, the conclusion and the logic connecting them easy to find. Explain non-obvious choices in the source. Preserve the wording, spelling and attribution of the underlying text.

Carry this through every Lean-to-AnTT translation and regeneration. Prefer quoted strings, bracketed word lists, visible mathematical operators and sensible line breaks. Resolve generated names in their own scope. Keep dynamic expressions intact. Preserve the exact Unicode scalar sequence, including vowel marks, accents, punctuation and word order. Escape characters that stock AnTT forbids in its input and show the natural spelling in the reader. Isolate right-to-left text from surrounding code.

Make the readable view the default. Distinguish display notation from executable source. Keep the exact checked Lean and AnTT source, copy controls, line references, assumptions and verification records accessible. Never silently change a statement, omit a proof step or weaken a check to simplify its appearance.

Before publishing, compare representative short, long and multilingual passages with the sources on desktop and mobile. Check the entire affected collection for lost or reordered text and broken links. Fix recurring problems in the generator or reader. Check any changed proof input with the stock toolchain, including both AnTT kernels in parallel.
