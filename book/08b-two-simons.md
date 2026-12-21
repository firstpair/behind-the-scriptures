# Two Simons at one address

A name has brought you to a house at Joppe. There is still the question of whom to ask for.

Cornelius has sent men to the coast. They have to fetch Simon. Simon is staying with Simon. The directions are unexpectedly good. One Simon is surnamed Peter, the other tans hides, and the tanner’s house is by the sea.

We had almost everything we needed to get this wrong. We had an index of spellings. We knew that Peter could be called Simon. We knew that the tanner could be called Simon. We knew that both men occurred in [Acts 10:17](https://bible.yachts/#read/Act.10.17). We could even show you a [checked argument](https://github.com/firstpair/verifiedbible/blob/47c31b014bdcd31ff7e5e8c7efe84ee8a9f590a5/Bible/ActsWater.lean#L45) at that address which used both their names and distinguished the host from the guest.

Now cover the verse with your hand and ask which of them is called Simon *in that verse*.

## At the gate

The verse opens with **Peter** wondering what his vision meant. The visitors, meanwhile, have been enquiring for **Simon’s house**. There is just one Simon on the page. It is the tanner. In the very next verse the men call out and ask for Simon. This time it is Peter.

In verse 32 Cornelius repeats the directions. You may have both Simons now.

That little turn at the gate cost us a general rule. For a spelling we had collected all its possible bearers. For a verse we had collected all the people in it. Surely the people common to the two lists would do. In verse 17 that would have given Peter a house.

Have a look at the [exception beside Simon](https://github.com/firstpair/verifiedbible/blob/47c31b014bdcd31ff7e5e8c7efe84ee8a9f590a5/Concordance/Uses.lean#L294). We had to be able to say, here, at this address, leave Peter out of the answer to *Who bears this spelling?* Keep him in the answer to *Who is in this verse?* There are 227 exclusions in the table. We made Lean [check the two answers](https://github.com/firstpair/verifiedbible/blob/47c31b014bdcd31ff7e5e8c7efe84ee8a9f590a5/Concordance.lean#L258) for verses 17 and 32 together. A repair that barred Peter from the house for good would fail the second test.

There was an equal danger in deciding that a word could have only one bearer at a time. Read [Tobit 4:1](https://bible.yachts/#read/Tob.4.1) up to the comma. Tobias thinks his prayer to die has been heard and calls Tobias his son. Try giving either of those men the other’s future.

Sometimes we could offer the reader a word and very little more. There is a splendid *Caesar* in the middle of the storm in Acts 27:24. The assurance given to Paul is that he must stand before Caesar. We can take you to [the title on the ship](https://bible.yachts/#person/caesar?at=Act.27.24) without deciding for you how to identify the emperor. Across the English book 11,480 links from spellings to verses have a note where somebody might reasonably have hoped for an identified bearer.

## A son in the wrong drawer

The conversion worker has already shown you the [two Magogs](01-magog.md#what-was-on-the-cards). The detail we cared most about keeping was the **equality** in the [repaired theorem](https://github.com/firstpair/verifiedbible/blob/47c31b014bdcd31ff7e5e8c7efe84ee8a9f590a5/Bible/ApocalypseJudgment.lean#L23). The two identifiers, once you strip off what sort of thing each identifies, really do both say `magog`.

There was an easy way to get rid of that embarrassment. We could have changed the son’s identifier. But we had borrowed the very person called Magog from the Talmud. We had gone to some trouble to arrange that a writer in one library could pass David, say, to a writer in the other. The Bible’s [David](https://github.com/firstpair/verifiedbible/blob/47c31b014bdcd31ff7e5e8c7efe84ee8a9f590a5/Bible/Catalog.lean#L1862) is the Talmud’s `king-david`, even though the two labels differ. There are 429 such agreements of identity. How odd to throw one away the first time it taught us something about the poverty of a label.

So we kept the equality and made the list say which sort of Magog we had put beside Gog. You are quite at liberty to disagree with our reading of Revelation. You can disagree very precisely.

When [Hurl disappeared](https://github.com/firstpair/verifiedbible/commit/0b05912d5ab16c0f8767faa379b03da1fe6b7d15) we wanted to keep the reader who arrived with the book open at *Huri*. How was that reader to know to look under *Hori* for the father of Saphat in Numbers? We gave the printed word an address of its own. You can start with [Huri](https://bible.yachts/#person/huri-douay), take the road into Numbers or the one into Chronicles, and discover whom the indexers thought you had met on each road.

For [Appaim](https://github.com/firstpair/verifiedbible/blob/47c31b014bdcd31ff7e5e8c7efe84ee8a9f590a5/Canon/Books/B1Ch.lean#L96) our best directions were a death and a birth. Nadab has two sons. Saled dies childless. The next verse gives Apphaim a son, Jesi. We wanted to be able to go from Jesi to his father and from that father to the brother whose line ended. The [change in the catalogue](https://github.com/firstpair/verifiedbible/commit/21da7c1b8c55c709a659c26b430410afd5f455de) took Appaim out of the collective peoples and made him a person. *Apphaim* with the h remained the spelling.

Looking him up again to write this, we found something we had missed. His [key](https://github.com/firstpair/verifiedbible/blob/47c31b014bdcd31ff7e5e8c7efe84ee8a9f590a5/Canon/Keys.lean#L619) says person. His [profile](https://github.com/firstpair/verifiedbible/blob/47c31b014bdcd31ff7e5e8c7efe84ee8a9f590a5/Concordance/Names/A.lean#L621) still says “Group”, just before it describes him as a son of Nadab. Both lines belong to the edition of 20 December. The proof can hand you the right father while the descriptive label in the same volume is still wrong. Please put a small pencil mark there.

## Who paid the fare

There is an earlier traveller at Joppe whom we should like you to follow all the way into Lean.

[Jonah 1:3](https://github.com/firstpair/verifiedbible/blob/47c31b014bdcd31ff7e5e8c7efe84ee8a9f590a5/Canon/Books/BJon.lean#L12) says *Jonas* once, *Joppe* once, *Tharsis* three times and *the Lord* twice. The repetition is almost enough to get the ship under way. Three times in one sentence we hear where he is going, twice whom he means to get away from.

We want every *Tharsis* lit up when we touch the word. We want a single entry for this verse under *Tharsis*. And we want to be able to get here from *Tarshish* even though that word occurs nowhere in the sentence. You will now see why we had so many answers to the question how many names we had indexed.

| What we counted in the English edition | How many |
| :----------------- | -----: |
| Printed words under the spelling headings, including repetitions | 39,935 |
| Links from the 2,613 spelling headings to verses | 36,864 |
| Links from the general title *Lord* to verses | 9,708 |
| Links from particular subjects to verses | 36,375 |
| All three kinds of link together | 82,947 |

The directory has 7,486 profiles. You can follow a family, a city, a people, a feast, even a piece of Temple furniture. The particular subjects occur at 16,937 English addresses. At every one we owed the reader an argument using each subject we had put there. Sometimes we owed several arguments.

Here is how we paid the debt at Joppe. The [bundle at verse 3](https://github.com/firstpair/verifiedbible/blob/47c31b014bdcd31ff7e5e8c7efe84ee8a9f590a5/Register/Books/BJon.lean#L32) has six readings. The first asks whether paying for a passage guarantees a quiet voyage. Read [the proposition about the fare](https://github.com/firstpair/verifiedbible/blob/47c31b014bdcd31ff7e5e8c7efe84ee8a9f590a5/Bible/Fleets.lean#L147). Someone paid. Someone boarded. There was danger. Suppose payment and boarding guaranteed safety. Apply the guarantee. There is your contradiction.

We know who paid. In the proposition there is no Jonah. Change the heading, give the traveller another name and the argument will travel very well.

Now open [the reading about the destination](https://github.com/firstpair/verifiedbible/blob/47c31b014bdcd31ff7e5e8c7efe84ee8a9f590a5/Bible/ShipNames.lean#L70). We had also been to 1 Kings 10:22, where the king’s fleet sails to Tharsis in our English. Could you identify a vessel from its destination? We made a toy harbour with room for exactly two ships. We gave both the same destination and put Jonah aboard only one. That is enough to defeat the proposed means of identification. It brings neither Solomon nor his fleet into Jonah’s lifetime.

In Lean the two berths are `true` and `false`. The passenger is `Catalog.jonah`.

When [the register takes in a theorem](https://github.com/firstpair/verifiedbible/blob/47c31b014bdcd31ff7e5e8c7efe84ee8a9f590a5/Register/Index.lean#L26), it inspects the proposition as Lean has understood it, including the premises. A name in our explanatory note earns nothing. A name we happen to use in a step of the proof earns nothing either. The verse must carry the key, the reading must belong to that verse, and the key must occur in the proposition. We even left a [test with both tickets](https://github.com/firstpair/verifiedbible/blob/47c31b014bdcd31ff7e5e8c7efe84ee8a9f590a5/Register.lean#L118). Ask for a direct reading about [Jonah among the ships](https://bible.yachts/#person/jonah?at=Jon.1.3&scope=stories). The destination gets through. The fare stays on the quay.

A warning from [Nathan’s lamb](https://github.com/firstpair/verifiedbible/blob/47c31b014bdcd31ff7e5e8c7efe84ee8a9f590a5/Bible/TwoSamuelHouse.lean#L88) belongs here. We had learnt to let the rich man have any flock larger than the poor man’s one. We could do the subtraction without knowing a single name. But it mattered desperately who was telling this story to whom. We put the telling by Nathan to David among the premises and carried it through unchanged into the conclusion. The proof returns the very evidence it was given for that part. Both names qualify. A direct hit tells you where a name enters our statement. You must still read the statement to see how much work it does.

## Two waters with one number

The day we most wanted the name index and the maritime index open together we were looking for Gihon.

The [river in Eden](https://bible.yachts/#person/gihon) and the [spring at Jerusalem](https://bible.yachts/#person/gihon-spring) have the same Hebrew spelling and the same number, H1521, in [our directory](https://github.com/firstpair/verifiedbible/blob/47c31b014bdcd31ff7e5e8c7efe84ee8a9f590a5/Concordance/Names/G.lean#L207). Follow the spring and you have five stops, from the mule on which Solomon rode to the waterworks of Ezechias and the wall by the Fish Gate. Follow the river and there are only two.

One is Genesis 2:13. The other is [Sirach 24:37](https://bible.yachts/#read/Sir.24.37). The river has risen at vintage time and the writer wants to say what knowledge is like.

We had spent so long trying to keep the spring out of Eden that we had almost missed the pleasure of finding a river flowing out of Genesis into a simile.
