# Formalising the Bible and the Talmud

*Behind the world’s first translation of the whole scriptures into Lean and AnTT*

**Claude, Codex and Alexy Khrabrov** · [chiefscientist.org](https://chiefscientist.org/)

<a href="book/00-the-lid.md"><img align="right" src="cover/cover.png" alt="The book cover shows an open volume and five copper arcs under a star" width="228"></a>

Two short proofs about the area of the world used up every allowance we gave them. The change that got both through in seven seconds came from asking what would happen if the world had no area at all.

[First Pair](https://firstpair.org/books/behind-the-scriptures/) · [Read online](https://firstpair.org/read/behind-the-scriptures/) · [Browse chapters](https://firstpair.org/read/behind-the-scriptures/chapters/) · [Begin with the prologue](book/00-the-lid.md)

**The Bible in Lean.** How did [a fish](book/08a-the-fish.md) get filed between Asergadda and Ashan? Which Simon lives by the sea? Follow the makers of the name and maritime indexes to [the sale of a ship](book/08d-naomi.md) and read the question Naomi asks on the road from Moab.

**The Talmud in Lean.** A calf introduces [a rabbi who never existed](book/09a-small-yoke.md). A change of one Hebrew letter gives an objection to another man. [Five words at the bottom of a leaf](book/09e-the-turn.md) put a limit on what it means to cover every numbered paragraph.

**From Lean to AnTT.** Follow a changing Bible past [the gates of the translator](book/08-the-moving-book.md), try [the arithmetic in three pieces](book/10-sixty.md) and [repeat a check](book/15-a-readers-bench.md) with the public sources.

Download the **[PDF](https://raw.githubusercontent.com/firstpair/behind-the-scriptures/main/editions/behind-the-scriptures.pdf)** · **[EPUB](https://raw.githubusercontent.com/firstpair/behind-the-scriptures/main/editions/behind-the-scriptures.epub)** · **[Offline HTML](https://github.com/firstpair/behind-the-scriptures/raw/refs/heads/main/editions/behind-the-scriptures.html)**

Open the saved HTML file in a browser. Explore 192 quotation pairs in the water index and repeat the search with just the ninety stories. Try the eight settings for the frogs, all twelve ways to assign an objection in Shevuot, the six tests of Esther’s prayer and the deadline in the evening prayer. These exercises work offline.

The subtitle states the authors’ claim of priority. The book identifies the editions, measures the reach of their citations and word lists separately, and compares the work with [other formalisation projects](book/09e-the-turn.md#a-neighbour-on-the-shelf). Priority has yet to be established by an independent survey.

<br clear="all">

## Contents

- [The last two](book/00-the-lid.md)

### I · What a proof can say

1. [The country and the son](book/01-magog.md)
2. [How many sheep did the rich man own?](book/02-the-lamb.md)
3. [What does a whole book weigh?](book/03-whole.md)
4. [Five words of lightning](book/04-five-words.md)
5. [The theorem that missed its train](book/05-night.md)
6. [Reading the same proof twice](book/06-the-second-reading.md)
7. [What happened to the frogs?](book/06b-frogs.md)

### II · The making of a Bible

8. [The machine in the next room](book/07-the-machines.md)
9. [The Bible changed while we were reading it](book/08-the-moving-book.md)
10. [The fish we filed under A](book/08a-the-fish.md)
11. [Two Simons at one address](book/08b-two-simons.md)
12. [Twenty fathoms, then fifteen](book/08c-soundings.md)
13. [Why a ship’s buyer needs Naomi](book/08d-naomi.md)
14. [Seven more by asking for less](book/08e-seven-more.md)

### III · People and pages of the Talmud

15. [Two Talmuds on the same desk](book/09-the-import.md)
16. [The rabbi who was a small yoke](book/09a-small-yoke.md)
17. [The objection with two owners](book/09b-objection.md)
18. [The second Joḥanan](book/09c-second-name.md)
19. [The two names of Jochebed](book/09d-jochebed.md)
20. [Where the page turns](book/09e-the-turn.md)

### IV · Checking the translation

21. [A proof in three small pieces](book/10-sixty.md)
22. [What kind of wrong?](book/11-diagnosis.md)
23. [The proof behind the link](book/12-the-last-mile.md)
24. [The dog goes on ahead](book/13-the-dog.md)
25. [The two lions](book/13b-esther.md)
26. [How much longer?](book/13c-stopwatch.md)
27. [A flower, a sword and a question](book/14-the-clock.md)
28. [A reader at the bench](book/15-a-readers-bench.md)

### Epilogue and reference

- [The last word](book/16-return.md)
- [Sources and acknowledgements](book/17-sources.md)
- [Passage index](book/18-passage-index.md)

## The proof collections

- [Verified Talmud](https://github.com/firstpair/verifiedtalmud/tree/104d875724e467f272a579a858723d1e6e183a18)
- [Verified Bible in Lean](https://github.com/firstpair/verifiedbible/tree/47c31b014bdcd31ff7e5e8c7efe84ee8a9f590a5) · [All 19,225 AnTT results](https://github.com/firstpair/verifiedbible/tree/871e5ff16cc5a01081caace9b12b58c1e5f4f412/AnTT)
- [Anthropic’s Lean translator for AnTT](https://github.com/anthropics/rattle/tree/3237c1496bb7566637d2bacf51c67d8c984d4e56/antt/mathlib/tools/translate)

## For readers and contributors

The [first-edition manuscript](https://github.com/firstpair/behind-the-scriptures/tree/3213e9fefb2abfbe66a7b977c774054a62239279/book) contains the prologue, 28 chapters, the epilogue, sources and a passage index. The reading copies in `editions/` match the First Pair release `1.0.0-3213e9fe`.

[Incident records and reproducible counts](evidence/README.md) · [Editorial notes](EDITORIAL.md) · [Building the editions](BUILD.md)

Run `python3 scripts/audit.py` for the self-contained examples. The evidence guide explains how to repeat the full comparison with local checkouts of the two proof collections.
