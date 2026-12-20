# Five words of lightning

Here are five words from Ezekiel 1:14, in the consonantal form stored in the quotation file.

> והחיות רצוא ושוב כמראה הבזק

For orientation, the living creatures run and return, with the appearance of a flash. The movement and the comparison are going to part company for a moment.

The [Talmud passage at Chagigah 13b:2](https://github.com/firstpair/verifiedtalmud/blob/104d875724e467f272a579a858723d1e6e183a18/VerifiedTalmud/YehudaAndYoseOnTwoVisions.lean) has an explicit reference before the five words. The stored list begins with three tokens for that reference. Take five words straight away on the Bible side. Step past three and take five on the Talmud side.

That is the little piece of reading at the heart of a theorem with the imposing name `shared_YehudaAndYoseOnTwoVisions_words_3`.

## The stranger’s slip of paper

The theorem has an argument that is easy to overlook. It accepts an arbitrary list of strings, called *q*. Think of a stranger walking into the room with a proposed transcription folded in a pocket. We do not get to choose what is on it.

The [Bible proposition](https://github.com/firstpair/verifiedbible/blob/47c31b014bdcd31ff7e5e8c7efe84ee8a9f590a5/Quotations.lean#L10763) says that the Bible window equals *q* if and only if the Talmud window equals *q* and two further propositions hold. Those further propositions are the ones proved in the Talmud module under the names `textualCase` and `consequence`.

Open the fold. If the five words on the Bible side match, we can return the same match on the Talmud side together with both imported proofs. Lean accepts the evidence for the first match in its new place because the two stored windows reduce to the same list. In the reverse direction, the first piece of the bundle supplies the matching words. The two additional proofs can stay in the envelope.

Try handing in a slip with the last word missing. The statement of equivalence remains true. Both attempts to match the slip fail. For a positive instance, hand in the Bible window itself. It agrees with itself, so the forward implication has to produce the other side.

There is a fine distinction here. A biconditional with two wrong answers can be true. The freedom to choose *q* gives us an immediate way to demand a right answer, too.

## Two lights

The Talmud model takes up two answers, one attributed to Rav Yehuda, the other to Rabbi Yose bar Ḥanina. There is light coming from the mouth of a furnace. There is light coming from between shards. The answers have the same opening pair of words. They differ at the third and fourth positions.

In the formalisation, each answer is a row of four words. The program keeps the Hebrew letters of the words. Take the first two entries of each row and discard duplicates. One opening remains. Repeat the experiment on the third position alone, then the fourth. In each case two distinct entries remain.

Now go back to the five words of Ezekiel. Put the subject, the creatures, aside. Two questions in the discussion pick up the phrases that remain. Take the question word off the front of each question. Put the two residual lists together. The result is the tail of the verse window.

The [Bible reading called `lightningImages`](https://github.com/firstpair/verifiedbible/blob/47c31b014bdcd31ff7e5e8c7efe84ee8a9f590a5/Bible/EzekielTalmudAgreements.lean#L89) puts these two observations on either side of an “if and only if”. Does one explain the other? Read the proof. We can render its two directions in very little space.

```lean
fun _ => (YehudaAndYoseOnTwoVisions.consequence).2
fun _ => (YehudaAndYoseOnTwoVisions.textualCase).2
```

An underscore marks the place where an argument could have had a name. Both functions ignore the supplied argument. Each returns a component of an existing proof.

To feel the force of this, consider the sentences “two plus two equals four” and “Paris is in France”. If you have established each independently, you can establish their logical equivalence. You need no theory connecting arithmetic to geography. In the Ezekiel reading, the two observations do have a rich literary connection. That connection is work the reader can undertake with the two established observations in hand.

There are now three interesting objects on the table. We have an agreement about five words. We have two structural observations about the discussion. We have a proof of a biconditional that uses the observations independently. The proof is short enough to show precisely how far it takes us.

## Where the matching starts

A computer looking for agreements will eventually run into a word that the people transmitting the text had good reason to write differently.

At 1 Chronicles 16:36 the Bible list begins with ברוך and then gives the divine name as יהוה. At the corresponding place in the stored passage from Yoma 69b:3, the name appears as ה'. The next five tokens in the selected match are these.

> אלהי ישראל מן העולם ועד

Suppose we simply deleted both forms of the name and compared what remained. We could get an agreement. We would have destroyed the evidence that it was precisely this abbreviation that we had encountered.

The [quotation proof for this passage](https://github.com/firstpair/verifiedbible/blob/47c31b014bdcd31ff7e5e8c7efe84ee8a9f590a5/Quotations.lean#L2551) pays the cost of two small additional checks. The Bible side has to show the common opening followed by the full written form. The Talmud side has to show the common opening followed by the abbreviated form. Only then do we take the five words, starting at offset 2 in the verse and offset 29 in the passage. The stranger’s slip contains those five words. It carries no substitute for the divine name.

This arrangement matters to a sceptical reader. The two forms remain visible and testable. We can change either spelling and watch the corresponding check fail, even if the five words after it remain exactly where they were.

## The matches we can count

We counted the records in the [quotation register](https://github.com/firstpair/verifiedbible/blob/47c31b014bdcd31ff7e5e8c7efe84ee8a9f590a5/quotations.json). The generator starts from explicit references, splits the verse at spaces and the Hebrew joining mark known as maqaf, and retains Hebrew letters. Its ordinary rule looks for the longest exact run of at least three words immediately after a reference. There are 3,410 such records. A further 62 use the special check for the written forms of the name. That branch requires a unique location in the verse and checks the anchor in the passage.

Exactly 993 records have a match of only three words. Raise the threshold by one and you have a very different collection. At the other end a match between 2 Chronicles 35:21 and Taanit 22b:1–2 runs to 27 words.

The 3,472 entries draw on 2,422 distinct Hebrew verse addresses. Count every occurrence of a Talmud theorem in the register’s lists of links and you get 6,965. Count different theorem names in those lists and you get 5,014. A reference can recur, and a proof can be useful more than once.

The person who recognises an allusion, a paraphrase or a quotation of two words has something to contribute. The procedure has left those cases open. An empty search result under these rules supplies no good evidence that the reader imagined the allusion.

## A bridge with a name on it

The [citation directory](https://github.com/firstpair/verifiedbible/blob/47c31b014bdcd31ff7e5e8c7efe84ee8a9f590a5/Citations.lean#L26) adds a demanding condition. It has to find a companion reading and a Talmud proof used by the quotation. For each listed address there must be an argument with the companion’s name, that same import and a proof of its claim. The project records 4,176 links to 3,195 readings here. This is a different relation from the lists of imported names we counted a moment ago.

A librarian could put two volumes beside one another on the strength of a common subject heading. Here we can follow a named piece of evidence into both arguments. The path survives even when the file names, the proposition names and the printed chapter numbers differ.

We would meet the five words of lightning again, on a screen showing how many seconds a translation had been working on one expression. How long, we wondered, does a flash take to compile?
