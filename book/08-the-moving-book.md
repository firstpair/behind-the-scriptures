# The Bible changed while we were reading it

The instruction was simple. The Bible team was running a full Lean audit. When we reached each new chunk, we were to translate the latest version.

Suppose it is ten in the morning. We start on the book of Kings. At eleven the author changes an entry in the catalogue of names. At noon we begin a chapter in Chronicles. Which catalogue did we use for Kings?

If we say “the latest” twice, we can give two honest answers and still have no Bible we can publish.

## Starting the clock

We took a photograph of the work, in the unromantic sense of reading its bytes. Include the tracked Lean files and the new Lean files that had yet to be committed. Include the two registers of arguments and quotations. Include the toolchain and the Lake configuration, where a precise revision of Verified Talmud is named. Follow the Talmud imports to that revision.

For the Bible files we made a table with a path down the left and a SHA-256 digest down the right. Serialise the table with its keys in order, take a digest of that, and print the first forty hexadecimal characters. A compact name for a very large object.

At a glance it looks like a Git revision. Both can be forty characters long. The one beginning `56f80f11` in this account names a *working snapshot*. The one beginning `47c31b01` identifies the [Bible commit](https://github.com/firstpair/verifiedbible/tree/47c31b014bdcd31ff7e5e8c7efe84ee8a9f590a5) whose sources we checked against it. Typing the first into Git would send you on a fruitless errand.

A photograph taken by walking from book to book is vulnerable to movement. For a new snapshot, we took another reading after a short interval and looked for agreement. This reduces the risk of catching half a save. A writer can pause between editing two related files for much longer than that interval. We have seven messages about Hurl to prove the point.

## The question on a pipe

Periodically a short line appeared in the stream of messages from the worker.

```text
CHECK_WORKTREE
```

At first glance it looks like a warning. It was a question to the host. The worker in Linux had an immutable copy. Only the Mac could tell it whether the authors were still writing the same book.

Before starting a new check the worker asked again. During a stretch of Lean compilation it polled as well. If the answer had changed, the scheduler stopped handing out work for the old selection. Jobs already running could finish in their own directories. Exit code 75 told the follower to reconcile the results with the new selection.

Imagine one small book making it through in the interval between two questions. Its proof can be perfectly sound, its archive complete and its source already obsolete. The decision to keep it in the release has to wait.

Our live log through the start of the final Bible snapshot recorded 174 starts and 173 distinct snapshot identifiers. The repeated identifier around the namespace failure is a useful reminder that the number of starts need not equal the number of books, or even the number of versions of one book.

## The race between a theorem and its entry

The first live snapshot reported 12,597 arguments and 3,410 quotations in its registers. At the end the registers held 13,539 and 3,472. Nor did the two kinds of file always move together. A theorem might be in the source before the next pass of the programme that wrote the index.

On one pass, a module called *NamesAtWater* had seven declarations where the register had given the scheduler zero. *TobiasRoutes* offered four under the same circumstances. *JudithMarch* offered nine. If a proof arrives in the woods and the register has not yet heard it, does it exist?

We took the simple top-level declarations in the relevant source modules into account. A message recorded the two counts whenever the source superseded the register. We saw 471 such messages involving 68 different module names. These are sightings during editing. A single lag can be visible again and again. Nor is every change an addition. What mattered was comparing the actual names.

A later, wider inventory checked the names in the primary selection against the source scan and looked for the other families of results. We had made two very different sorts of omission possible. A current register can lag behind its own source. A perfectly current register can also be the wrong place to look for a theorem about an entirely different part of the library.

## An archive earns a second use

Think of a proof in a room with a door to a second room, and a door from there to a third. A single definition changed in the third room. Nobody touched the first room. Can we carry yesterday’s proof straight across?

We chose a deliberately conservative test. Start with the requested modules. Follow every imported module down to the leaves. Compare the digests of the sources in that entire set, often called the dependency closure. Include the toolchain and the build configuration. Compare the module and theorem selections and the fingerprints of the tools. Then compare the archive with the digest on its receipt.

One scheme protects compiled Lean objects and another protects completed translations. A Lean object has a stamp that includes the compiler version, the source digest and the digests of its imported objects. A completed translation also has to identify the checking programme, the translator, the AnTT binaries and the checking script. We kept the earlier snapshot identifier on a carried receipt.

As the Bible changed, the live log recorded 4,438 occasions on which the scheduler found a batch already verified. One proof could travel through several successive snapshots. We would have been inflating our achievement grotesquely had we added the lengths of those target lists to the size of the Bible.

There is another risk in reporting savings. A change in a central catalogue can invalidate almost every certificate of sameness, while leaving the wording of nearly every argument intact. Some days the chief benefit of a cache is the care with which it tells you to start over.

## The last reading

At the end, we asked for much more than a terminal full of good news. We wanted one snapshot, one selection of named theorems, and one accepted batch for each name. We wanted the current Bible files to give us the same digest as the selection. We wanted a Git commit for the reader to fetch.

Then we had to do the same work at the seam between the books. The new Talmud had become available. It was tempting to let the Bible borrow it.
