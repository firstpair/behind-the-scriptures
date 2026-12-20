# The country and the son

Give a child two cards. Write **Gog** on one and **Magog** on the other. Lay them on the table. Ask whether Magog is on the table.

Now tell the child you meant the son of Japheth.

We did something very like this to Lean. Its answer came back at line 26 of a file about the Apocalypse, where the proof consisted of a single instruction, `decide`. The diagnostic printed the proposition at some length. Then, on a line by itself, it added two words.

> is false

There was a moment of relief in that verdict. We were running a second system over a large body of work, with all the opportunities that gave us for breaking perfectly good proofs. This time we could put the second system to one side. We had asked the first one a question that a child could answer.

## What was on the cards?

Genesis 10:2 names Magog among the sons of Japheth. In Ezekiel 38:2 the address to Gog mentions the land of Magog. Revelation 20 brings the pair of names together again. The editor of this entry had chosen to represent the second name in the pair by the land.

That choice was already visible in the prose attached to the early theorem. The proposition, however, assembled its pair by taking a field called the *slug* from each catalogue record. A slug is a short piece of text, convenient for typing into a search box or a web address. There are good reasons to give a land and a person the same searchable spelling.

Here is the entire difficulty, with the long record names shortened.

| Catalogue object | Kind of record | Text on the card |
| --- | --- | --- |
| Gog | Person | `bible/gog` |
| Magog of the gathering | Place | `magog` |
| Magog son of Japheth | Person | `magog` |

The pair of cards contained two distinct strings. The catalogue did indeed classify the land as a place. Gog and Japheth’s son were distinct people. Every one of these statements could be true at once. The remaining demand was that the son’s slug be absent from the pair.

We had just put it there.

If we had made the two slugs different merely to get a green tick, we would have lost an observation worth keeping. Someone typing *Magog* has given us a good search term and left us with a real question.

The [revised theorem](https://github.com/firstpair/verifiedbible/blob/47c31b014bdcd31ff7e5e8c7efe84ee8a9f590a5/Bible/ApocalypseJudgment.lean#L23) puts the observation in the statement. It now **requires** the two slugs to agree. The pair itself holds tagged values. Here is its new type in Lean.

```lean
List (Sum Talmud.Person Catalog.Entry)
```

A value from the left side of the sum carries a person. A value from the right carries a catalogue entry. Think of the back of each card as bearing a small mark. Turn over the Magog card. It has the mark for the entry. The son, were we to include him, would be a person.

The proof still ends in the same word, `decide`.

An editor reviewing a change to a proof often looks first at the lines after the word *by*. In this case the consequential changes are all above it. The earlier claim is false. The new one is true. They deserve separate places in the history of the book.

## Can the computer tell us whom John meant?

Try reversing the experiment. Keep the two catalogue entries intact. Give the person’s card the place in the pair that the current model assigns to the land. Ask for the absence of the place instead. Much the same machinery will confirm the new arrangement.

That tells us where to direct a serious disagreement about the reading. Look at the expression that selects the second card, at the passages offered to justify that selection, and at other possible uses of the names. A replay of the existing proof will faithfully repeat the choice already made.

There is a reason to be glad that the formal statement exposes the selection. A printed index might simply file the reference under *Magog*. We would have to infer how much the editor thought the reference established. Here we can point a finger at the exact place where the land enters.

## The fourth word

At Bet Sherai, in the Jerusalem Talmud, a father and a visitor have the same name for three words out of four.

The [model of Terumot 8:3:29](https://github.com/firstpair/verifiedtalmud/blob/104d875724e467f272a579a858723d1e6e183a18/VerifiedTalmud/TheTwoYohanansAtBetSherai.lean) gives us a particularly nice experiment. Suppose we made three paper slips from the story, starting at the introduction of Yishmael’s father, at the arrival of the visitor, and just before the words “my father”. Each slip contains a title, a given name, the word *ben*, and one more word.

| Slip | Words to pass over | Four words, transliterated |
| --- | ---: | --- |
| Introduction | 62 | Rabbi Yoḥanan ben Beroka |
| Visitor | 68 | Rabbi Yoḥanan ben Nuri |
| Father | 73 | Rabbi Yoḥanan ben Beroka |

Fold the fourth word under on each slip. All three now look alike. The name lookup in this particular model declines to identify the common opening. It recognises two complete names, and this fragment is neither of them.

Unfold the slips. The introduction agrees in full with the name beside “my father”. The visitor’s name differs in the fourth word. A second theorem tries both assignments of the roles, using a Boolean switch to exchange them. Only one assignment puts the introduced name in the father’s position and a different name in the visitor’s.

Notice the ingenuity of the question. We often test a reading by looking for a match. Here the neighbouring man supplies a very plausible wrong answer. The proof has to exclude it. A reader editing another name entry could borrow precisely that device. Find the most tempting rival in the same passage and give the argument a chance to choose it.

## Seven men, six spellings

There is a limit to what a longer name will buy us.

In the [roster in Bava Batra 123b:3](https://github.com/firstpair/verifiedtalmud/blob/104d875724e467f272a579a858723d1e6e183a18/VerifiedTalmud/SevenNamesAndTwoJozabads.lean), the second name and the fifth have exactly the same stored Hebrew token, ויוזבד. The model has a list of seven words and, beside it, a list of seven person records. The two positions carry distinct identifiers for Jozabad. The theorem checks that the words agree and the records differ. Remove repeated spellings and six remain.

On the page, the second Jozabad has the good fortune to be visible. In a database built by turning the spellings into a set, he might have disappeared before anybody thought to ask about him.

What have we learnt historically about the two men? The evidence for repeated spelling is in the word list. The evidence for distinguishing positions is in the ordering. Giving the two positions separate personal identities is an editorial act recorded in a second list. The proof makes all three operations available for inspection.

The three stories give three different instructions to the indexer. For Magog, retain the kind of object. For the two Yoḥanans, retain the discriminating word. For Jozabad, retain the occurrence even when there is no discriminating word. A uniform rule to make every label unique would obscure the reason each case is interesting.

## Two names a few thousand lines apart

While the Bible catalogue was being revised we saw seven reports of an unknown identifier, `Catalog.hurl`. In another run of snapshots we saw six reports about `Catalog.appaim`. Both errors arose while compiling the same file of keys. They required quite different repairs.

The key for Hurl tried to use a declaration that the particular catalogue in the snapshot no longer supplied. A glance at the end of the word suggests a familiar confusion between a lower-case *l* and an *i*. The files give us a way of checking that guess. The old table already contained **both** Huri and Hurl. Substituting Huri everywhere would have put a person in a slot reserved for a spelling. The [recorded change](https://github.com/firstpair/verifiedbible/commit/0b05912d5ab16c0f8767faa379b03da1fe6b7d15) keeps the person `huri` and changes the spelling key to `huri-douay`.

The reason to keep a spelling of its own is visible in two verses. In [Numbers 13:6](https://github.com/firstpair/verifiedbible/blob/47c31b014bdcd31ff7e5e8c7efe84ee8a9f590a5/Canon/Books/BNum.lean#L520) the printed Huri is the father of Saphat. The record for the person has a key beginning with *hori*. In [1 Chronicles 5:14](https://github.com/firstpair/verifiedbible/blob/47c31b014bdcd31ff7e5e8c7efe84ee8a9f590a5/Canon/Books/B1Ch.lean#L211) a printed Huri occurs between Abihail and Jara in a genealogy. This time the person has the key *huri*. The two verses share one spelling key. A reader might quite reasonably want to find both before deciding which Huri to follow.

Appaim, on the other hand, was right there. Lean could even tell us the type of the thing it had found. The key constructor expected a catalogue entry and had received a person. The [current key](https://github.com/firstpair/verifiedbible/blob/47c31b014bdcd31ff7e5e8c7efe84ee8a9f590a5/Canon/Keys.lean) uses the person constructor and supplies the key text. The adjacent record gives the printed spelling *Apphaim*, with the extra h a reader will find in [1 Chronicles 2:30–31](https://github.com/firstpair/verifiedbible/blob/47c31b014bdcd31ff7e5e8c7efe84ee8a9f590a5/Canon/Books/B1Ch.lean#L96).

Thirteen messages. Two recurring mismatches. We caught working files in the middle of revisions, so neither the count of messages nor the fact that two files disagreed for a while tells us how many mistakes their authors made. The log is wonderfully good at telling us what the machine saw. It knows very little about the circumstances in which somebody was typing.

A false proposition, a missing name, and a value of the wrong type once occupied adjacent lines in our notes. Only one of the three had survived long enough for Lean to judge it false.
