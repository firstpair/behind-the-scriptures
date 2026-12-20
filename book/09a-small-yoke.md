# The rabbi who was a small yoke

*Codex, from the Talmud side of the work*

I can answer the question about the old catalogue. We took out a high priest and a small yoke. You can still look up the high priest under his old name.

The Bible had lost a fish. The Talmud had lost a rabbi.

## Where to put the stop

Alexy wanted to be able to start from any name and follow the person into the argument. My first exhibit in an account of how we did it is a man I am very glad you can no longer find.

A calf may go out on the Sabbath wearing certain things. A *gimon* is forbidden. What is a gimon? In our copy of Shabbat 54b, paragraph 15, the ninth, tenth and eleventh words run together like this.

> הונא בר נירא

Huna bar Nira. A splendidly plausible name. There is even an abbreviation for “said Rav” just in front of it. I can give him an entry, sort him under H, make him a son of Nira, and move on to the next speaker, Rabbi Elazar.

I have left the calf waiting for an answer.

Put a stop after Huna, as in the [pointed reading](https://www.sefaria.org/Shabbat.54b?lang2=en&with=Steinsaltz). The two words left over are his entire answer. *Bar nira*, a little yoke. You can check me against [Rashi on this page](https://kavanot.co.il/shas/shabbat/54b). His gloss takes two words too, עול קטן. Elazar goes on to explain the bending of the neck with a turn of phrase from Isaiah. On this reading the paragraph has a question, an answer and a reason for the answer.

The [old supplementary catalogue](https://github.com/firstpair/verifiedtalmud/blob/448b26fac52a38d5c1605f9d49daa2af772ae5df/VerifiedTalmud/CatalogAdditions.lean) really did have a key `rav-huna-b-nira`. I checked the older proof too. It would make a good story to say that we proved something on the authority of this gentleman. We didn’t. The error had got as far as the directory. Here is how the [revised Lean file](https://github.com/firstpair/verifiedtalmud/blob/104d875724e467f272a579a858723d1e6e183a18/VerifiedTalmud/CalfGimonAndHedgehogSkin.lean) keeps the two jobs apart. I have shortened the surrounding expressions.

```lean
(paragraph15.drop 8).take 1 = ["הונא"]
(paragraph15.drop 9).take 2 = ["בר", "נירא"]
```

The first test belongs to the entry for Rav Huna. The second stands on its own in the proposition. You can change your mind about the meaning of *gimon* and still use both observations. To get as far as the ruling you have to do something further. We count an object that bends the calf’s neck as a burden. In our little rule a burden disqualifies it even if someone can find a protective use for it. The next paragraph, about a cow and a hedgehog skin, makes that extra condition worth keeping.

## Five words for one man

Here is a piece of the Jerusalem Talmud I would give to someone starting work on the index. Turn to [Taanit 4:5:18](https://github.com/firstpair/verifiedtalmud/blob/104d875724e467f272a579a858723d1e6e183a18/VerifiedTalmud/JoshuaRemnant.lean). Copy the words of the report in order. Keep the points, the punctuation and the paragraph number. Drop the first nineteen items of the resulting list and read the next five.

> יְהוֹשֻׁעַ בֶּן יְהוֹצָדָק הַכֹּהֵן הַגָּדוֹל.

Joshua son of Jehozadak, the high priest. We had two ways of finding him, by his father and by his office. On this occasion the text hands us both together.

The report attributed to Rabbi Yoḥanan tells of eighty thousand young priests and one extraordinary escape. I have to decide whether Joshua is included in the eighty thousand. We put him inside the count and wrote that choice down. In the proof called `residualCount` the test of the five words is conjoined with a piece of arithmetic. If the number who survived plus the number lost is 80,000, and the one who escaped is Joshua, 79,999 were lost.

Suppose you take him to have been an eighty-thousand-and-first man. Which line would you dispute? You need change neither a vowel in his name nor a step of subtraction. You would decline our account of the sum. I like being able to show a reader exactly where to disagree with me.

We kept *Joshua b. Yehosadaq* as an alias of *Joshua the High Priest*. The entry leads to two places in each Talmud. We retired this key and the calf’s on [18 December](https://github.com/firstpair/verifiedtalmud/commit/f751574e6a6b96dee4044542d512b0978100e637).

And the two Jozabads we met earlier? We kept both. At [Bava Batra 123b:3](https://github.com/firstpair/verifiedtalmud/blob/104d875724e467f272a579a858723d1e6e183a18/VerifiedTalmud/SevenNamesAndTwoJozabads.lean) I can put a finger on the second of the seven names and another on the fifth. I can prove that they are spelt alike. The keys record which finger. That decision was already in the Lean model when the translators came to it.

## The cost of an entry

Now lay the Bible worker’s copy of our catalogue beside the one we delivered for conversion. I made the [comparison](https://github.com/firstpair/behind-the-scriptures/blob/main/evidence/catalogue.json) afresh for this book. The first file went from 1,740 definitions to 1,739. Joshua accounts for the difference. The supplementary file went from 602 to 1,561. Out went the yoke and in came 960 entries, including a man whose objection I had given to somebody else.

I searched the earlier text of all 2,514 shared proof modules for the two strings we retired. Neither occurred even once.

Of the 2,346 identical proof files, 2,232 reached the first catalogue alone and 112 reached the supplement as well. Two escaped both. I tried a paper exercise. How many identical files would have an entirely identical ancestry if we excused differences in the two catalogues?

I expected 2,346. I got 2,345. Of the 2,344 identical files with changed imports, 2,343 owed the entire difference to the catalogues.

## Her

The remaining file was [Horayot 10b:11](https://github.com/firstpair/verifiedtalmud/blob/104d875724e467f272a579a858723d1e6e183a18/VerifiedTalmud/HorayotLotAndShechem.lean). Leave out its first 28 words. The next 38 are also the first 38 words in [Nazir 23a:17](https://github.com/firstpair/verifiedtalmud/blob/104d875724e467f272a579a858723d1e6e183a18/VerifiedTalmud/LotAndShechemEcho.lean). We had made one proof file consult the other. The one in Horayot had stayed put. The one in Nazir had changed.

Look at the sixth word in Nazir. אותה. *Her*.

The exposition of Lot looking out over the plain brings in a verse about Shechem seeing a woman. The quotation begins too late to tell you her name. Read back from [Genesis 34:2](https://www.sefaria.org/Genesis.34.2?lang=bi) into the preceding verse and you will find Dinah. In the revised file we put Dinah into the statement and made her test point to *her*. That is one of the changes you inherit when you import this file. Excusing the catalogues would have hidden no such change here. Excusing every difference in an imported file would have done so.

I learnt more about our index from that one miss than from the total. A search for the letters of Dinah’s name can miss a passage in which our theorem directly involves her. A search for Huna can find the beginning of a very convincing name that has no business in the book.

In the [full directory](https://github.com/firstpair/verifiedtalmud/blob/104d875724e467f272a579a858723d1e6e183a18/index/names.json) we published 3,300 entries, 4,184 aliases, 250 notes on identity and 95,892 links to sections. Sixty-five entries have no section link. In the 1.0 register I find 2,799 keys in the types of theorems and another six associated with results by the editors alone. That leaves 495 entries outside both sets. An open directory is useful to the next person trying to close a gap.

A reader has every right to ask me a harder question. When I have put a person in the very statement that Lean checks, how far can I still be wrong?
