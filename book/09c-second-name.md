# The second Joḥanan

Here is a letter we would hate to have sent an editor.

> Dear colleague, wherever you find Joḥanan in this translation, please read Jonathan.

We could have enclosed fourteen examples. We could have arranged them by tractate, given the Hebrew alongside, supplied a second Hebrew edition in support and sent a proof in two languages that the names in the columns differed.

The editor could have disposed of our proposal without turning the page of the first example.

## Read it twice

Count from one in our copies of Jerusalem Ketubot 10:3:2. Keep punctuation attached to words. The numbers in the [Lean list](https://github.com/firstpair/verifiedtalmud/blob/104d875724e467f272a579a858723d1e6e183a18/VerifiedTalmud/NameWitnesses.lean) are one smaller because there we record how many words to skip.

| Witness | First occurrence | Second occurrence |
| --- | --- | --- |
| English as received | 110 · Joḥanan: | 126 · Joḥanan: |
| Pointed text | 71 · יוֹחָנָן. | 83 · יוֹנָתָן. |
| Venice | 72 · יוחנן | 84 · יונתן |

Change the second English name to Jonathan and you have brought it into agreement with the two editions in front of you. Change the first and you have introduced a fresh discrepancy. Even the punctuation in English refuses to help.

For a while we found the paragraph reference such a powerful addition to a search for a name that it took an example like this to make us give it up as a sufficient address. Here we could do something about the whole class of possible repairs at once. Give us *any* rule with two inputs, the reference and the English word. Let it be as clever as you please. Let it have access to the entire library. So long as it returns the same answer to the same question it will fail at least once on this little table.

We like seeing the [AnTT version](https://github.com/firstpair/verifiedtalmud/blob/104d875724e467f272a579a858723d1e6e183a18/AnTT/sources/src/VerifiedTalmud/NameWitnesses.antt#L543-L545) of that proof. You can read the two strings in the argument of `not_by_paragraph`. Below them, on a line of its own, sits the sign for impossibility, ⊥. Between the two is the supposition that the rule gets all our readings right.

We changed the address. Count just these two names as you go through a paragraph. Ask for the first occurrence, or the second. [The lookup](https://github.com/firstpair/verifiedtalmud/blob/104d875724e467f272a579a858723d1e6e183a18/VerifiedTalmud/OccurrenceLookup.lean) now gives Yoḥanan, then Yonatan. A request for the third gives no result. There is a useful general result here too. Rearrange the table or add rows elsewhere, keeping every address unique. If the row you care about survives in both tables, the answer for it survives too.

We would build an editor’s tool on that last result. You can keep a correction while the person working next to you doubles the size of the file.

## The blank and the coin

We selected eighteen occurrences in fifteen Jerusalem paragraphs, going expressly in search of trouble and keeping some good readings next to the suspect ones. Fourteen times the pointed text gave us Yonatan where English gave us Yoḥanan. Once the discrepancy ran the other way. Three times the two agreed. We have no estimate of the error rate in the translation to offer you from this expedition.

The most interesting of the three agreements occurs in [Maaser Sheni 1:1:19](https://github.com/firstpair/verifiedtalmud/blob/104d875724e467f272a579a858723d1e6e183a18/VerifiedTalmud/AuthorityReadings.lean). Yose reports an opinion about a blank. Ḥiyya reports one about a coin of the earlier kings. In English both cite the same authority. In the pointed text the first cites Yoḥanan, the second Yonatan.

And in Venice?

Yonatan both times.

The only disagreement between our two Hebrew columns in the eighteen positions is at the blank. We can give you a precise reason for leaving the first English name alone. It agrees with the edition we chose to follow. We can give you equally precise directions to a witness against us. We kept all three columns.

## What is a comma worth?

We went back to Lean for this book. The published theorem tells us that any rule using the paragraph and the exact English word will miss at least once. How many times must it miss? We counted a refusal to answer as a miss. We could use the blank and the coin to force a second error. These are two quite separate pairs of identical questions requiring different answers.

What about [Jerusalem Eruvin 8:3:4](https://www.sefaria.org/Jerusalem_Talmud_Eruvin.8.3.4)? Once again we want Yoḥanan and then Yonatan. English offers us `Joḥanan` and `Joḥanan,`. Look very closely at the second.

A comma. With the comma available we can save one answer. We wrote [a new proof](https://github.com/firstpair/behind-the-scriptures/blob/main/evidence/TwoColons.lean) and gave Lean two deliberately dreadful editorial policies to try.

Take every English occurrence of either man and give it to the other. Fifteen right out of eighteen. Add one exception. In this paragraph of Eruvin, spare the Joḥanan without the comma. Sixteen right.

That is as high as you can get with the reference and the literal English word. Give the rule just the reference and the name as recognised in English, losing that little mark, and even the cleverest rule must miss three. The proof works by pairing off the unavoidable losses, then exhibiting a rule in each class that loses exactly that many. Using the occurrence number instead gives all eighteen.

These are scores on the very examples we used to invent the rules. They have no predictive value to boast of. We like that the most successful of the two bad rules owes its distinction to a printer’s comma.

## A hare at Usha

On 13 December we had [two good results](https://github.com/firstpair/verifiedtalmud/blob/019d87437e91a6877eff83e8abeb69633d2cc537/VerifiedTalmud/GroundWaterMeasures.lean) for the very paragraph in which the men meet at Bet Sherai. What volume of standing water are we talking about? Forty *seah* in one formulation. A Shihin amphora in the formulation of Rabbi Nehemiah. We had no need to guess the capacity of the amphora. Our second theorem says that the two tests agree for every volume in whole *seah* if and only if the amphora holds forty.

The paragraph had its own citation, two proofs and a man in the index. We could have crossed it off for good. Six days later we went back for the other three men.

We had a different sort of trouble here with a good agreement. Yishmael is introduced as someone’s son. A man comes to visit. Yishmael refers to his father again. The introduction and the final mention of his father agree perfectly in the English we received. They also agree perfectly in the pointed text.

| Role in the story | Supplied English | Pointed text |
| --- | --- | --- |
| Father in the introduction | ben Nuri | ben Beroka |
| Visitor | ben Beroqa | ben Nuri |
| “My father” | ben Nuri | ben Beroka |

The water has been left open to the air. The men are looking at a pool. We had to leave the pool and go to a discussion of the calendar to appreciate just how much of a name to compare.

We had copied all 101 words of [Jerusalem Terumot 8:3:29](https://github.com/firstpair/verifiedtalmud/blob/104d875724e467f272a579a858723d1e6e183a18/VerifiedTalmud/TheTwoYohanansAtBetSherai.lean). We took four words apiece for the three names, keeping a record of what had prompted us to look in each place. *Son of*. *Went down*. *My father*. The comparison of the names on the Hebrew side that you saw earlier in this book belongs to the work of composition. The assignment of roles came from reading those little phrases. In [Moïse Schwab’s French](https://talmud.name/#read/73-8-3?cite=29&lang=fr) we found welcome support in the introduction, *fils de R. Yohanan b. Broka*.

Now follow Yishmael to [Usha, Jerusalem Sanhedrin 1:2:30](https://github.com/firstpair/verifiedtalmud/blob/104d875724e467f272a579a858723d1e6e183a18/VerifiedTalmud/TheTwoYohanansAtUsha.lean). Ben Beroka is his father. Ben Nuri is the authority whose opinion he follows. The final letter of his father’s name has changed, from ברוקא to ברוקה. In the Venice text of the visit itself both endings occur, one at either end of the sentence.

Imagine the rule we might have learnt in Shevuot. Take the greatest possible care to distinguish a final aleph from a final he. We are very glad we confined it to the case at hand.

At the top of our file about Usha there is an import from the Babylonian Talmud. It concerns a hare. In [Megillah 9b:3](https://github.com/firstpair/verifiedtalmud/blob/104d875724e467f272a579a858723d1e6e183a18/VerifiedTalmud/TheHareInTheBabylonianList.lean) the people translating for Ptolemy run into a difficulty with the name of his wife. Take the definite article off the Hebrew word for the animal and there, in this account, are the five letters of her name. For that argument we had written a little function to keep just the letters from aleph to tav. We borrowed it for Usha. It let us show exactly how far the two spellings of the father’s name agreed and that the visitor’s name and the authority’s agreed right to the end.

We had hoped that bringing two Talmuds into one library would help us find parallels. We had hardly expected to need the hare.

## When to leave the names reversed

Tarfon is examining a witness in [Jerusalem Yevamot 16:5:5](https://www.sefaria.org/Jerusalem_Talmud_Yevamot.16.5.5). Something has happened to a man in a caravan. Is this Yonatan son of Yoḥanan? The witness insists on Yoḥanan son of Yonatan, the lion from Kefar Shiḥla. In [Schwab’s French](https://talmud.name/#read/74-16-5?cite=5&lang=fr) the last two words of the correction are *pas autrement*.

If we regularise the two names here we have destroyed the examination. We gave the questioner’s suggestion its own place in the index. In [the proof](https://github.com/firstpair/verifiedtalmud/blob/104d875724e467f272a579a858723d1e6e183a18/VerifiedTalmud/CaravanIdentity.lean) we admit just the two possible word orders. One reader rules out the suggestion. Another accepts the correction. Prove that the man left to the first reader and the man given to the second must be one and the same. There is no warrant here for recording a second death.

## The third month

We sometimes want more from a comparison than the place where two strings first differ. When will the difference make a difference to somebody?

Consider a sailor’s marital obligation in Ketubot 61b:10 and Jerusalem Ketubot 5:7:1. Our four readings, the two Hebrew texts and their English translations, all assign the interval to Rabbi Eliezer. The Jerusalem English as we received it gives three months. The others give six.

We [counted completed intervals](https://github.com/firstpair/verifiedtalmud/blob/104d875724e467f272a579a858723d1e6e183a18/VerifiedTalmud/SailorInterval.lean) from a common starting point. After two months all four counts are zero. At the end of the third month the Jerusalem English counts one completed interval. The other three readings still give zero. You can read the figures almost unaided in [AnTT](https://github.com/firstpair/verifiedtalmud/blob/104d875724e467f272a579a858723d1e6e183a18/AnTT/sources/src/VerifiedTalmud/SailorInterval.antt#L1394). In `west_he 3 0` and `west_en 3 1` the middle figure is the time elapsed and the last is the count. At a year the counts are two and four. They can never come together again. The little theorem `divergence` says exactly when they agree, for any whole number of months. A shared origin and a way of counting have been put into this experiment. A decision about any particular couple would require a great deal more.

Sometimes the arithmetic can even supply a missing unit. In [Berakhot 3b:15](https://github.com/firstpair/verifiedtalmud/blob/104d875724e467f272a579a858723d1e6e183a18/VerifiedTalmud/David.lean) a [Russian machine rendering](https://talmud.name/#read/7-3b?cite=15&lang=ru&original=1) offered *два дня*, two days. [Lazarus Goldschmidt’s German](https://talmud.name/#read/7-3b?cite=15&lang=de) offered *zwei des Tages*, two of the day. David rises at midnight. On Rabbi Natan’s division, a night of twelve hours has three watches of four hours. If David is to be ahead by two full watches, six hours from midnight to dawn leave him two short. Count the first two hours of daylight in the same units and it works. Subdivide the hour into as many ticks as you please. The answer in [the translated proof](https://github.com/firstpair/verifiedtalmud/blob/104d875724e467f272a579a858723d1e6e183a18/AnTT/sources/src/VerifiedTalmud/David.antt#L1069) is still twice the ticks in an hour.

We could now justify an editorial choice in Russian. We also had a perfectly good proof for a reading that needed no extra time at all. Rav Ashi allows the plural “watches” to do its work with a watch and a half. There is a particular pleasure in correcting a translation while leaving the argument open.
