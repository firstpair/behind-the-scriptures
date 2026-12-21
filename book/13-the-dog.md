# The dog goes on ahead

Take a finger and cover the second half of this verse.

> And Tobias went forward, and the dog followed him, and he lodged the first night by the river of Tigris.

In [Douay Tobit 6:1](https://github.com/firstpair/verifiedbible/blob/47c31b014bdcd31ff7e5e8c7efe84ee8a9f590a5/Canon/Books/BTob.lean#L149) you have just put your finger over the river. Now ask a friend with the Synodal text to do the same.

Your friend has a very short verse to work with. In [the Russian book](https://github.com/firstpair/verifiedbible/blob/47c31b014bdcd31ff7e5e8c7efe84ee8a9f590a5/Versions/ru/BTob.lean#L124) it reads *И перестала она плакать.* She stopped crying.

The dog has left already. The river is still to come.

## Where the dog went

The dog is in 5:17, at the end of a much longer speech and departure. Its entry in the Russian table points to three addresses in the English book, 5:21, 5:22 and 6:1. The sentence about the end of the weeping points back to 5:28. The travellers reach the Tigris at 6:2. That entry also points to the English 6:1. A verse after that the fish appears.

Here is a remarkably easy way to make up a fact about a verse. Start at the Russian dog. Cross to English 6:1. Look up every Russian verse that corresponds to that English verse. Return with a piece of information about the river and attach it to the dog’s verse.

Both crossings were licensed by the index. The inference was ours.

| In the Russian text | What we find there | Links to Douay |
| --- | --- | --- |
| 5:17 | The dog sets out | 5:21, 5:22, 6:1 |
| 6:1 | The weeping ends | 5:28 |
| 6:2 | Night by the Tigris | 6:1 |
| 6:3 | A fish appears | 6:2 |

The two Russian verses have a common neighbour in the English text. They have quite distinct contents. A reader looking for a river in Russian will want the verse that actually has the river. Reversing a link is a useful courtesy to the reader. Treating all verses connected by any chain of links as interchangeable is a recipe for putting a great many things in the wrong chapter.

This example gave us a way to explain the difference between two announcements of completion that came out of the Bible worker.

## The smaller Bible that finished first

We had a selector for Bible arguments. We also had one for quotations and two families of index proofs. When applied to the last snapshot, they gave us this inventory.

| What we asked for | Names |
| --- | ---: |
| Arguments in Bible | 13,539 |
| Quotations | 3,472 |
| Canon | 184 |
| Register | 179 |
| **First selection** | **17,374** |

The run finished. The last batch had 48 targets. The two kernels each checked 70,980 items. The worker twice asked for a fresh reading of the source tree near the end. It wrote a completion line carrying the identity of the edition it had just finished.

By then we had already set a second group of workers going. We had asked a different question about the inventory. Suppose we set aside our knowledge of the project’s organisation and go through its own Lean sources looking for named theorem declarations. As we pass into and out of namespaces, record the full name we would need to request each theorem from the translator. What turns up?

| Additional family | Names |
| --- | ---: |
| Versions | 1,242 |
| Variants | 191 |
| Editions | 166 |
| Concordance | 144 |
| Citations | 50 |
| Psalter | 35 |
| Maritime | 23 |
| **Second selection** | **1,851** |

The extra pass had to agree with the old one wherever the old one had already looked. We compared names for each of those modules. We checked for collisions between modules. The new list brought the total to 19,225. That number has a very particular definition. It counts explicit named theorems in the source style of this edition. It excludes definitions, local steps inside proofs, declarations created behind the scenes by Lean and the separately counted Talmud imports.

A theorem could have been carried along as a dependency in a previous job and still have no receipt as a target in its own right. A reader asking for it by name deserves the same answer as a reader who arrived by the front door.

## The difference between nothing and nothing

Some awkward verses were waiting behind that door.

An Italian page has a numbered position at which the editors found only punctuation. The [inventory of gaps](https://github.com/firstpair/verifiedbible/blob/47c31b014bdcd31ff7e5e8c7efe84ee8a9f590a5/Versions/Missing.lean) mentions two such marks in Sirach. The position can be retained without offering a piece of verse text for comparison.

Hebrew Genesis 49:32, on the other hand, has eight perfectly good words about the purchase of a field and the cave in it. In the table of direct Douay parallels its list is empty. We can follow the matter of the purchase at Douay 49:30. The [theorem called purchase](https://github.com/firstpair/verifiedbible/blob/47c31b014bdcd31ff7e5e8c7efe84ee8a9f590a5/Editions/Coverage.lean#L46) requires the empty list, the eight words **and** a particular reading at that other address. Filling the empty list with a helpful guess would break the proof.

Another such case is the heading of the Song of Songs. Here the two editions can both supply the numbers 1:1. The Hebrew title has a separate identity. Even an exact match of the numbers fails to establish the kind of parallel the editors wanted.

The two Hebrew entries get contextual readings. For Greek, Italian and Latin the list of verses with text and no Douay parallel has length zero under these rules. For Russian its length is fifty-one.

What is a translator to do with a psalm that has no place at all in the other book?

## After the last psalm

Near the end of a [table of Russian readings](https://github.com/firstpair/verifiedbible/blob/47c31b014bdcd31ff7e5e8c7efe84ee8a9f590a5/Versions/Supplement.lean#L50) are seven lines for Psalm 151. There is a shepherd, a musician, a singer who is heard, a call, a group of brothers, a challenge and a sword. Each line pairs an address with a proof. The table gives a way into this psalm which starts and ends in the edition in which we found it.

Read the [fifth argument](https://github.com/firstpair/verifiedbible/blob/47c31b014bdcd31ff7e5e8c7efe84ee8a9f590a5/Versions/Readings.lean#L333-L337). The singer finds his brothers impressive. They have been passed over. How much of the family do we need to put into the proof?

One brother will do.

Suppose the rule were that every impressive person is chosen. Give the rule our one impressive brother. It returns evidence that he is chosen. The other thing we know about this brother is that he was passed over. There goes the rule.

There is an agreeable place to see the translation at work. Look at the last line in each language. In Lean we have `rule _ stature`. In [the AnTT proof](https://github.com/firstpair/verifiedbible/blob/871e5ff16cc5a01081caace9b12b58c1e5f4f412/AnTT/sources/src/Versions/Readings.antt#L978-L981) we have `rule brother stature'`. Whose stature? Lean worked it out. The translator has written the answer in the space we left.

The formal statement has a parameter called `brother`. Its type is person. You can search the premises in vain for a family tree. The refutation works for any person with those two properties. The verse supplies the occasion to think of a brother. The argument has already travelled further.

It would be easy to travel too far. Try concluding that nobody impressive is ever chosen. Imagine a second brother, just as impressive, who is chosen. The first is still a perfectly good witness against the universal rule. Our stronger conclusion has collapsed. The Lean theorem stops in precisely the right place for that experiment.

The [inventory and coverage proofs](https://github.com/firstpair/verifiedbible/blob/47c31b014bdcd31ff7e5e8c7efe84ee8a9f590a5/Versions/Supplement.lean#L62) do something less literary and just as necessary. The addresses of the fifty-one entries have to agree, in order, with the inventory. No address may occur twice. Looking up a successful local reading in Russian has to work exactly at the unpaired addresses.

If we had stopped with the first worker’s announcement, we could still have said an impressive number of things about Bible arguments. We could have given someone an English verse containing both a dog and a river. We would have had no target receipt for the little refutation in the psalm after the last psalm.
