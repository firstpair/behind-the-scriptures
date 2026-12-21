# Why a ship’s buyer needs Naomi

Suppose you ask what comes with a ship when you buy it. The person you ask reaches for the book of Ruth.

Where would you have to be for this to seem a perfectly natural thing to do? Open [Bava Batra 73a:3–4](https://github.com/firstpair/verifiedtalmud/blob/448b26fac52a38d5c1605f9d49daa2af772ae5df/VerifiedTalmud/WhatIsSoldWithAShip.lean). The first paragraph offers the ship for sale. In the second you will find, in order, two pieces of the lament over Tyre in Ezekiel and a quite desperate question put by Naomi to Ruth and Orpah.

It is one of the joys of working next door to the Talmud that an association which would take considerable nerve to propose as a new discovery is often sitting there with a reference in brackets.

## What comes with the ship

Mast, sail, anchors, steering gear. We gave the ordinary sale four entries. Let the seller say that the ship goes with everything inside her and our model adds three. There are sacks. There is cargo. There are enslaved people.

We have put the people last here because in the [calculation](https://github.com/firstpair/verifiedbible/blob/47c31b014bdcd31ff7e5e8c7efe84ee8a9f590a5/Bible/Parallels.lean#L54) it is terribly easy to put them nowhere. There is a four and a three and a switch which tells you whether to add them. Lose the words beside the arithmetic and it is possible to work right through the proof of seven without ever learning what a man had purported to sell.

For a moment leave the buyer standing on the quay. Open [Fleets & trade](https://bible.yachts/#waters?group=Fleets+%26+trade) and put the merchants of Tyre in Ezekiel 27 beside the merchants who mourn over Babylon in Revelation 18. We gathered thirty-six different English expressions for articles of trade in the one list and twenty-eight in the other. [Thirteen coincide](https://github.com/firstpair/verifiedbible/blob/47c31b014bdcd31ff7e5e8c7efe84ee8a9f590a5/Bible/Markets.lean#L33). You can choose any of the thirteen and see who dealt in it. If you choose iron you get three places in the books, two in Tyre and one in Babylon. It contributes one to the thirteen.

One of the thirteen is *slaves*.

At [Ezekiel 27:13](https://bible.yachts/#read/Ezk.27.13) the next words in the list take you to vessels of brass. At [Revelation 18:13](https://bible.yachts/#read/Rev.18.13) you have come through the cinnamon, the oil, the flour, the beasts, the horses, the chariots. After *slaves* there is just one entry left.

> and souls of men.

We gave [those last words a line of their own in Lean](https://github.com/firstpair/verifiedbible/blob/47c31b014bdcd31ff7e5e8c7efe84ee8a9f590a5/Bible/Markets.lean#L49). They occur in only one of our two inventories. If you ask for what the laments have in common, the answer will end one item too soon.

Back at the sale of the ship we did the calculation in both directions. Under that inventory you get seven categories exactly when the seller includes everything. You get [the ordinary four](https://github.com/firstpair/verifiedbible/blob/47c31b014bdcd31ff7e5e8c7efe84ee8a9f590a5/Bible/GateAndGiftAgreements.lean#L179) exactly when he leaves that provision out. An anchor goes with the ship either way.

What, though, are the things denoted by the words in the inventory? A mast is easily come by in Ezekiel. The builders of Tyre have taken cedar from Lebanon to make one. Two verses farther on there is the embroidered linen from Egypt for the sail. Then Rabbi Ḥiyya explains the anchors, and there is Naomi.

Imagine that I could marry tonight, she says in effect. Imagine that I could bear sons. Would you wait for them to grow up? Would you remain bound, meanwhile, unable to marry?

Turn to [Ruth 1:13](https://bible.yachts/#read/Rut.1.13) in the Douay. You will read about growing old before you marry. There is no anchor in sight. Our first instinct on finding something as good as this was to want it in the maritime index. We are glad the [list of water subjects at the end of the verse](https://github.com/firstpair/verifiedbible/blob/47c31b014bdcd31ff7e5e8c7efe84ee8a9f590a5/Canon/Books/BRut.lean#L22) is still empty.

The route there is worth keeping.

## The thirty-second word

Try the following with the [list of words in the discussion](https://github.com/firstpair/verifiedtalmud/blob/448b26fac52a38d5c1605f9d49daa2af772ae5df/VerifiedTalmud/WhatIsSoldWithAShip.lean#L7). Take the second paragraph, the one numbered 4. Count its opening abbreviation as a word. Count the little bits of the references in brackets too.

At the thirty-second word you have עוגין, the anchors. At the fifty-first you have תעגנה in Naomi’s question. If you are doing this in Lean, begin counting at zero and ask for positions 31 and 50. Our [proof about the wording](https://github.com/firstpair/verifiedbible/blob/47c31b014bdcd31ff7e5e8c7efe84ee8a9f590a5/Bible/GateAndGiftAgreements.lean#L192) makes you supply both words and checks the presence of Rabbi Ḥiyya in the discussion. It can do all that without knowing Hebrew.

We admire the economy of the comparison. What is a ship at anchor doing? She can go no farther for the time being. And how long, asks Naomi, should a young woman have to stay where she is? When we next read the inventory, an anchor had acquired a duration.

That last sentence is ours. The Talmud gives us the juxtaposition. Lean can tell us whether we have transcribed the two words and their positions correctly. Neither undertakes to certify what we heard, or a history of the two words.

There is a further small surprise for anyone who follows [the checked quotation for the mast](https://github.com/firstpair/verifiedbible/blob/47c31b014bdcd31ff7e5e8c7efe84ee8a9f590a5/Quotations.lean#L11195). Read the Hebrew that the two editions have in common.

ארז מלבנון לקחו לעשות

Cedar from Lebanon they took to make …

There the agreement stops. **The mast itself is missing from the match.** In [the Hebrew Bible we used](https://github.com/firstpair/verifiedbible/blob/47c31b014bdcd31ff7e5e8c7efe84ee8a9f590a5/Editions/he/BEzk.lean#L750) the next word, stripped of its points, is תרן. In the citation it is תורן. One extra letter, a vav. Both texts go on to give us the mast. Our test of consecutive identical words has already finished its work.

If we had offered you that little window of four words as a sufficient account of what was being quoted, we should have sold you the ship without her mast.

## What the woman ate

Now we can go back for our fish.

[Rav and Shmuel in Yoma 75a:6–7](https://github.com/firstpair/verifiedtalmud/blob/448b26fac52a38d5c1605f9d49daa2af772ae5df/VerifiedTalmud/FishEatenFreely.lean) divide over the recollection in Numbers. One takes it to be about fish. The other takes it to be about sexual relations now forbidden to the speakers. The paragraph gives us the pair of names and then “one said” and “one said”. We have left you the pleasure of resisting the impulse to fill in the names a second time.

Surely the deciding word is *ate*. There it is in the [seven words we checked](https://github.com/firstpair/verifiedbible/blob/47c31b014bdcd31ff7e5e8c7efe84ee8a9f590a5/Quotations.lean#L22145). What did they eat?

The answer comes from [Proverbs 30:20](https://bible.yachts/#read/Pro.30.20). An adulterous woman eats, wipes her mouth and says she has done no evil. Is eating always eating?

And if the speakers really meant fish, what about *free*? For that the discussion has a wonderful little scene of its own. When the Israelites drew water there would be little fish in their jars.

We had made a price list for a memory. Here was somebody else wondering how the fish had come to be free and going right down to the vessel in which the water was drawn.

In [the Numbers reading](https://github.com/firstpair/verifiedbible/blob/47c31b014bdcd31ff7e5e8c7efe84ee8a9f590a5/Bible/MarineAgreements.lean#L42) we gave ourselves two decisions. Do we rely on the verb for eating? Do we allow the euphemism here? In this little model we get the literal argument from the verb exactly when we rely on it and decline the euphemism. In [the Proverbs reading](https://github.com/firstpair/verifiedbible/blob/47c31b014bdcd31ff7e5e8c7efe84ee8a9f590a5/Bible/ProverbsJudgmentAgreements.lean#L242) we grant the first point outright. That still leaves the second to decide.

The two readings sit a long way apart in our files. Each uses the very same result from the Verified Talmud, `FishEatenFreely.consequence`. Each of the two checks of the Hebrew words uses it too.

We had set out to honour a correction. The word in the English file really did need changing. Once we had it right, we could at last take seriously the possibility that the speakers meant something else.

## A question to put to the whole book

We knew about Naomi because we had deliberately put her in an argument with Ezekiel. We had written the arguments about the fish in separate parts of the library. Could we recover the second connection without remembering that we had made it?

Take a verse inside the water index. Go to the Lean proof which accompanies a quotation of it in the Talmud. Follow a result used there to another quotation, this time somewhere outside the water index. Require the Bible readings at both ends to have used that very result too.

Would we get our fish back? What else would come with them?

We went back to the completed Bible to try it for this book. One of the first places the search took us was the foot of a gallows in Persia.
