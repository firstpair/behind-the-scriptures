# The last word

The world had already been compared to a pot lid on another page of the Talmud. The checker had passed that page hours before we got the two proofs in Pesachim to work.

We had gone looking for two numbers, 400 and 60. There, in [Taanit 10a](https://github.com/firstpair/verifiedtalmud/blob/104d875724e467f272a579a858723d1e6e183a18/VerifiedTalmud/EgyptAndTheSixtieths.lean), was another Egypt four hundred parasangs square, another country sixty times its area, another ascent through the sizes of things. This time the formal argument works out the areas of Egypt and Kush and stops. Turn to the next theorem and the reader is considering the abundance of the storehouses of Babylon in the absence of rain.

The two results from Taanit went through with 53 companions in 30.7 seconds. There was no reason for an operator watching the run to have any particular memory of them. A search for a failed proof would have missed them altogether.

It takes much the same patience to discover what two successful proofs of apparently the same passage have left to say to one another. In Taanit the numbers are premises of a conditional. Give me a side of four hundred, give me these two equations for the areas, and I will tell you what follows. At Pesachim we had given the sizes names and definitions and gone all the way up to Gehenna. The word lists differ. Even four hundred is written differently. In one place the word for four is spelt out. In the other it has shrunk to a letter and a mark.

We could make an argument about the numbers travel from one discussion to the other. We would be ill advised to take the word positions along.

There is a more serious difficulty with taking the whole calculation along. Read [the lines that follow the pot lid in Taanit](https://www.sefaria.org/Taanit.10a). One report puts Gehenna beyond measure. Another says as much of Eden. The two endings are right there in the list of words in the Lean file.

Imagine copying our perfectly checked value of 124,416,000,000,000 into an answer to the question “How big does Taanit say Gehenna is?” We could provide an immaculate derivation, a citation, the correct words for the lid and the wrong impression that the passage had given one unqualified answer.

There is no natural number we can put into the last box of the table to express the second voice. Even the decision to call it an assertion of infinity would need an argument. A reader might understand the words as a limit on our ability to measure. The formal model of Egypt and Kush leaves both questions open.

## Who is being answered?

There is a word we owe the reader.

> תיובתא

The word comes immediately after the comparison with a pot lid. At the beginning of this book we said that it signals a refutation. The unsettling possibility for a reader of our account is that the text has just rejected the image we spent so much effort on.

Go back a few paragraphs on [the page in Pesachim](https://www.sefaria.org/Pesachim.94a.9?lang=bi&lang2=en&with=all). There is a dispute about the dimensions of the world. The William Davidson Talmud, in the Koren–Steinsaltz reading there, takes the target of the objection to be Rava’s earlier estimate. On that reading, the chain of sixtieths is part of the challenge. The short word at the end records how the challenge fared.

The [formal file about the pot lid](https://github.com/firstpair/verifiedtalmud/blob/104d875724e467f272a579a858723d1e6e183a18/VerifiedTalmud/WorldAsALidForGehenna.lean#L32) has no premise about Rava’s estimate. It could be perfectly right about the multiplication and silent about the success of the objection. Is there any way back to the dispute from inside the collection?

There is a file about [a day’s journey](https://github.com/firstpair/verifiedtalmud/blob/104d875724e467f272a579a858723d1e6e183a18/VerifiedTalmud/DayJourney.lean). There is another about [the proportions of the sky](https://github.com/firstpair/verifiedtalmud/blob/104d875724e467f272a579a858723d1e6e183a18/VerifiedTalmud/SkyRatio.lean). Open the second and a familiar difficulty reappears.

One sixth **of what**?

The walkers allow forty mil for the day. In one reconstruction each margin of the day accounts for five mil. Subtract the two margins and thirty remain. In another each accounts for four. A margin of five is a sixth of thirty. A margin of four is a tenth of forty. One calculation has used the daylight interval left inside the margins, the other the whole day.

The little result called `no_common_base` says that the two fractions, with the distances and alternatives fixed in this model, cannot be made to work with one denominator. Its proof uses a result that determines the two bases separately. At the head of the file the authors tell us that the choice of possible denominators is part of the reconstruction.

That small act of putting the choice on the page is a gift to the next reader. There is now a proposition to disagree with and a place to begin. We could try a different reconstruction. We could ask how a model of distance along a journey should bear on a model of area. Before anyone uses one of those models to refute the other, we would like to see the step that relates their units.

The last word of the paragraph we began with is still outside the seven words checked by our theorem. We have a better question about it now.

Think of the company we have picked up on the way back here. A woman on the road to Bethlehem supplied a word for the sale of a ship. A calf lost its yoke and our directory lost a rabbi. We took a fish out of the names in Numbers and came back to the very same verse to ask whether there had been fish in it at all. Each time, the most useful thing we kept was the address.

## The partners

When we sorted the Talmud receipts, a batch about the ends of chapters came out at the other end of the table from the two results about the world. The first file in that batch begins with a wall.

Two partners want to make a division in a courtyard. At the beginning of [Bava Batra](https://github.com/firstpair/verifiedtalmud/blob/104d875724e467f272a579a858723d1e6e183a18/VerifiedTalmud/ChapterEndingsBavaBatra.lean#L14) the word that will give this chapter its name is just after the indication that we are reading Mishnah. At the other end of the chapter, 442 paragraphs into the numbered sequence, we find this line.

> הדרן עלך השותפין

The word for the partners has come back. There is a punctuation mark attached to it in the stored list. The [function that recovers the heading](https://github.com/firstpair/verifiedtalmud/blob/104d875724e467f272a579a858723d1e6e183a18/VerifiedTalmud/ChapterConcordance.lean#L58) removes that mark. The theorem asks for the first two words of the closing formula, compares the recovered name with the word from the opening, and gives the precise range of paragraphs that belong to this chapter. Try 442. Try 443.

The two words before the partners are *hadran alakh*. There is a beautiful way of reading them in the [prayer for the completion of study](https://www.sefaria.org/Hadran.1-6).

*We will return to you.*

It would have been easy to make an ending out of the largest number we had, or the moment the last worker finished. There is something better in the very material we were counting. The first word of a chapter turns up again at the end. A machine has checked where the boundary lies. And the words at the boundary make a promise to go back.
