# The Bible changed while we were reading it

The instruction was simple. The Bible team was running a full Lean audit. When we reached each new chunk, we were to translate the latest version.

Suppose it is ten in the morning. We start on the book of Kings. At eleven the author changes an entry in the catalogue of names. At noon we begin a chapter in Chronicles. Which catalogue did we use for Kings?

If we say “the latest” twice, we can give two honest answers and still have no Bible we can publish.

## Starting the clock

We took a photograph of the work, in the unromantic sense of reading its bytes. Include the tracked Lean files and the new Lean files that had yet to be committed. Include the two registers of arguments and quotations. Include the toolchain and the Lake configuration, where a precise revision of Verified Talmud is named. Follow the Talmud imports to that revision.

For the Bible files we made a table with a path down the left and a SHA-256 digest down the right. Serialise the table with its keys in order, take a digest of that, and print the first forty hexadecimal characters. A compact name for a very large object.

At a glance it looks like a Git revision. Both can be forty characters long. The one beginning `56f80f11` in this account names a *working snapshot*. The one beginning `47c31b01` identifies the [Bible commit](https://github.com/firstpair/verifiedbible/tree/47c31b014bdcd31ff7e5e8c7efe84ee8a9f590a5) whose sources we checked against it. Typing the first into Git would send you on a fruitless errand.

A photograph taken by walking from book to book is vulnerable to movement. For a new snapshot, we took another reading after a short interval and looked for agreement. This reduces the risk of catching half a save. A writer can pause between editing two related files for much longer than that interval. The seven messages about Hurl illustrated the risk.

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

On one pass, a module called *NamesAtWater* had seven declarations where the register had given the scheduler zero. *TobiasRoutes* offered four under the same circumstances. *JudithMarch* offered nine. Those results could have gone unrequested until the register caught up.

We took the simple top-level declarations in the relevant source modules into account. A message recorded the two counts whenever the source superseded the register. We saw 471 such messages involving 68 different module names. These are sightings during editing. A single lag can be visible again and again. We found 507 distinct extra names among them. Finding a name was about to become a more difficult business.

A later, wider inventory checked the names in the primary selection against the source scan and looked for the other families of results. We had made two very different sorts of omission possible. A current register can lag behind its own source. A perfectly current register can also be the wrong place to look for a theorem about an entirely different part of the library.

## What came late to the gate

When we laid the 471 messages out in order, they made a rather extraordinary pattern. In 464 of them the register offered no names for the module. Every one of the other seven concerned the same woman.

Ruth.

Here are the positions of her book in the sequence of dispatches. A dispatch is an occasion on which we started the worker with a particular set of files. Its number tells us the order. A long act of composition and a momentary save can each separate two dispatches.

| Dispatch | In the register | In the Lean file |
| --- | ---: | ---: |
| 55 | 17 | 17 |
| 56 through 62 | 17 | 21 |
| 63 | 21 | 21 |

We opened all nine snapshots. Four new names had appeared in the source. One concerned the owner of the field and the woman working there, a second the nearer relative, a third the combined offer at the gate, a fourth the public transfer. The same four names stayed ahead of the register for seven consecutive starts.

Our first account of this episode was going to say that we had caught the arrival of four fine new arguments about particular people. We had even picked out our favourite line of the new proof about Boaz.

Then we found the line in the old file.

Take each of the declarations under its new name. Cover up just the name. Look for the rest of the declaration, including the proof, in the earlier file. We found four exact matches.

| Name in dispatch 55 | Where the same argument went in 56 |
| --- | --- |
| knowledge | fieldReport |
| priority | nearerClaim |
| redeemer | combinedOffer |
| witnesses | publicTransfer |

What had happened to the old names? All four were still there. Each now introduced a calculation on a pair of switches.

Look at the [two arguments at the gate](https://github.com/firstpair/verifiedbible/blob/47c31b014bdcd31ff7e5e8c7efe84ee8a9f590a5/Bible/Ruth.lean#L146). In the new `redeemer` the switches ask whether there is agreement about the field and whether there is agreement about the marriage. A combined agreement fails exactly when one or both answers are no. There are four possible rows. Lean tries all four.

The travelling argument, now called `combinedOffer`, gives the first answer to the nearer relative. He has agreed to the first matter. We also have his refusal of the obligation towards Ruth, and a promise by Boaz that takes effect on that refusal.

Try to infer the marriage from the first yes. The relative himself supplies a counterexample. We have the yes we would need to start the inference and the refusal that rules out its conclusion. At the very same time, the refusal supplies what Boaz needs to act on his promise.

Two uses of one no. It stops an inference for one man and starts an inference for another. You can see them next to one another in the last line of the proof.

```lean
exact ⟨promise yields,fun inference => yields (inference first)⟩
```

Here `first` is the initial agreement and `yields` is the refusal. Try putting the refusal in just one half of the pair. The other half is left asking for it.

At dispatch 60 someone reading the register under `redeemer` would have seen the argument about the two men. Someone asking the translator for `redeemer` in the current source would have got the switches. Both would have found exactly the name they had requested.

By dispatch 63 the register and source were in agreement. The most disconcerting part of those seven intervening starts was the ease with which we could have printed a completely successful report on the old list of seventeen names.

## Twenty-three quiet starts

We went back through all 174 starts with a new test. This time we took the text of each registered Bible argument and found the declaration of that name in the corresponding source file. We compared the statement as printed, following the register maker’s rule for separating it from the proof. We did this more than two million times.

In 23 starts the two lists of argument names agreed perfectly, yet the printed statement of at least one argument differed. This is the test the example at the gate had taught us to try. At each of those starts a monitor watching only the two counts would have had nothing to report.

At the busiest point, dispatch 138, there were 350 differences under matching names. Across all the starts we saw 16,532 such differences, involving 1,935 distinct names in 108 modules. The same discrepancy can be carried through many dispatches. A change in spacing can make two texts different. The comparison by itself says nothing about logical equivalence.

There is an opposite danger. At dispatch 134, the sentence about the rich man’s flock was identical to the one we had seen in the old file. It was the definition of the flock, further up the page, that had disappeared. A test confined to the printed theorem could give us a reassuring answer at the very moment when Lean could no longer prove it.

On the last dispatch all 13,539 registered arguments matched their source declarations, including the proofs. We kept [the observations for each start](https://github.com/firstpair/behind-the-scriptures/blob/main/evidence/proof-comparison.csv) so a later reader could see the differences come and go.

## An archive earns a second use

Think of a proof in a room with a door to a second room, and a door from there to a third. A single definition changed in the third room. Nobody touched the first room. Can we carry yesterday’s proof straight across?

We chose a deliberately conservative test. Start with the requested modules. Follow every imported module down to the leaves. Compare the digests of the sources in that entire set, often called the dependency closure. Include the toolchain and the build configuration. Compare the module and theorem selections and the fingerprints of the tools. Then compare the archive with the digest on its receipt.

One scheme protects compiled Lean objects and another protects completed translations. A Lean object has a stamp that includes the compiler version, the source digest and the digests of its imported objects. A completed translation also has to identify the checking programme, the translator, the AnTT binaries and the checking script. We kept the earlier snapshot identifier on a carried receipt.

As the Bible changed, the live log recorded 4,438 occasions on which the scheduler found a batch already verified. There was a small trap in counting even these. Searching for lines that began with the words `Already verified` gave us 4,423. The output of several workers could arrive on the same line. We found `Already verified` in the middle of other lines, and on four occasions the next word ran straight into it, giving us `Already verifiedElapsed`. We counted the phrase wherever it occurred.

One proof could travel through several successive snapshots. We would have been inflating our achievement grotesquely had we added the lengths of those target lists to the size of the Bible.

There is another risk in reporting savings. A change in a central catalogue can invalidate almost every certificate of sameness, while leaving the wording of nearly every argument intact. Some days the chief benefit of a cache is the care with which it tells you to start over.

## The last reading

At the end, we asked for much more than a terminal full of good news. We wanted one snapshot, one selection of named theorems, and one accepted batch for each name. We wanted the current Bible files to give us the same digest as the selection. We wanted a Git commit for the reader to fetch.

What kept the source moving? In a single pass over the English Bible we made 560 local replacements in 522 verses. One of the most instructive repairs in the whole enterprise is missing from that list. To find it we have to go back to the first catalogue of names.
