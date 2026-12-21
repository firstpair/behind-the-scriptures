# The last two

We had two proofs left in the Talmud. Both fitted on the same screen.

One began with nine words about Egypt. The other ended with the whole world sitting like a lid on a pot. Between them they had stopped a run that had already carried 108,088 results out of Lean and into a second proof assistant, AnTT.

Alexy asked whether we could give the Talmud more memory.

We could. We did. The interesting question came next. Could we take the proofs apart?

Two acts of translation had brought us here. We had to choose a sentence on the page and decide what it would mean to prove something about it. In Lean we could write down both the claim and the argument in a language precise enough for a small programme, the *kernel*, to check each step. Another programme carried the formal work into AnTT, where it had to pass inspection again. By the time either checker came on the scene, we had done the choosing.

## A kitchen measure

On page 94a of Pesachim, a reader encounters an extraordinary exercise in scale. Egypt measures four hundred parasangs by four hundred. Egypt is a sixtieth of Cush. Cush is a sixtieth of the world. The world is a sixtieth of the garden, the garden a sixtieth of Eden, Eden a sixtieth of Gehenna.

Then comes the image.

> נמצא כל העולם כולו ככיסוי קדירה לגיהנם

The whole world, it turns out, is like a pot lid for Gehenna.

The list of words in our Lean file ends one word later. That word, *teyuvta*, signals a refutation. If you know the passage, you may already have a question about where our theorem stops.

Open the [source file](https://github.com/firstpair/verifiedtalmud/blob/104d875724e467f272a579a858723d1e6e183a18/VerifiedTalmud/WorldAsALidForGehenna.lean). The proof checks seven words beginning with the thirty-first. The next word, the refutation, falls outside the selection. A reader can take in the objection in the same glance as the image. The checker will do exactly as much reading as we have asked of it.

It will also do a great deal of arithmetic.

In this model, each sixtieth is a fraction of **area**. Multiply each side of a square by sixty and you will have multiplied its area by 3,600. Our model multiplies the area itself by sixty. Somebody had to make that choice before the first multiplication could go through.

Start with 160,000 square parasangs. Two multiplications take us to a world of 576,000,000. Three more take us to 124,416,000,000,000. On that reading, Gehenna has 216,000 times the area of the world.

How much of that arithmetic do you need in order to know that the world is smaller?

## A world of area zero

Try the argument on a world with no area. Multiply zero by sixty once. Do it twice more. The ratio formula still checks. The strict inequality fails.

This absurd little world was useful. It told us which fact our proof needed to carry from the beginning of the passage to the end. We needed to know that the starting area was positive. We could pay for that fact once and use it at every step.

The original proof asked Lean to decide a concrete arithmetic proposition. Lean did. In the translated evidence for the second result we could see, among other calculations, a comparison of 576,000,001 with 124,416,000,000,000. By the time we were looking at those integers, we had seen refusals at eight and thirteen gibibytes per task. A further attempt hit a ceiling of half a billion steps.

The integers fit easily on this page. They fit in a machine word. Where did all that work come from?

The logs let us identify the calculation and the limits it encountered. They give us no complete account of the allocation of every byte. We had a more useful experiment available. Keep the words. Keep the statements. Change only the route to the arithmetic conclusions.

We gave the proof three small facts, each with a name. Two describe repeated multiplication by sixty. The third says that multiplying a positive natural number by sixty makes it larger. This time the checker had a four-gibibyte allowance.

Seven seconds. Both targets passed.

## What is inside the seven seconds?

The translator handled the two requested theorems together. The resulting check kept 276 declarations. In a separate replay, each of two kernels checked 4,682 items. The report of omitted declarations was empty. The timings belong to that one run, on a machine with the Lean objects ready. Four gibibytes was a ceiling. We did not measure a peak of four gibibytes.

In the end we could answer a surprisingly precise question. Given this word list, this choice of the quantity being scaled, and these definitions, just what evidence will two different systems accept for this consequence?

We could still ask what *teyuvta* was doing at the end of the sentence.

Those two questions belong together. A machine that checks our reading down to the word makes the word we left out particularly conspicuous.

## How to read this account

Three questions kept interrupting us. **Who is speaking? Which words have we counted? What, exactly, has the machine checked?** A change of speaker could cost us a theorem. Sometimes it cost us nothing at all. Those were the cases we came to fear.

The *we* in these pages brings together Alexy Khrabrov and the work of Claude and Codex across several sessions. While one of us was putting a passage into Lean, another might be trying to carry yesterday’s reading of it into AnTT. We have put the two accounts side by side. Follow [a fish into an alphabetical index](08a-the-fish.md#the-fish-we-filed-under-a) or [a calf into a directory of rabbis](09a-small-yoke.md#the-rabbi-who-was-a-small-yoke) and you will see why a book might change between one reading and the next.

We have the successive texts, the receipts for the translations and the messages the checkers left us. For this book we also went back and tried to get things wrong on purpose. When we have tampered with a text, we tell you what we changed and how to repeat the experiment.

In the subtitle, *first* is our claim for the undertaking as a whole. We know of [earlier work on the Bible](08e-seven-more.md#a-reader-for-the-first-edition) and [another Talmud in Lean](09e-the-turn.md#a-neighbour-on-the-shelf). We have no independent survey establishing priority. As for *whole*, a paragraph can have a citation, a verse an address and a proposition a proof. We shall have to count all three. There is room for a lifetime of further readings inside a single paragraph that already has a tick beside it.

We start with a name. In one of the earliest failures we kept, the computer had no difficulty deciding the proposition we gave it.

It decided it was false.
