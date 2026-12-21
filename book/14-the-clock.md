# How much longer?

When we asked for an actual estimate of the time left, the Bible worker had a remarkably convincing wrong answer available.

Here is a little of its diary. The time starts with the launch of the final main run. All three rows concern exactly the same snapshot. The job had seven worker slots. Some of the other work on the machine was running at the same time.

| Seconds elapsed | Targets through | Still to come |
| ---: | ---: | ---: |
| 4,690 | 17,314 | 60 |
| 5,324 | 17,326 | 48 |
| 6,314 | 17,374 | 0 |

Cover the last two rows with your hand. We have averaged a little under four results a second. Divide 60 by that rate. We should be done in sixteen seconds.

Lift your hand.

Twenty-seven minutes and four seconds.

For the last quarter of the run, a monitor rounding to whole percentages could have displayed 100 per cent. In the other corner of the same display there could have been a perfectly accurate report of zero batches remaining in the queue. The two that still had to finish had already left it.

## The question that weighs half a gigabyte

Of the 164 successful batches in that run, 137 handled the 13,539 arguments. For these batches the middle time was 33 seconds. The slowest took 153.1 seconds. The entire collection of 3,472 quotations went through together in a batch that took 2,044.9 seconds.

The last 48 names took 4,166.6 seconds in their own batch, much of it overlapping the other work. The batch was named after the Book of Wisdom. It also contained Zechariah, Zephaniah, two indexes and the register. How much of the delay can we blame on Wisdom?

We know better than to try to answer that question from the name of a batch. Look at the sizes of the individual statements it printed.

| Target, shortened | Bytes in its report |
| --- | ---: |
| Canon.book_complete | 16,080 |
| Register.water_name_witness | 570,632,979 |

The first and the last in order of size sit in the same archive. The report for a single question about water occupied more space than the sixty smallest argument archives put together.

Here is [the question about water](https://github.com/firstpair/verifiedbible/blob/47c31b014bdcd31ff7e5e8c7efe84ee8a9f590a5/Register.lean#L183). You have chosen a catalogue key, a water topic and a verse. When should a joint search return the verse?

One requirement is that the verse belongs to the topic. There are several ways to meet the other requirement. We may have a reading with a proof that uses the key at this address. The entry can also be supported by what is printed in the verse or by the title evidence recognised by the index. In the formal statement you can see the alternatives separated by two little signs shaped like a V.

Consider what we have undertaken to supply if we print that statement *and everything its terms refer to*. We have named a library. The word “library” on this page costs us seven letters. Following a definition of the library in full will cost us rather more. Then we ask another question that mentions the same library and pay for it all over again.

The 48 individual reports occupied 15,141,966,419 bytes. The archive, which included other files as well, occupied 1,450,848,932 bytes after compression. A person can read the proposition in four lines of Lean. A person would need a fairly particular reason for opening its complete report in a text editor.

That is one measurement of the cost of making an answer inspectable. File size cannot tell us how long the kernel spent checking a proof. In this run we had already seen a single *translation* take over twelve minutes, before anyone could start checking the finished collection of declarations. There were several places to spend the time.

## How Leviticus got into the Psalms

We did have a reason to open one of the big reports. We wanted to find out how much room the [promise we had used in the Italian Psalter](https://github.com/firstpair/verifiedbible/blob/47c31b014bdcd31ff7e5e8c7efe84ee8a9f590a5/Versions/Alignment.lean#L112) took up on its own.

AnTT [prints the statement](https://github.com/anthropics/rattle/blob/3237c1496bb7566637d2bacf51c67d8c984d4e56/antt/crates/antt-core/src/shown.rs#L107) on one line. The first trick was to start at the bottom. The very last line gives the reckoning. Our statement stood immediately above it.

| In printing order | Bytes |
| --- | ---: |
| Everything before the statement | 1,498,800,958 |
| The statement, including its line ending | 4,632 |
| The reckoning, including its line ending | 132 |
| Whole report | 1,498,805,722 |

We kept [the last two lines](https://github.com/firstpair/behind-the-scriptures/blob/main/evidence/statement.json). There are 82,452 other items in the reckoning. Which of them gets the longest line?

Leviticus.

The [list of citations for Leviticus](https://github.com/firstpair/verifiedbible/blob/47c31b014bdcd31ff7e5e8c7efe84ee8a9f590a5/Citations/Directory.lean#L578) starts at 1:2 with a passage from Eruvin and ends at 27:33 with one from Bekhorot. We counted 544 entries. The printed line for the list runs to 33,478,915 bytes before the line ending.

We went back to the very same batch and measured the file of AnTT source that defines the directory. Uncompressed, it took 23,254,497 bytes. **The whole file was smaller than that one line.**

Remember the [constructor we seemed to have lost in First John](06-the-second-reading.md#what-went-missing-from-first-john)? On this single line we found it under its full name `ml.Init.Prelude.List-cons-con` 278,403 times. With its quotation marks, that one name accounts for 8,630,493 bytes. We began to feel some affection for the short names at the top of a file.

We had come by way of a single Italian verse. The promise holds for *any* citation you find by way of a translation, in any book, provided the library meets its conditions. To say what counts as a citation, the statement refers us to a directory. Ask for the contents of that directory and you get Leviticus as well as the Psalms. You could spend a long time looking in the story of Esther for the reason we had to make room for Eruvin.

## The fastest of the slow proofs

We took the surviving receipts for the Talmud and sorted them by duration. It was a little like looking for the last finisher in a race after the field had left the stadium.

| Accepted batch | Targets | Seconds |
| --- | ---: | ---: |
| ChapterEndingsBavaBatra | 96 | 143.5 |
| ChapterEndingsKetubot | 90 | 137.9 |
| ChapterEndingsSanhedrin | 99 | 132.6 |
| WorldAsALidForGehenna, with the lemmas | 2 | 7.0 |

The first three were the longest successful batches. The last line was the **shortest** of all 2,104. The median took 35.2 seconds.

If the only record we had kept were the success table, the world and the pot lid would look like an almost absurdly easy problem. The 308 seconds, 559 seconds and 913 seconds in the refusal log would have vanished. So would the work of separating the two results, inspecting what was left out, reading the source again and finding a different proof.

For anyone keeping a record of a long formalisation, we have a suggestion. Keep a place for attempts which did not produce an archive. Otherwise repairs to your worst problems will steadily remove the evidence of what made them difficult.

We also owe a small debt to the names at the top of this table. Had we stopped after looking up the quickest proof, we might never have thought to open a file about the ends of chapters.

## Keeping a receipt

When the source of the Bible was moving, we had good reason to be generous with the copies of a successful archive. A new edition might use an old batch if the entire test for reuse succeeded. We could let each edition have its own directory, and its own receipt saying how the archive had got there.

We had equally good reason to be very careful when the disk started filling up. Two receipts can have the same target name and refer to different proofs. Two archives of the same length can disagree. Even two archives containing proofs of the same statement might be useful to someone wanting to try a different proof.

For the older snapshots we grouped the files by digest. We kept an independent copy of each of 654 archives that had duplicates, and checked those copies after they arrived on the Mac. We compared the old files *byte by byte* as well. In the worker we made the matching file names point to a common set of bytes. This is the operation called making a hard link. The snapshots keep their addresses. Treating the archives as immutable matters. Someone writing to one of the linked files in place would change what the other names mean.

The operation covered 4,438 redundant copies and recovered 31,374,535,047 bytes. We had taken the live edition out of consideration altogether. The coincidence with the 4,438 reuse messages was satisfying. It was the byte comparisons that gave us leave to do it.

## An honest clock

A progress report became much more useful when we began to say what was still on the desks. How many Lean modules were ready? Which batches had been dispatched? Was the work in translation, in the two checks, in writing the statements, or in compressing and copying them? Had the Mac read the archive and agreed about its contents?

Three workers were already on the extra selection while the main run was finishing. They had their own list of 1,851 names. We could use spare capacity to build some of the Lean modules they would want later. The receiving worker still checked the source digest, the imported objects and the compiler version before using one. This shortened a queue without changing what would count as an answer.

## Trying to get there first

One afternoon we found some spare processors. We thought we could save the reader half an hour.

Three of the remaining parcels would be expensive. We could put them through early and leave the completed work where the ordinary queue would find it. The first was Judith, the one that led us to Esther. That arrangement worked beautifully. The worker took delivery of fifty answers for the price of inspecting a receipt and its contents.

There is an important difference between *ready to be collected* and *I am doing it now*. We had provided for the first message. The second one never went out.

| Job | Early export ready | Ordinary export ready |
| --- | --- | --- |
| Concordance, 24 names | 21:36:10 | 22:02:35 |
| Variants, 28 names | 21:38:06 | 22:08:32 |

The times are in UTC on 20 December 2026. Put a finger on the rightmost entry in the second row. At that moment both of the jobs in the left column were still going. We now had four translators at work on two translations.

We compared the lists of names and the two copies of each export from Lean, byte by byte. The [two comparisons](https://github.com/firstpair/behind-the-scriptures/blob/main/evidence/overlap.json) agreed on all 150,116,130 bytes for the concordance. All 152,998,224 agreed for the variants.

A little after 22:10 the two that had started early were dead. The parent programme wrote `-9` twice. That number tells us that a process received a signal to kill it. The worker had a separate counter for processes killed when it ran out of memory. That counter had gone up by two. We had been sharing an allowance of 28 GiB across the whole worker. We had looked at the spare processors.

One of the last messages concerned a result about Exodus. The other concerned Deuteronomy. On the evidence of those messages it would be wonderfully easy to start taking apart two more proofs, as we had done with the pot lid. They told us which term each translator had recently been working on. They could tell us nothing about the fate of either term in a machine with room to finish it.

We let the scheduled copies run, kept the other jobs out of their way and temporarily raised the allowance of the worker to 36 GiB. The same 24 names passed in the concordance and the same 28 in the variants. Each kernel checked 86,636 items for the first group and 87,990 for the second. We changed no proposition in either group.

A little square beside each job would have served us well. Whoever takes the job puts a tick in the square. For two people in a room this is easy enough to arrange. For two programmes on the same machine, taking the job and making the tick have to be one operation.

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

## Which clock finished?

We can now put a rather good time on the first run. One hour, forty-five minutes and fourteen seconds from its own starting line. That duration leaves out the earlier readings of a changing Bible, the extra selection, the Talmud and the rest of the work of making the two collections available to a reader.

One should always ask which clock finished. In our case one should also ask which Bible.
