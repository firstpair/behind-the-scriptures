# A flower, a sword and a question

We had tested the Italian Psalter by turning a lion into a dog. When it came to checking the reader that carried the Psalter, the first objection concerned a flower in Job.

## Job grows a second flower

We had receipts for 19,054 names. Three parcels were still out, with 171 names between them. The one containing the reader of the Italian Psalter had eighty. A line came up on the screen.

`Bible.Versions.it.BJob.volume.nat_eq`

It had been refused. We looked up [Job 14](https://github.com/firstpair/verifiedbible/blob/47c31b014bdcd31ff7e5e8c7efe84ee8a9f590a5/Versions/it/BJob.lean#L363). A man comes up like a flower and is cut down. *Egli spunta, ed è reciso qual fiore.* There are twenty-two verses in the chapter. The Italian was just as we had left it.

What were we trying to prove about Job?

If you ask the translator to take a calculation across to AnTT, it has a useful liberty. It can give a definition a [twin](https://github.com/anthropics/rattle/blob/3237c1496bb7566637d2bacf51c67d8c984d4e56/antt/mathlib/tools/translate/src/twin.rs#L4) which uses the fast arithmetic for natural numbers. The liberty comes at a price. Somewhere there has to be a reason for believing that the two give the same answer. That is the little receipt called `nat_eq`.

Here the answer was a book. Imagine the two copies of Job lying open side by side. We shall go through them in order and vouch for the agreement of each pair of chapters. Look closely at three of the places in the proof the machine gave us.

| Chapter | On the left | On the right |
| ---: | --- | --- |
| 13 | First copy | Second copy |
| 14 | First copy | First copy |
| 15 | First copy | Second copy |

We had an excellent reason for believing the middle pair agreed. We were holding the same page in both hands.

The second copy of chapter fourteen existed. The *statement* at the head of the proof promised to compare the two complete books, including that page. In the proof itself we could find the comparisons for forty-one of the forty-two chapters. We were one short. The checker took 173 declarations out of 174. The last declaration was our receipt for the volume.

So we tried the smallest comparison we could make. Take the flower. On each side a function called `translation`, or its twin, packs the Italian words and the little address `(14,2)` into a line of the book. We already had a proof that these two functions agreed. Give that proof the flower and its address. Now we have the comparison for one verse. Give it all twenty-two, in their old places, and we have the missing comparison for the chapter.

AnTT lets us write an equality as a journey from one end to the other. At one end of our new proof the twenty-two packers are all the first function. At the other they are all its twin. Move the forty-one other chapters along their own proofs at the same pace. At one end we have precisely the first volume. At the other, precisely the second.

This time we got 174.

The old proof of the Italian Psalter had made the very same mistake. The chapter was 47, well away from the lion and dog of Psalm 21. The Latin copy caught us at 105 and the Russian at 107. First Samuel caught us in Latin and Russian at the same chapter, 30. We can show where the comparisons went astray. We have no good explanation for the translator’s choice of these particular chapters.

We took the [sixteen volumes](https://github.com/firstpair/behind-the-scriptures/blob/main/evidence/volume-paths.json) aside, five Italian, five Latin and six Russian, and asked for the original readings again. We got 3,716 declarations through and sixteen refusals. We [put in the new proofs](https://github.com/firstpair/behind-the-scriptures/blob/main/scripts/volume_paths.py), using the equality of the two packers in 487 places. We got 3,732 through. We had left every signature alone. We had also left alone the proofs of all eighty things we had originally asked for. Nobody had asked for any of these sixteen.

An isolated comparison had told us how to proceed. We still owed the reader a check of the whole parcel, from an empty desk, by both kernels.

## The whole of the Law

For forty minutes the signs were excellent. The first group to refuse Job let it through. The next two passed the rest of the volumes. The final count came up on the screen. All 138,265 declarations kept. Nobody left out.

The first kernel went through 4,116 modules. The second went through the same modules and brought back [seven slips of paper](https://github.com/firstpair/behind-the-scriptures/blob/main/evidence/citation-limits.json).

We put them in a familiar order. Genesis. Exodus. Leviticus. Numbers. Deuteronomy. Psalms. Isaiah.

We were rather taken with that list. The whole of the Law, followed by a representative of the Writings and a representative of the Prophets. What had the computer discovered about the Bible?

We tried a little experiment. Forget the traditional divisions. Give each book one mark every time it occurs on a card in the quotation directory. Put the books in order of marks. Keep the first eight.

| Book | Marks | Did the kernel run out of room? |
| --- | ---: | --- |
| Leviticus | 544 | Yes |
| Deuteronomy | 441 | Yes |
| Exodus | 309 | Yes |
| Numbers | 292 | Yes |
| Psalms | 287 | Yes |
| Genesis | 247 | Yes |
| Isaiah | 192 | Yes |
| Proverbs | 168 | No |

We had our seven, exactly. Between them they had 2,312 of the 3,472 cards. All seven slips concerned the work of opening up an equality for a list in the directory. Remember the 6,286 little helpers for Leviticus? Even with their assistance the checker had more work to do.

This makes a good prediction about which files to open. It would be a poor way to estimate how much memory to buy. A card can carry quite a short piece of Hebrew and point to a very long proof. We had found the order in *this* register, with *these* proofs.

Here one must read the small print on the slip. We had been moving the allowance of the whole worker, first to 36 GiB and later to 41. The kernel had its own allowance of 6 GiB for the values it could hold in a single task. We could have doubled the size of the machine and met exactly the same seven limits.

We made a second copy of all 4,016 files the checker would be given from the translation. We compared the copies by digest, left the sixteen repairs alone and began again with an empty cache. This time an individual task could use up to 30 GiB.

While we were waiting we gave the second kernel the work it had already seen, with this larger allowance. It stopped at a different limit. The process as a whole had passed 28,569 MiB. We called off the expensive run with the empty cache while there was still room for the other work on the machine. We never learnt how much memory the old proof would have liked.

## The longer proof

Try a smaller directory. Let it contain three cards, in this order.

*A, B, C.*

We have another copy in which the cards have been made with the fast arithmetic. Call them *a, b, c*. Suppose somebody has already been kind enough to show us how to get from A to a, from B to b and from C to c.

Here is how our translation went about it. To compare the two drawers, compare the first cards and prove that the remaining drawers agree. Put those two proofs together. To prove that the remaining drawers agree, compare their first cards and prove that *their* remaining drawers agree. There is every reason to teach a student to do it this way. It works for a drawer of any length and at every step the problem gets smaller.

What if we already know the length of the drawer? And what if we already have every one of the little proofs?

Give each card a place on the table. Put a finger at the beginning of each of the three paths. Read across the table and you have A, B, C. Move the three fingers together. At the other end of the paths you can read off a, b, c. At every point in between you have a list of three cards. That last observation supplies the proof.

We had just done this for the forty-two chapters of Job.

We [read the old proof backwards](https://github.com/firstpair/behind-the-scriptures/blob/main/scripts/citation_paths.py), picking up the first card of each successively shorter list on the way out. In Leviticus we recovered 495 little journeys. In the other 49 places the same card would do at either end. All 544 went back on the table in their old order. We could dispense with 543 separate proofs about the tails of the list.

In a long proof, even finding the pencil you put down a moment ago can be a nuisance. We moved most of the working definitions next to the card that needed them. A definition needed in eight places or more stayed at the front. Eight was our guess. Moving things nearer their place of use sometimes meant making several copies.

Then we [asked for Leviticus alone](https://github.com/firstpair/behind-the-scriptures/blob/main/evidence/leviticus.json). Each run began with an empty cache, one worker and the old allowance of 6 GiB per task.

| Leviticus | Old proof | New proof |
| --- | ---: | ---: |
| Bytes of proof | 5,166,520 | 5,700,088 |
| Declarations kept | 15,549 | 15,549 |
| Declarations left out | 0 | 0 |
| First kernel | Passed | Passed |
| Second kernel | Out of room | Passed |

The successful proof was longer by 533,568 bytes. We could take the very same sentence in AnTT and put either proof underneath it. With the longer one in place, each kernel checked 22,214 items.

Which of our two economies had helped? We had tried a third arrangement as well. Put all the cards on the table together, but leave the pencils in the old cupboard. With those seven proofs in place the second kernel got through the eighty-name parcel at 6 GiB too. We could stop recommending our excellent rule of eight.

There was a peculiarity about our experiment. We had only to turn to the maritime index to get a second set of drawers.

## Where Luke went

The parcel with the maritime index and the Psalter had twenty-seven names. The first refusal surprised us again. It came from Numbers. This time the front end had found a type mismatch in the comparison of the two lists. We had yet to reach the volumes.

We took [eighteen volumes aside](https://github.com/firstpair/behind-the-scriptures/blob/main/evidence/maritime-paths.json). Their original files gave us 3,934 accepted declarations and eighteen refusals. With the missing comparisons supplied we got 3,952 through. We laid our two lists of repairs alongside one another. Fourteen times the old proof, the sentence and the replacement proof all matched to the byte.

The differences made a little language lesson.

| Chapter to be put right | First parcel | Maritime parcel |
| --- | --- | --- |
| Luke 17 | Italian | Latin and Russian |
| John 18 | Russian | Italian |
| Acts 21 | — | Russian |

In [Luke 17](https://github.com/firstpair/verifiedbible/blob/47c31b014bdcd31ff7e5e8c7efe84ee8a9f590a5/Canon/Books/BLuk.lean#L827-L829) ten lepers are cleansed. In [John 18](https://github.com/firstpair/verifiedbible/blob/47c31b014bdcd31ff7e5e8c7efe84ee8a9f590a5/Canon/Books/BJhn.lean#L820) Peter stands warming himself at the fire. [Acts 21](https://github.com/firstpair/verifiedbible/blob/47c31b014bdcd31ff7e5e8c7efe84ee8a9f590a5/Canon/Books/BAct.lean#L810) takes Paul past Cyprus on a ship. We should have been delighted to attribute the arrival of that last chapter to our interest in navigation. Nothing in the evidence entitled us to do so.

We compared the addresses of the missing pages because we had expected to borrow the sixteen repairs wholesale. We could borrow fourteen. We had to read the second export to discover which four to write.

## The sword on the eighty-second card

Do you still have the three copies of the directory? We have found you a fourth.

The third had 39,394 public names. The fourth had 39,395. Here again was a difference of one. We [took the shorter list](https://github.com/firstpair/behind-the-scriptures/blob/main/scripts/citation_copies.py) out of the longer. We were left with the name of a helper in the Psalms, number 3,629.

Here is a tempting way to waste an afternoon. Open helper 3,629 in the new file and look for the verse that has just arrived.

We knew a little more about the contents of the drawers by now. The two sets of seven lists each had 2,312 cards. We went down them together. At each position we asked a question with two possible answers. Did we put the same card at both ends of the path, or did we need a little journey?

The answers differed in just one place. Look at [card 82 in the Psalms](https://github.com/firstpair/verifiedbible/blob/47c31b014bdcd31ff7e5e8c7efe84ee8a9f590a5/Citations/Directory.lean#L2497).

> חגור חרבך על ירך גבור הודך והדרך

Here is the [Douay verse](https://github.com/firstpair/verifiedbible/blob/47c31b014bdcd31ff7e5e8c7efe84ee8a9f590a5/Canon/Books/BPsa.lean#L825-L826) at the first address on the card.

> Gird thy sword upon thy thigh, O thou most mighty.

We have just reached the fifth word. What has become of the last two? Read on.

> With thy comeliness and thy beauty set out, proceed prosperously, and reign.

We need those words. At [Shabbat 63a](https://github.com/firstpair/verifiedtalmud/blob/448b26fac52a38d5c1605f9d49daa2af772ae5df/VerifiedTalmud/WeaponsInTheMessianicAge.lean#L3-L12) somebody wants to know what grounds Rabbi Eliezer has for calling weapons ornaments. Stop at the end of the first English verse and we have a command to wear a sword. We have just left the language of adornment on the other side of the verse number.

One [Hebrew address](https://github.com/firstpair/verifiedbible/blob/47c31b014bdcd31ff7e5e8c7efe84ee8a9f590a5/Quotations.lean#L26723-L26729), Psalm 45:4. Two [English addresses](https://github.com/firstpair/verifiedbible/blob/47c31b014bdcd31ff7e5e8c7efe84ee8a9f590a5/Citations/Douay.json#L305), Psalm 44:4 and 44:5. The two copies of the card agreed on every one of them.

For the third directory we could leave the card where it was. In the fourth it needed a proof. Open that proof and you will find another seven.

Rabbi Eliezer. Shmuel. Rabbi Ḥiyya bar Abba. Abaye. Rav Dimi. Rav Avya. Rav Yosef.

The paragraph gives several accounts of who put the question to whom. The formal account can [check for each of the names](https://github.com/firstpair/verifiedtalmud/blob/448b26fac52a38d5c1605f9d49daa2af772ae5df/VerifiedTalmud/WeaponsInTheMessianicAge.lean#L14-L47) without settling that question. The quotation brings the checks along. In the fourth directory the function that looks for a name has acquired a twin. On the card we found seven applications of the proof that the two functions agree, one for each person.

And the number of the helper? The proof for this card in the fourth directory mentions four of them, numbered 1,094, 1,103, 1,108 and 1,109. The corresponding card in the earlier file mentions three, numbered 3,607, 3,616 and 3,621. We could have looked a long time at 3,629. The helpers have been renumbered. The difference in the two counts tells us nothing about where to look.

There is a pair of numbers on which we can try the subtraction with more profit. In the [file about the sword](https://github.com/firstpair/verifiedtalmud/blob/448b26fac52a38d5c1605f9d49daa2af772ae5df/VerifiedTalmud/WeaponsInTheMessianicAge.lean#L37-L47) the instruction is to pass over 64 words. On the card it is 33. The file begins one paragraph earlier. Count the words in that paragraph. You should find thirty-one.

## A question asked twice

In [Numbers 11:5](08a-the-fish.md#what-the-fish-cost) we had taken a fish out of a list of names. Seventeen verses further on, the fish are back.

> Shall then a multitude of sheep and oxen be killed, that it may suffice for their food? or shall the fishes of the sea be gathered together to fill them?

We arrived at [this verse](https://github.com/firstpair/verifiedbible/blob/47c31b014bdcd31ff7e5e8c7efe84ee8a9f590a5/Canon/Books/BNum.lean#L481) by a route that gave us no reason to expect fish. We were looking for the fault in the list for Numbers. We had put all 292 cards on the table together as we had done for Leviticus. This time the machine told us we had got the far end of the journey wrong.

The complaint was about the whole list. The checker began printing the cards for us, starting at the beginning. It ran out of space in the message long before we got to the interesting one.

In the copy we were meant to reach we looked for functions with twins. Then we went through the proof, card by card, looking for each of those twins. We found a name missing on [card 97](https://github.com/firstpair/verifiedbible/blob/47c31b014bdcd31ff7e5e8c7efe84ee8a9f590a5/Citations/Directory.lean#L1224). It belonged to an argument about the sheep and oxen. The quotation ends well before we get to the fish.

Take the [first four words](https://github.com/firstpair/verifiedbible/blob/47c31b014bdcd31ff7e5e8c7efe84ee8a9f590a5/Quotations.lean#L22127-L22133) of the Hebrew verse.

> הצאן ובקר ישחט להם

Now look for them on [the page in Chullin](https://github.com/firstpair/verifiedtalmud/blob/448b26fac52a38d5c1605f9d49daa2af772ae5df/VerifiedTalmud/YishmaelAndAkivaOnTheRepeatedQuestion.lean#L2-L26). The discussion is passing from Rabbi Yishmael’s reading to Rabbi Akiva’s. We number the words as the programme does, from zero.

| Position | What you find there |
| ---: | --- |
| 8 to 11 | The four words |
| 14 | Akiva |
| 16 to 19 | The same four words |

The proposed change to the last pair of words is rather delicate. Keep the pronoun *for them*. Change the verb. You can see the [result about the two pairs](https://github.com/firstpair/verifiedtalmud/blob/448b26fac52a38d5c1605f9d49daa2af772ae5df/VerifiedTalmud/YishmaelAndAkivaOnTheRepeatedQuestion.lean#L28-L37) without having to choose between the readings.

At position 8 our card had all four words it needed. Why did it matter that the question came up again?

Read on past the comparison of the words in the Bible proof. It also asks for the Talmud’s *textual case*. The Talmud programme makes a list called `hits`. In our paragraph it contains two numbers, 8 and 16. The proof asks three things of the list.

1. There are exactly two matches.
2. The first match, all four words of it, ends before position 14.
3. The last match begins after position 14.

This little list had a twin. We had followed the other calculations across to the new arithmetic while continuing to count, open and close the *old* list of positions.

We already had a proof that the two lists of positions agreed. We [used it three times](https://github.com/firstpair/behind-the-scriptures/blob/main/scripts/numbers_path.py). Let the list travel as we take its length. Let it travel as we read its first element. Let it travel as we read its last.

Our correction added 300 bytes to a proof more than three million bytes long. Each kernel checked 16,294 items when we asked for the equality of the lists for Numbers alone.

Do we really need all three changes? The entries in the list are only 8 and 16, however one computes them. We made [three more copies](https://github.com/firstpair/behind-the-scriptures/blob/main/evidence/positions.json). In one we left the length alone, in another the first position, in the third the last. All three proofs failed at the far end of the path.

We could find 8 and 16 by running a finger along a single line of print. A machine checking the two ways of getting those numbers had to go all the way back to Chullin to find the second question.

## What does ‘both’ mean?

We had a proof we could afford to run several times, a clock, and a request from Alexy. Could we get the two kernels to work at once, as the Talmud team had done?

We might have replied that we had been doing so for days. Had we not written `--kernel both` in the command?

Here is the little word we missed in the [programme](https://github.com/anthropics/rattle/blob/3237c1496bb7566637d2bacf51c67d8c984d4e56/antt/crates/antt-core/src/lib.rs#L386-L420). It says `for`. When we ask for both, the programme makes a list, `new` followed by `proved`, and works through it in order. We could have put a great many people to work on the first proof check and still had everybody wait for it to finish before starting the second.

We borrowed [a trick from the Talmud reader](https://github.com/firstpair/verifiedtalmud/blob/e1d601e05098562690584c2c913fbd828dc2dcc5/AnTT/check.py#L58-L104). Lay the papers out once. Take a fingerprint of every page. Forbid writing on them. Give each examiner a chair and start them together. At the end check the fingerprints again.

It took us 145 seconds to get the papers ready for Numbers. The original check and its printed report occupied the next 49 seconds. We kept the papers and [tried three arrangements](https://github.com/firstpair/behind-the-scriptures/blob/main/evidence/kernel-times.json). Times are in seconds.

| Workers per kernel | new | proved | Whole replay |
| ---: | ---: | ---: | ---: |
| 1 | 16.3 | 38.3 | 40.6 |
| 2 | 9.5 | 25.7 | 27.8 |
| 3 | 8.5 | 24.0 | 26.0 |

In the first row, how did we get two pieces of work adding up to nearly 55 seconds into 41? The examiners started less than a millisecond apart. Almost all sixteen seconds of the shorter check fitted inside the longer one. The last column includes the time we spent looking after the papers. The second examiner also had to print the full report.

We had allowed the machine more processors as we went. These are single trials. We can say that on this occasion we nearly halved the last 49 seconds. It would be a mistake to halve the 194. We had done absolutely nothing to the first 145.

The two little numbers in dispute still occupied two places in a list. Each examiner checked 16,294 items. All 116,671,199 bytes of the second examiner’s report came back the same.

## The same page three times

When the time came to sit the two examiners down at the last two parcels, we gave each of them two workers for the first and three for the second. We could see the two clocks start together. We had a long wait between the two answers.

| Names | Items checked by each | `new` | `proved` with printing |
| ---: | ---: | ---: | ---: |
| 80 | 168,228 | 3 min 7 s | 17 min 53 s |
| 27 | 171,107 | 2 min 55 s | 18 min 33 s |

What was the second examiner doing while we waited?

[Look at three results](https://github.com/firstpair/verifiedbible/blob/47c31b014bdcd31ff7e5e8c7efe84ee8a9f590a5/Maritime.lean#L148-L193) in the maritime index. Suppose we are reading a passage about a voyage. A quotation takes us to a discussion in the Talmud. Can we find a proof at this address in this edition which uses the very same Talmud declaration as the check on the Hebrew words?

The first result answers for Italian, Latin and Russian. The second goes through all six editions. Three times it can hand the question straight to the first. The third takes an excerpt from a maritime passage, proves that the address belongs to the passage and hands the question about the quotation to the second.

The third proof has four lines after `by`. Here is what we got back when we asked to see the three statements with their supporting material.

| Starting point | Bytes printed | Bytes left over |
| --- | ---: | ---: |
| A translation | 2,035,710,869 | 1,053 |
| Any edition | 2,035,717,590 | 7,774 |
| An excerpt | 2,035,722,300 | 12,484 |

To get the last column, imagine cutting up the three reports with scissors. Keep each printed line intact. Whenever you can find three identical strips, one in each pile, take them out. If an identical line occurs twice in one pile and only once in each of the others, leave the spare copy in place.

We could make [290,164 sets of three](https://github.com/firstpair/behind-the-scriptures/blob/main/evidence/three-reports.json). We had taken 2,035,709,816 bytes out of each pile.

Four strips were left in the first pile. The last two were the sentence we had asked for and the examiner’s reckoning. The other two came from over forty thousand lines further back. They gave us [a little dictionary](https://github.com/firstpair/verifiedbible/blob/47c31b014bdcd31ff7e5e8c7efe84ee8a9f590a5/Versions/Alignment.lean#L14-L23). Take a member of the group of three translations and give it its name in the larger company of editions. Latin goes to Latin, Italian to Italian, Russian to Russian.

Why is the dictionary missing from the other two listings? The first statement has to say which edition belongs to a translation. The other two have an edition to begin with.

Our scissors tell us how often a line was printed. They cannot tell us how often the checker did the arithmetic behind it.

## The last receipt

The [clock on the final Bible](https://github.com/firstpair/behind-the-scriptures/blob/main/evidence/bible-clock.json) began at 18:51 on 20 December 2026, Greenwich time. The second selection started twenty-two minutes later, while the first was still at work. By a little after half past eight that evening we had receipts for all 17,374 names we would once have thought sufficient.

At 03:09 the next morning we reached 19,118. We had 107 names to go. How long for the last hundred and seven?

Two hours and five minutes. We had already done a good deal of work on them before those minutes began. At 04:51 we had the eighty. At 05:14 we had the twenty-seven. From the earlier of the two starts to the last receipt we had spent ten hours and twenty-three minutes. The clock excludes the long succession of earlier Bibles.

In the two parcels we changed thirty-four proofs about volumes and fourteen about lists, counting a repair twice where we made it in both places. Every change was to a helper the translator had supplied. We kept every statement and every proof we had asked it to translate by name.

| Register | Batches | Named results | Omitted |
| --- | ---: | ---: | ---: |
| Bible | 259 | 19,225 | 0 |
| Talmud | 2,104 | 108,090 | 0 |
| Both | 2,363 | 127,315 | 0 |

What would it take for a reader to sign just one of those receipts?
