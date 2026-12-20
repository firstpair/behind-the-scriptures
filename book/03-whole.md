# What does a whole book weigh?

There are 94,045 numbered paragraphs in the two Talmud collections used for this release. There are 108,090 results in the register. Suppose we picked a paragraph by throwing a dart at an enormous printout. Could we hand the reader the proof of that paragraph?

The arithmetic is encouraging. There are 14,045 results to spare. It is also quite useless for answering the question. One result could cite a hundred paragraphs. A hundred results could be about one sentence.

We had to put down the dart and read the registers.

## The reach of a citation

Here is the [coverage table for Verified Talmud](https://github.com/firstpair/verifiedtalmud/blob/104d875724e467f272a579a858723d1e6e183a18/README.md), with the question turned round. Start at a paragraph in the source edition. How can a reader get from there to a result?

| Collection | On its own | Only inside a range | Total reached |
| --- | ---: | ---: | ---: |
| Babylonian Talmud | 20,042 | 61,751 | 81,793 |
| Jerusalem Talmud | 8,749 | 3,503 | 12,252 |
| Both | 28,791 | 65,254 | 94,045 |

A paragraph counted in the first column may also occur in a range. In the second column the range is the only way in. A reference giving just a folio side, or a chapter and halakhah without the paragraph number, cannot earn a place in this table. The 129 results citing the standalone Mishnah contribute nothing to its paragraph total.

To understand how a reader can use the table, imagine a theorem comparing the beginning of one paragraph with the end of the next. Give it a citation spanning the two. Each paragraph now has a route to a formal result. Neither paragraph is obliged to be the subject of a separate theorem. There may even be a third paragraph in the middle whose words the proof never examines.

The majority of the Babylonian collection is reached only through ranges. In the Jerusalem collection the greater part is cited individually. One percentage for coverage would have hidden a substantial difference in the reading experience.

The release also reports 66,391 lists of words checked against 61,421 original-language paragraphs in work spread across 33,049 Lean files. That audit asks a more intimate question. Do these stored words agree with a witness to the text? It deserves its own count. We could add a citation spanning an entire tractate without checking one additional word.

## The trip to the end of Revelation

The Bible has another arrangement. Try asking the [register](https://github.com/firstpair/verifiedbible/blob/47c31b014bdcd31ff7e5e8c7efe84ee8a9f590a5/Register.lean#L20) for the readings at Revelation 22:22. Now try the preceding verse.

The order matters. The first address takes you beyond the end of the chapter in this edition. A collection meant to cover every verse should be just as good at refusing the extra address as it is at providing something for the last real verse.

The Lean result called `argument_iff` relates two searches at any proposed reference. One looks for a reading in the bundle at that address together with evidence for its claim. The other looks for a verse at that address in the library. The theorem says that either search can succeed exactly when the other can.

The small word *any* is doing useful work. You can try a valid chapter number with a bad verse number, or an impossible chapter. The theorem covers the unsuccessful lookups too. An array of one green tick per verse would have nothing to say about the spurious verse tucked on the end.

The English text in this project is a Douay–Rheims collection of 73 books, 1,334 chapters and 35,811 verses. Its register contains 13,539 named arguments. Now the inequality goes the other way. We have considerably fewer arguments than addresses. A single argument can take several verses to state, and can travel with all of them.

The sentence “every verse has a reading” can therefore be both quite exact and rather modest. Here is the question to ask at the next address you visit. Which part of the proposition would change if a particular phrase in this verse changed? Sometimes you will have found the very phrase that drives the proof. Sometimes you will have found an address where a longer argument can conveniently be read.

## Six copies of an address

The Bible project provides an instructive answer to the temptation to multiply 35,811 by six.

| Edition or collection | Verses with text |
| --- | ---: |
| Douay–Rheims, English | 35,811 |
| Hebrew and Aramaic | 23,213 |
| Greek | 7,957 |
| Clementine Vulgate, Latin | 35,809 |
| Martini, Italian | 35,761 |
| Synodal, Russian | 35,589 |
| Total | 174,140 |

These figures describe the [six collections at the Lean revision we received](https://github.com/firstpair/verifiedbible/blob/47c31b014bdcd31ff7e5e8c7efe84ee8a9f590a5/README.md). Hebrew and Greek cover different parts of the canon. A numbered position may stand empty in an edition. The index preserves the position. Slide everything after a gap up by one and you can build a beautifully regular table of wrong answers.

The cross-edition index records 342,778 pairs of corresponding verses, counting a pair of languages in one direction. One address can lead to several others. The problem is especially visible in the Psalms. The Hebrew Psalter here has 2,527 verses. Its table of parallels has 2,780 rows. A heading and the clauses of a verse can need separate treatment. A lookup has to know which numbering system your finger is resting on.

A comparison can therefore require us to split a line before we can ask whether the lines agree. Anyone who has had to find a familiar psalm under an unfamiliar number knows the feeling. What the formalisation adds is a place to record the decision, including the decision to leave an entry empty.

## The count that slipped away

The word *whole* demanded one last kind of bookkeeping from the conversion team. Suppose that every verse had its argument, every quotation its matching register entry, and the two central indexes their proofs. What question could a careful reader still ask?

“Did you carry over the theorem that checks the index of the other editions?”

Our first Bible selector, applied to the final sources, could return success on 17,374 names. There were 19,225 named targets in the expanded inventory. In the space between those counts lay a great deal of work, including the very proofs that made the six-edition table useful. We will come back to the 1,851 missing names. First we need to see what it takes for a single quotation to cross from one book to the other.
