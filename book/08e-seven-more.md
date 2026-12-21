# Seven more by asking for less

Here are two verses. We have removed all the information that came back with them except the addresses. See how far you get.

[Genesis 7:22](https://bible.yachts/#read/Gen.7.22). Everything on earth in which there was the breath of life died.

[Esther 7:10](https://bible.yachts/#read/Est.7.10). They hanged Aman on the gibbet he had prepared for Mardochai, and the king’s wrath ceased.

We thought about the manner of death. We tried the destruction of the wicked. We could make quite a good case for a moment when judgement was complete.

We had the wrong verse of Genesis.

## The missing middle

In [Zevachim 113b:2–4](https://github.com/firstpair/verifiedtalmud/blob/448b26fac52a38d5c1605f9d49daa2af772ae5df/VerifiedTalmud/DryLandAndTheBoilingFlood.lean), Reish Lakish presses Rabbi Yoḥanan on the fate of those on dry land. How could they have died if the Flood had spared the land of Israel? The heat could have reached them. The discussion brings in Rav Ḥisda and the tradition of the boiling waters.

Now read one more line of Genesis, a little way on. The wind has passed over the earth. The waters have abated.

It is [Genesis 8:1](https://github.com/firstpair/verifiedbible/blob/47c31b014bdcd31ff7e5e8c7efe84ee8a9f590a5/Editions/he/BGen.lean#L216) that goes beside the end of Esther. Listen to the verbs. The waters subside. The king’s hot anger subsides. The discussion can move between heat and wrath, between the cooling of the waters and the cooling of a king.

The verse that made sense of the pair had fallen straight through our net. The Talmud gives just two words after the reference, וישוכו המים. Our Hebrew Bible gives וישכו המים. Even had we forgiven the extra vav, we had set a minimum of three consecutive words for an ordinary match. There was no third word to find.

The two quotations which **did** get through, [four words about those on dry land](https://github.com/firstpair/verifiedbible/blob/47c31b014bdcd31ff7e5e8c7efe84ee8a9f590a5/Quotations.lean#L13441) and [three about the king’s anger](https://github.com/firstpair/verifiedbible/blob/47c31b014bdcd31ff7e5e8c7efe84ee8a9f590a5/Quotations.lean#L8461), share a proof. We had used that proof in [Genesis](https://github.com/firstpair/verifiedbible/blob/47c31b014bdcd31ff7e5e8c7efe84ee8a9f590a5/Bible/TorahAgreements.lean#L29) to examine the possibility of death without inundation and in [Esther](https://github.com/firstpair/verifiedbible/blob/47c31b014bdcd31ff7e5e8c7efe84ee8a9f590a5/Bible/EstherAgreements.lean#L30) to compare two discussions of the Flood. The search had brought us close enough to find the missing words by turning one page.

For a little while we wanted to lower the threshold to two. Then we remembered the mast. There would always be some decisive word just over the edge of the piece we had checked. That made us all the more anxious to give you the way back to the paragraph.

## Try the two searches

Here is the experiment in a form you can repeat with four slips of paper. On two write the names of the quotation checks for Numbers 11:5 and Proverbs 30:20. On the other two write the names of the Bible arguments about eating. Look in all four proofs for the full name of one Talmud result. You should find `Talmud.FishEatenFreely.consequence`. Numbers is inside the English water index. Proverbs is outside. Keep the pair.

We asked Lean to do this across all 3,472 checked Hebrew quotations. A quotation can cover more than one English address. All its addresses must fall on the same side, and a single Bible argument on that side must cover them all. The argument at the other end may be different. Sharing a page of Talmud, or even a Lean file, will get you nowhere if the four proofs use different results.

Then we changed just one instruction. Instead of drawing the line round all the water verses, draw it round the ninety stories.

| What came back | Water index | Ninety stories |
| :----------------------- | -------: | --------: |
| English verses inside the line | 3,790 | 526 |
| Pairs counted once per shared Talmud result | 230 | 29 |
| Different pairs of quotations | 192 | 23 |
| Different pairs of English addresses | 181 | 21 |
| Quotation pairs with no Bible argument common to both ends | 113 | 6 |

Naomi and the mast are among the 192. They disappear if you ask for just the 113 in the last line. Our argument about the wording of the sale was already at both ends. The fish stay. So do the Flood and Esther.

The [two proofs we wrote for this experiment](https://github.com/firstpair/behind-the-scriptures/blob/main/evidence/Crossings.lean) say exactly when an answer belongs in the list. The numbers are what we got by running it on this edition. We tried it a second way, starting from the exported proof names in [a separate program](https://github.com/firstpair/behind-the-scriptures/blob/main/scripts/crossings.py). It returned the same 259 rows, down to the names of the supporting arguments. This is new work for the book, outside the earlier AnTT run.

The offline HTML edition lets you turn the slips over. You can read both verses, inspect the matched Hebrew, choose the shared result and follow either reading back to Lean. The [complete list](https://github.com/firstpair/behind-the-scriptures/blob/main/evidence/crossings.json) travels with the book. If you are reading on paper, try explaining the next surprise before you turn the page.

Only sixteen of the twenty-three pairs in the smaller search were in the bigger one. How did we get seven **new** pairs by asking for less?

## A boat too large and a boat too small

Come back to where we left Ezekiel, up to his loins in the water. There is a perfectly reasonable question to ask the man with the measuring line. *If I cannot walk any farther, can I swim? Could I take a boat?*

In [Yoma 77b:15](https://github.com/firstpair/verifiedtalmud/blob/448b26fac52a38d5c1605f9d49daa2af772ae5df/VerifiedTalmud/BoatsOnTheFutureRiver.lean) the discussion tries swimming, a small boat and a large ship. It goes to [Isaiah 33:21](https://bible.yachts/#read/Isa.33.21) twice. Once for the craft with oars and once for the mighty ship. Rav Yosef’s rendering even gives us a fisherman’s boat. You can watch [our argument](https://github.com/firstpair/verifiedbible/blob/47c31b014bdcd31ff7e5e8c7efe84ee8a9f590a5/Bible/Parallels.lean#L65) try the three possibilities.

Both ends of this comparison are thoroughly wet. It could never have come back from the first search. The second time round Ezekiel was still inside, in *A river from the threshold*, and Isaiah was outside. Making the inside smaller had made the outside bigger.

And now you can see why we troubled you with the distinction between a pair of quotations and a pair of addresses. Those two visits to Isaiah, for two different sizes of vessel, give two of our seven new pairs. On a map with a pin for each verse they lie exactly on top of one another.

Another of the seven took us from the belly of the fish to a man standing on a rock.

## A reader for the first edition

When Jonah prays, the Douay has him cry out of the belly of hell. The Hebrew word is Sheol. In [Eruvin 19a:16–19](https://github.com/firstpair/verifiedtalmud/blob/448b26fac52a38d5c1605f9d49daa2af772ae5df/VerifiedTalmud/SevenNamesOfGehenna.lean) Rabbi Yehoshua ben Levi has seven names for Gehenna. Here is Jonah for one of them. Here too is the Psalmist, supplying the pit and the mire. The argument goes on to ask what counts as a name and what is a description. After all our work on names we were very happy in this company.

The Psalm is [40:3 in Hebrew and 39:3 in our English](https://bible.yachts/#read/Psa.39.3). The five shared Hebrew words get the man out of the pit and the mire. Keep reading. His feet are set upon a rock. Go back to [Jonah 2:3](https://bible.yachts/#read/Jon.2.3). He is still in the fish. In the Psalm we had followed the man out of the mire before we stopped to listen to his opening words. He has been heard. Jonah, still inside the fish, can already say as much.

We had come all the way round to [the pot lid](00-the-lid.md#a-kitchen-measure) with which this book began, by way of a question about what to put in an index of ships.

How much of this country had other readers already mapped?

Looking for fellow workers, we found [another party in Eden](https://systemstheology.com/research/language-in-lean/), also working in Lean. Who said anything about *touching* the fruit? Look at the command in Genesis 2:16–17, then at the woman’s account of it in 3:3. We recognised at once our difficulty with the price of the fish. To whom does the statement belong?

And in [Nave’s *Topical Bible*](https://www.biblestudytools.com/concordances/naves-topical-bible/ship.html) we found a fellow indexer who had got to the anchors long before us. Look under *Ship*, then *An anchor*. There are the anchors in Acts. Right alongside them is the anchor of the soul in Hebrews 6:19.

We know what we should like to show him in exchange. Open [An anchor for the soul](https://bible.yachts/#voyage/Heb.6.17). In [five languages](https://github.com/firstpair/verifiedbible/blob/47c31b014bdcd31ff7e5e8c7efe84ee8a9f590a5/Bible/LetterReadings.lean#L150) you can go from the anchor to the veil of the sanctuary without leaving verse 19. Go one verse farther and you have Jesus entering as forerunner. [Our little argument](https://github.com/firstpair/verifiedbible/blob/47c31b014bdcd31ff7e5e8c7efe84ee8a9f590a5/Bible/EpisodeWitnesses.lean#L80) asks where hope has gone and where he has gone. They have gone to the same place. At Joppe we had been trying to show how little a common destination tells you. Here it is the thing we most wanted to keep.

What we can offer a reader of this edition is a way from every verse in the seventy-three books of the English Bible to a proposition and its proof. A name can travel unchanged into Verified Talmud. We can ask for the verse, the person, the ship and the proof to be there **together**.

What would a sailor make of the way our ship is lying when the anchors go out? Whom would a reader of Russian find still on the beach? What might we learn from someone who had spent years with those two words of Genesis?

We can imagine that last reader giving us a rule for admitting a short quotation when the discussion supplies the reference and a second verse explains the comparison. We could run the old and new readings side by side. We could print the other passages the rule let in. We could spend a very good evening disagreeing about them. And tomorrow somebody working on a quite different book could use the part of the argument we had agreed on, by name.

## One last letter

We could not quite bear to leave those two words until tomorrow.

We went back to the proof about Esther. Why had we used **two** discussions of the Flood? We had followed the one in Zevachim. How did the other passage quote Genesis 8:1?

In [Rosh Hashanah 12a:4](https://github.com/firstpair/verifiedtalmud/blob/448b26fac52a38d5c1605f9d49daa2af772ae5df/VerifiedTalmud/BoilingWatersOfTheFlood.lean#L7) there they were. וישכו המים. Letter for letter the reading of the Hebrew Bible on our desk.

Now we could separate two difficulties we had met together. Allow two words, keeping the spelling exact, and we can take you from the subsiding waters to the subsiding anger in Rosh Hashanah. Apply the very same allowance in Zevachim and we are still one letter apart. At the other end of the comparison both discussions give the same three words from Esther.

We made [one more small experiment in Lean](https://github.com/firstpair/behind-the-scriptures/blob/main/evidence/OneLetter.lean). Take the verb as printed in Genesis. Try inserting a vav at every possible place, even before the first letter and after the last. Keep the positions that give exactly the word in Zevachim. Now do the same with Ezekiel’s mast and the ship sale. The experiment reads the words straight out of the two libraries.

For the mast there is one place, after the first letter. For the waters there is one place, after the third.

We have left the 3,472 quotations exactly as they were. You can keep the old rule, check our comparisons and decline to let either of them into the next edition. The next person who comes to work on those two words will have three texts open at the right place.

Here is one pleasure of finishing a Bible in Lean. We can leave the next reader with the means of changing our mind about one word.

Try *fish*.
