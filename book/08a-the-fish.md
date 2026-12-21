# The fish we filed under A

Between Asergadda and Ashan we once had a fish.

It had a perfectly good entry in the first Lean catalogue. Its name was `ash`. We can give you the [minute of its departure](https://github.com/firstpair/verifiedbible/commit/f2c19242cb6263c3b2979473bd77e5d5ce2d05ae), four minutes to midnight on 15 December 2026, Pacific time. We are less certain how it got into the [English file](https://github.com/jesuslovestyler/Catholic-Bible/blob/080adc55a71f3e8a3700fcff7fc20943c530f5be/assets/ot.js) from which we took the text of Numbers.

“We remember the Ash that we ate in Egypt free cost”.

Try reading that aloud. We can get quite a long way into an explanation of the diet of the Israelites before the cucumbers, melons, leeks, onions and garlic begin to make us uneasy. In [Numbers 11:5](https://www.drbo.org/chapter/04011.htm) the missing word is *fish*.

Ash had the modest rank of a spelling worth looking up. We stopped short of making it an Israelite. Even so, in the little procession of names down the page the error had acquired a dignity it never enjoyed in the shopping list. It was alphabetised. It had a type. Lean accepted it.

The first time we came upon the fish we thought we knew exactly what had gone wrong.

## Where we began

The versions we saved make it possible to reconstruct our route through the Bible. It took us to the last Amen rather early. In the [first register](https://github.com/firstpair/verifiedbible/commit/31b008e733c742147a4d2052507878e1f2fefe58) we had already been in all seventy-three books. We had missed more than thirty-five thousand verses.

The early question was how much of an argument we could carry across from one book to another. There were comparisons with the Verified Talmud about Passover, an ox and a messenger. Then a stretch of [Romans 8](https://github.com/firstpair/verifiedbible/commit/8bae16075c057603b9b14c367b1e438511c48df1). Then distances in Eruvin. Then the eviction of Ash. We went hunting for the word *unless*. We followed people with the same name until we could tell their families apart. When we got to the water we stayed a long time.

One hundred maritime arguments went in together. We went back for Jonah, for the covenant after the Flood, for the Red Sea. We went up and down the Jordan. We took the voyage to Rome and went back to Galilee. A route along a river gives you the delightful illusion of travelling through a book in order. Open a list of the places where the Jordan occurs and see how many centuries you cover in a mile.

Here are a few of our stopping places. We have counted the distinct addresses in the lists of verses attached to the arguments at each stop. A verse mentioned twenty times still counts once in the last column. The clock is the one on the commits, in December, on the Pacific coast.

| Dec 2026 | Register | Arguments | Verses reached |
| :---------- | :----------------- | --------: | ---------: |
| 15 at 23:29 | [First comparisons](https://github.com/firstpair/verifiedbible/commit/31b008e733c742147a4d2052507878e1f2fefe58) | 217 | 418 |
| 16 at 01:01 | [At sea](https://github.com/firstpair/verifiedbible/commit/5a3d4c7d8612e55f26b715a0684c3a9b8e63e8ea) | 519 | 1,109 |
| 18 at 21:01 | [All the English text in Lean](https://github.com/firstpair/verifiedbible/commit/04ab590f4900a6e71d9f4e05a74a30504381c997) | 8,072 | 20,784 |
| 19 at 09:32 | [After Second Corinthians](https://github.com/firstpair/verifiedbible/commit/1199623569a693b898066082acc598130e95201a) | 12,369 | 35,568 |
| 19 at 10:38 | [Revelation](https://github.com/firstpair/verifiedbible/commit/9f890c537540a7becef5e7cdd7fa19f113e13622) | 12,597 | 35,811 |
| 19 at 11:05 | [Proofs at each verse](https://github.com/firstpair/verifiedbible/commit/ceba01c5243616cdf9eb2c096f270f2e783c370a) | 12,597 | 35,811 |
| 20 at 11:04 | [This edition](https://github.com/firstpair/verifiedbible/commit/47c31b014bdcd31ff7e5e8c7efe84ee8a9f590a5) | 13,539 | 35,811 |

The record gives us three perfectly plausible dates for the words *Bible finished*.

On the evening of the eighteenth we could look up every verse in the Douay Bible in Lean, with its names and water subjects. There were still 15,027 verses for which we had supplied no argument.

On the morning of the nineteenth the list of omissions was small enough to read. All 243 were in Revelation. An hour and six minutes later the list was empty.

The next twenty-seven minutes have disappeared altogether from the two columns of figures. At the end of them you could ask for a verse in Lean and get back a claim *with its proof*. The earlier list could tell you the name under which to go looking for one. Of all the changes in the table, we would be sorriest to lose the one that moved neither number.

We went on for another 942 arguments. By then we had a fairly good idea of how much work could lie inside a single green tick.

## What the fish cost

Take [the verse we repaired](https://github.com/firstpair/verifiedbible/blob/47c31b014bdcd31ff7e5e8c7efe84ee8a9f590a5/Canon/Books/BNum.lean#L464). *Egypt* has two entries, one for the place and one for the printed spelling. The verse goes into *Fish & fishing* and *Waters of the wilderness*. It seems odd to put a meal eaten in Egypt among the waters of the wilderness. Where are the people when they remember it?

Here is [one of our readings](https://github.com/firstpair/verifiedbible/blob/47c31b014bdcd31ff7e5e8c7efe84ee8a9f590a5/Bible/FishingAccounts.lean#L16), in its entirety.

```lean
theorem price (cost : Catalog.Entry → Nat)
    (free : cost Catalog.egypt = 0)
    (portions : Nat) : portions * cost Catalog.egypt = 0 := by
  rw [free,Nat.mul_zero]
```

Try to find the fish in it.

You can find Egypt. You can find the price we have asked you to grant us, the number of portions, and the multiplication. The proof substitutes the price and applies the rule for multiplying by zero. It would have worked beautifully for Ash.

We like the smallness of this theorem and we wince a little at it. *Free* is a word spoken by people remembering their life in bondage. What a fearful account of Egypt we could have made by leaving out the words “We remember” in our explanation. We have taken their price as a premise. A reader who wants to dispute their memory can put a finger on the precise line where we accepted it. A reader who wants to ask what their food cost them in labour will have to give us another measure of cost.

## A vessel on a stand

We had to learn when to put down the correcting pencil. In the English inventory of Solomon’s Temple one of the ten brass washing vessels stood on a base and could contain four *bases*. A little farther back in the chapter we could count the wheels on those bases.

The [Challoner text at Gutenberg](https://www.gutenberg.org/cache/epub/8311/pg8311-images.html) gave us *bates*, a measure of capacity. We [changed one letter](https://github.com/firstpair/verifiedbible/commit/d429653bbe0a62a2512e984d440da70fee674e29). Now read [1 Kings 7:38](https://bible.yachts/#read/1Ki.7.38), Third Kings in the older heading. The English we had just consulted said four. The Latin said *quadraginta*. Hebrew, Italian and Russian agreed on forty. And practically touching the disputed number was another four, the measurement in cubits.

There was a tempting second correction within reach of our pencil. Instead we gave [the argument](https://github.com/firstpair/verifiedbible/blob/47c31b014bdcd31ff7e5e8c7efe84ee8a9f590a5/Bible/OneKingsTemple.lean#L220) two premises for capacity. Set five vessels on the right and five on the left. Fill the ten according to our English and the total is forty bates. Use the other reading and you need four hundred. The difference comes to nine whole Temple inventories of water at the English rate.

We had a list of 560 local replacements in 522 verses in one pass over the English. A repair specified the verse, the words expected there and how often they should occur. Ash and the bates had their own checks elsewhere. A list like that can tell you exactly what an editor did to a file. It would be a dreadful way to count errors in the Bible.

## One correction and two answers

Three of those replacements still give us delight. They are identical. In the file of Chronicles Salma was the father of Boot. Boot was the father of Obed. And at the entrance to the Temple the pillar on the right was called Jachin and the one on the left was called Boot.

*Booz* in [the genealogy](https://github.com/firstpair/verifiedbible/blob/47c31b014bdcd31ff7e5e8c7efe84ee8a9f590a5/Canon/Books/B1Ch.lean#L77). *Booz* on [the pillar](https://github.com/firstpair/verifiedbible/blob/47c31b014bdcd31ff7e5e8c7efe84ee8a9f590a5/Canon/Books/B2Ch.lean#L67). We could do all three repairs with one letter of the alphabet.

We then tried to specify a little machine which would accept a printed word and give us back its one correct identifier. The [last three lines of the proof](https://github.com/firstpair/verifiedbible/blob/47c31b014bdcd31ff7e5e8c7efe84ee8a9f590a5/Bible/NamesAtWater.lean#L64) put an end to the enterprise. Feed it *Booz* for the second time. If it gave you Obed’s father the first time it must give you Obed’s father again. You have just installed him on the left of the porch.

We had gone into Chronicles thinking we could make the names easier by getting the spelling right. We came out with a proof that the job we had in mind was impossible unless we gave the machine something else. Even the few words *on the left hand* would have done nicely.

As for our most satisfying correction, we had restored the fish to the sentence and removed it from the alphabet. Much later, reading a dispute between Rav and Shmuel, we came up against a question for which we were quite unprepared.

Were they talking about fish?
