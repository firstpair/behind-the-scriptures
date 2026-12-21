# The objection with two owners

On 14 December we could have shown you a question in English, the words on which it depended, two propositions about those words and a proof of each. You could have checked both proofs on your own machine.

Then you could have clicked on the speaker and been taken to the wrong man.

## Two kinds of or

Try the argument before looking at the name. In the laws of oaths we find a passage about a deposit. There are alternatives joined by repeated instances of *or*. There is an oath. There is no priest in the comparison. The claim concerns money. Can we carry the restriction to money across to another passage by collecting the same features there?

Here comes the objector. Look at an oath about something one undertakes to do or refrain from doing. There are your *or*s again. There is your oath. Still no priest. What has become of your restriction to money?

We had a good time with [this paragraph in Shevuot](https://www.sefaria.org/Shevuot.34a?lang=bi). Its author has done a great deal of the work of making a counterexample. For one of our two theorems we used a very economical description of the move.

```lean
abbrev refutes (sharesFeature differsInResult : Bool) :=
  sharesFeature && differsInResult
```

Set both switches to yes and the objection goes through. Take away the common feature and the outcome can differ as much as it likes without giving you this objection. Which features the verses have in common, and whether a claim is about money, are judgements we have supplied. You could use the same two switches very badly in a different argument.

Our paragraph has 24 words, counting the pieces of the reference to Leviticus. The third to fifth give the objector’s name. In the [file of 14 December](https://github.com/firstpair/verifiedtalmud/blob/f53aeb500fc6f263dcd17cd7349a8e12e5c30c57/VerifiedTalmud/ManyOrsWithoutAPriest.lean) they read רבה בר עולא. Our English question already said *Rabbah bar Ulla*. Yet we had written this instruction into the definition of a participant.

```lean
if p = «rava-bar-ulla» then
  decide ((words.drop 2).take 3 = ["רבה", "בר", "עולא"])
else false
```

And which key did we ask for in each of the two theorems? `rava-bar-ulla`. We were exquisitely consistent.

## A letter and an objection

The two entries in our later directory put רבא alongside Rava and רבה alongside Rabba. *Rabbah* is another way of writing the second in English. The English *h* comes and goes. In this copy of this passage we had the Hebrew letter *he*, and we had given the objection to the entry with an aleph.

You might imagine that two entries so easily confused would seldom be needed on the same page. Open the directory under both and compare their section lists. You will find Bava Kamma 14b on both lists. Try Eruvin 93b. Both again. A rule choosing the man who occurs on the page would have had a short career.

We [corrected the attribution on 15 December](https://github.com/firstpair/verifiedtalmud/commit/ef221b2da2656592ccf24ae451f710de7b5b98c4). We brought in the supplementary catalogue, changed the key in the definition and in both theorems, and corrected the two links in the register. We left the twenty-four words alone. Neither of the switches in the argument moved.

For this account we retrieved both files and their respective libraries. Lean 4.35.0 accepted both. That is the result we wanted you to be able to reproduce. The old model failed our reading of the source while meeting every demand we had made of the prover.

## A trial with twelve outcomes

We then tried to find the smallest act of carelessness that Lean *would* catch. Here is a reconstruction you can repeat with the [revised file](https://github.com/firstpair/verifiedtalmud/blob/104d875724e467f272a579a858723d1e6e183a18/VerifiedTalmud/ManyOrsWithoutAPriest.lean). Use one library throughout this time, so that both men are available.

There are two copies of the three Hebrew words. One is in the long list. The other is the short quotation we expect to find in it. Leave both copies alone, change the *he* to an *aleph* in the list alone, or change it in both copies. That gives three settings.

Independently, choose which man will be recognised by the definition. Finally choose which man the pair of theorems will ask for. Three times two times two.

| Change to the Hebrew | Keys alike | Keys different |
| --- | ---: | ---: |
| Neither copy | 2 pass | 2 fail |
| List alone | 2 fail | 2 fail |
| Both copies | 2 pass | 2 fail |

For each failure we got two errors, at lines 19 and 26. These are the points at which we had asked Lean to settle the textual evidence by calculation. All eight failures show that the calculation has teeth. Four successes show just where it bites.

Of the four accepted files, two have changed the words we set out to quote. Set them aside. Of the remaining two, one is the old attribution in the new library. We would reject that one again. There is one file we would print.

The [record of the trials](https://github.com/firstpair/behind-the-scriptures/blob/main/evidence/attribution.json) gives the digest of every input. In the accompanying HTML file you can take our place at the three controls. The [exercise](https://github.com/firstpair/behind-the-scriptures/blob/main/evidence/attribution.html) looks up the results of the twelve runs. Try to get a pass with the wrong owner before trying for the right one.

## Who checks the second copy?

We could have added an instruction to look up the Hebrew name in the directory and compare the letters. In this case it would have paid for itself at once. Make that instruction universal and it will cost you Dinah, whose evidence is a pronoun. It will also give you a good deal of trouble with fathers and sons.

It took us longer to appreciate the danger in the two successes where we changed both copies. Sometimes we took a transcription from one edition and a translation from another. Sometimes the translation repeated a name three times in perfect agreement with itself. To catch the error we are about to describe, even a third copy in the same language might have done us very little good.
