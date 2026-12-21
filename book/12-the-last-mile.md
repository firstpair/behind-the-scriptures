# The proof behind the link

A reader on the Talmud website will reasonably expect to be able to press a button labelled *AnTT* and arrive at the proof of the sentence on the screen.

We had 108,090 entries in the index, 108,090 passing results and an embarrassing difficulty with that button.

For 844 of the entries, following the ordinary path to the module would take a reader to a file that could be entirely correct for its purpose and still leave the reader looking in vain for the proof.

## A module lives several lives

Think back to the visitor at Bet Sherai. One reading might need just the words of his introduction. Another might use the entire argument separating the two Yoḥanans. The translator can bring a module into a project with just the declarations the project needs. Its choices of short names can also depend on the company a declaration keeps.

The version of a module made for a neighbour may be shorter than the one made when the module itself was the subject of the examination. Both have a natural claim on the same file name.

We had translated in batches. The Talmud release had 2,104 of them. The smallest batches contained two targets, the largest 99, the median 50. Each batch had its own little file system, with a project description, definitions, supporting results and the names the translator had chosen. Put the directories on top of one another and let the last version of each file win. What have you just built?

A project nobody checked.

For a more responsible first attempt we stored one version under the ordinary path. For every other version we retained its contents by digest. Each batch got a manifest saying exactly which bytes to use under each local name. It now became possible to reconstruct the checked project. A replay could find a variant in compressed storage as easily as an ordinary file on disk.

The reader with the button could do no such thing.

## A man called Adda Mari

Our first troublesome example in the index was a result called `Talmud.AddaMariOnEnforcement.fourSpeakers`. The ordinary module path led to a version supplying such things as a list of speakers and a list of words. The particular proof we wanted lived in the variant for the batch that had asked for it by name.

One could imagine making the reader download the compressed block, decompress it and consult the manifest. A more generous arrangement occurred to us. Give the ordinary shelf space to the copy that contains the requested proof. Put the shorter copy that a neighbour needs in the compressed store.

There were 265 modules requiring this exchange. Together they accounted for the 844 target names. Here is the nice thing about doing it this way. We could test the change with a demand much stronger than “the examples we happened to try still work”.

For every batch we discarded the *storage location* part of each entry in the old and new manifests for the purpose of the comparison. What remained was the path the checker had seen, the digest of what it had read there, and the other details of the check. The old and new accounts had to agree exactly. Then the audit read the bytes from their new places and checked those digests.

For good measure, we extracted Adda Mari’s batch into a fresh directory and let the two kernels at it again. The original receipt covered 4,839 declarations and 10,627 items in each kernel. Replay passed. A reader can now go directly to [the four speakers](https://github.com/firstpair/verifiedtalmud/blob/104d875724e467f272a579a858723d1e6e183a18/AnTT/sources/src/VerifiedTalmud/AddaMariOnEnforcement.antt#L191).

## The address of the particular sentence

A link to a file may still mean a long walk down a page. We knew the translated name of each theorem. For every one, we went looking for its public declaration in the ordinary source tree. We recorded the line on which the declaration starts.

Two scans checked the resulting list of addresses. All 108,090 had a destination. Across the project, 50,554 source files sat in the ordinary tree and 22,287 alternative contents were stored with their individual paths in compressed blocks. Those two counts total 72,841. Only 50,354 files had a registered theorem as their own target in our index. A library needs more than its headwords.

There is a little trap about line numbers in a living book. Add an introductory comment and every address after it can move. We gave the people building the reader a specific Git revision. The line number and the revision belong together, just as a page number belongs to an edition. For a very large file that a web viewer declines to display, the same number remains useful in a local editor.

The [first public integration](https://github.com/firstpair/verifiedtalmud/blob/d22f7d206a307632a41fdbc45bc66fc33e2f2582/AnTT/summary.json) carried the proofs. The [next commit](https://github.com/firstpair/verifiedtalmud/commit/104d875724e467f272a579a858723d1e6e183a18) made every target directly addressable. After the push we fetched the public summary and the two files about the speakers and the pot lid. We compared the bytes with the copies on the Mac.

## A last surprise in the Bible

The Bible edition gave us another chance to make a bad guess about an address. The packager looked for the draft corresponding to the Lean module called `Canon`. The archive contained no `Canon.jsonl`.

By now we knew what to do with a missing name. Open the archive and ask it what it has.

A module that has children gets its own text in a child called `Root` under the translator’s [naming rules](https://github.com/anthropics/rattle/blob/3237c1496bb7566637d2bacf51c67d8c984d4e56/antt/mathlib/tools/translate/src/names.rs#L232). There was `Canon.Root.jsonl`, with the declarations we wanted. We changed the packaging programme to look up the actual draft and check the public symbols.

It is curious how reliably names return. We began with a land and a son sharing a label. We came close to finishing with the book called Canon apparently missing because we had looked for the label in the wrong place.

Try [line 1,569](https://github.com/firstpair/verifiedbible/blob/871e5ff16cc5a01081caace9b12b58c1e5f4f412/AnTT/sources/src/Canon/Root.antt#L1569) in `Canon/Root.antt`. The name you should find is `basin_is_not_shore`. Turn to [1 Chronicles 18:8](https://github.com/firstpair/verifiedbible/blob/47c31b014bdcd31ff7e5e8c7efe84ee8a9f590a5/Canon/Books/B1Ch.lean#L705). Solomon has made a sea out of brass. Put the verse into the maritime index under “Solomon’s Sea”. Should we put it under “Seas & shores” as well?

The [proof in Lean](https://github.com/firstpair/verifiedbible/blob/47c31b014bdcd31ff7e5e8c7efe84ee8a9f590a5/Canon.lean#L109-L119) has two parts. It gets us into the first list and keeps us out of the second. Five lines of AnTT give the statement. Look at the very end of the fifth. Give me evidence for a shore at this address and I can reach a contradiction. The little sign `⊥` is there to stop us making a coast out of a basin.

We made [addresses of this kind](https://github.com/firstpair/verifiedbible/tree/871e5ff16cc5a01081caace9b12b58c1e5f4f412/AnTT) for all 19,225 Bible results in 1,485 files. There were 4,233 files on the open shelves, with 20,343 alternative contents in 132 compressed blocks. The arithmetic gives 24,576. The number we needed to get right for a reader of Chronicles was 1,569.

## A difference of one

Try looking up the directory of quotations. Type `Citations/Directory.antt`. We should probably have given you a little more information.

Here are [three readings of that address](https://github.com/firstpair/behind-the-scriptures/blob/main/scripts/citation_copies.py) in the very same Bible. We counted the distinct names on public declarations in each file. We measured each file before compression.

| What we asked for | Names | Bytes |
| --- | ---: | ---: |
| Check the pairings, book by book | 80 | 23,253,229 |
| Follow a quotation into a translation | 81 | 23,254,497 |
| Check the whole reader of the translations | 39,394 | 300,627,126 |

Take the difference of one first. Which name do you think we had to add to the first file to get the list of names in the second?

`directory`.

The first file already knew how to check the lists for the individual books. You can find `paired_lev` there for Leviticus. To ask a question about a quotation somewhere in the collection we needed the lists [brought together](https://github.com/firstpair/verifiedbible/blob/47c31b014bdcd31ff7e5e8c7efe84ee8a9f590a5/Citations/Directory.lean#L3721).

Every name in the second file recurs in the third. There we also find forty new pairs of names. One of each pair belongs to a second version of a calculation, the other to a proof that the two versions agree. The remaining 39,233 additions help with these proofs. The list for Leviticus alone acquires helpers numbered from 1 to 6,286.

We shall need the middle file when we come to measure a line of Leviticus. We shall need the device of making a second version when we get to Job. Keep all three copies.
