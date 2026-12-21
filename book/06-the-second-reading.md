# Reading the same proof twice

Here is the proof of the evening rule in Lean. You already know enough of the argument to read it. The letter *n* stands for a night. The rules are *r* and *s*. We want to carry the time *t* from the first window into the second.

```lean
theorem onTime_mono (n : Night) (r s : Rule) (t : Nat)
    (h : deadline n r ≤ deadline n s)
    (ht : onTime n r t) :
    onTime n s t :=
  ⟨ht.1, Nat.lt_of_lt_of_le ht.2 h⟩
```

The last line makes a pair. The first piece, `ht.1`, is evidence that the window has opened. Both rules have the same opening. Keep that evidence. The second piece needs a small argument. We know that *t* precedes the first deadline, and that the first deadline is no later than the second. A library fact about the order of natural numbers gives us what we want.

On the [AnTT side](https://github.com/firstpair/verifiedtalmud/blob/104d875724e467f272a579a858723d1e6e183a18/AnTT/sources/src/VerifiedTalmud/Shema.antt#L69), it takes a moment to recognise our old friend. There is a record with a field called `out`. There are temporary names `s2` and `s3`. There are separate operations for taking the left and right parts of a conjunction. The name of the order fact has acquired a hyphen.

Here is the generated body, with the lines broken to show the parts.

```text
OnTime_mono n r s t h ht =
  let s2 : Ω = (inst_le_nat).le n.opening t in
  let s3 : Ω = (inst_lt_nat).lt t (deadline n r) in
  record { out =
    ∧ᵖ_intro s2 ((inst_lt_nat).lt t (deadline n s))
      (∧ᵖ_left s2 s3 ht.out)
      (Nat-lt_of_lt_of_le t (deadline n r) (deadline n s)
        (record { out = ∧ᵖ_right s2 s3 ht.out }) h).out }
```

Follow `s2`. It says that the opening of the night precedes or equals *t*. Follow `s3`. It says that *t* precedes the deadline under *r*. Take the left proof out of the record. Feed the right proof and *h* to the order fact. Put the results together and put them in a record again.

We have just done something that counted for more than seeing the word *passed* twice. We have checked, for a small example, what the second proposition means and how its evidence corresponds to the first.

## Where the tactics went

Could a translator simply replace each Lean tactic with an AnTT tactic? Consider the lamb, the voyages and the reed. What should the translation of `decide` be in the branch where the best thing to do was erase it?

By the time our translator arrives, Lean has already run the tactics. Its compiled declarations contain terms that serve as evidence for their types. We can open those declarations and ask which other declarations they need. A proof of the evening rule brings along the definitions of a night, a rule, a deadline, the order of natural numbers, and a great deal that the short printed proof leaves to the reader and Lean’s libraries.

The source file is an account of how to obtain evidence. A compiled declaration gives us the evidence in the form Lean has accepted. The translation begins there.

There is a price for beginning so late. We have lost the convenience of knowing that a few thousand operations were once the author’s casual `by decide`. An expensive computation has become part of the object we have undertaken to translate. That is how an exercise involving a pot lid could become the hardest little calculation in the Talmud run.

## Two languages of proof

Lean and AnTT have different ways of representing what a proposition is. The [translator supplied with Rattle](https://github.com/anthropics/rattle/blob/3237c1496bb7566637d2bacf51c67d8c984d4e56/antt/mathlib/tools/translate/README.md) uses a type of truth values written Ω. Evidence for a proposition *p* is represented using `El p`. For a great many familiar propositions it can give the outside of a theorem the shape a reader expects, with arrows, equality and conjunction.

There is work behind that familiar appearance. The translator has to arrange for types to carry codes where they are needed. A declaration polymorphic in its universe can need a separate version at the level of propositions. A calculation Lean performs while comparing types may call for explicit evidence in the new setting. The target language has its own rules for when to open a definition and inspect its body.

Here is one way to understand the problem without any type theory. Imagine that one examiner will allow you to replace “twice six” with “twelve” as you speak. The second examiner asks you to name the definition you are using and exhibit the calculation. You can still give substantially the same argument. You have to find all the places where your first examiner silently helped.

The procedure makes more than one pass. An early pass finds what has to unfold. Another works on the terms. New dependencies can appear as a result. Shared expressions may get names. Long proofs may be broken into lemmas. The output includes drafts of AnTT declarations, with their uses of one another. A draft can fail. Until it has passed the next examinations it is a proposed solution.

## The four things we kept asking for

First we wanted the *names*. We gave the exporter a list of particular theorems, with the modules in which to find them. A run on the wrong names can finish very quickly.

Then we wanted the *statements*. If a requested theorem was present under a translated name, could we find the proposition actually presented to the checker? The reports include the declarations on which the statements rest. A human reader can follow a definition beyond the first printed line.

Third came the *omissions*. The upstream checking machinery is capable of reporting a useful partial translation. It can identify declarations it could not keep and others that depended on them. For our release an archive needed a passing verdict and an empty file of omissions. “Everything that survived was checked” would have been a dreadful test for the last two Talmud proofs.

Finally we wanted the *assumptions*. A list of permitted axioms belongs to the project. The list of axioms on which a particular result rests belongs to the proof report. A reader deserves to see both.

## What went missing from First John?

The first name on one of our lists was `Bible.FirstJohn.light`. It asks [what we can infer from someone’s profession of fellowship](https://github.com/firstpair/verifiedbible/blob/47c31b014bdcd31ff7e5e8c7efe84ee8a9f590a5/Bible/FirstJohn.lean#L3). Suppose the person walks in darkness. Suppose the person walks in the light. The argument takes a different turn in each case.

There were 23 requests about the letter. Our worker had put six files together, taking us as far as [the boats the disciples left on shore](https://github.com/firstpair/verifiedbible/blob/47c31b014bdcd31ff7e5e8c7efe84ee8a9f590a5/Bible/GospelBoats.lean#L4-L7). We had asked for 116 results in all. Here is a phrase from the translator’s report.

> drafts for 1105 of 1206 declarations with a source range

Subtract. We seem to be short of 101. Look down at the omissions. The file is empty.

The larger number counts declarations for which Lean has recorded a position in a source file. It takes in the files we imported on the way to those six. We took a private copy of the translator and put a pencil mark beside every name that failed to make it into [the smaller number](https://github.com/anthropics/rattle/blob/3237c1496bb7566637d2bacf51c67d8c984d4e56/antt/mathlib/tools/translate/src/run.rs#L393). We also recorded what the translator had prepared under each name just before it [discarded work it could do without](https://github.com/anthropics/rattle/blob/3237c1496bb7566637d2bacf51c67d8c984d4e56/antt/mathlib/tools/translate/src/run.rs#L249).

All [101 pencil marks](https://github.com/firstpair/behind-the-scriptures/blob/main/evidence/first-john/observation.json) were in `Init`, the library that comes with Lean. Fourteen belonged to theorems. Eight of the 101 names had no separate entry prepared at this stage. The remaining 93 had 105 entries between them. When the translator worked backwards from the results we had requested, it needed none of those 105.

Consider one pencil mark, beside `List.cons`. It is the operation of putting something at the front of a list. How would we ever get by without it?

Look in the draft for `List` itself. It says how to make an empty list. Then it says how to put something at the front. There, under the name `List-cons-con`, was the constructor we wanted. We found it again, in the same three lines, in the source that went through the checks. A search for a separate draft under `List.cons` would have sent us home empty-handed.

We compared all 38 draft files from the pencil experiment with the originals. Every byte agreed. All 116 requested results were present. The final check kept 1,349 declarations and the two kernels checked 6,062 items apiece.

We went back to [all 259 Bible batches](https://github.com/firstpair/behind-the-scriptures/blob/main/evidence/bible-drafts.csv) and tried the subtraction. There was a difference every time. First John gave us the smallest, 101. In the batch called `Canon.Library` it was 627. The file for omitted results was empty in every case. We had followed the individual pencil marks through First John. It would take a fresh investigation to say where each of the 627 went.

The most useful word in a progress report may be the noun just after the number.

## A second desk

In AnTT, an elaborator takes source that a person can read and turns it into fully specified items for a kernel. The kernel checks the typing of those items. The tool called `antt-core` can take the finished items up again without linking the elaborator. With `--kernel both` the main and the second, called the proved kernel in the project, each check them.

They are relatives. The second was ported from the first. They share parts of the machinery. Anthropic’s [description of the core checker](https://github.com/anthropics/rattle/blob/3237c1496bb7566637d2bacf51c67d8c984d4e56/antt/docs/core-checker.md) sets out exactly what a zero exit status says, what is trusted and what the test leaves open. Our runs also enabled the native extension for natural numbers. That choice belongs in the account of how the result was obtained.

It is possible for a translator to give the second desk an impeccable proof of a proposition other than the one a person thought they had submitted. Both examiners at that desk can be perfectly competent and accept it. This is why the first few paragraphs of this chapter traced the opening and closing instants through the records. A proof that silently changed the strict upper bound to an inclusive one would permit the tick at midnight. The table in the previous chapter is a cheap test worth keeping beside the printed statement.

## Two quiet exceptions

The Talmud collection yielded the following [axiom counts](https://github.com/firstpair/verifiedtalmud/blob/104d875724e467f272a579a858723d1e6e183a18/AnTT/summary.json).

| Recorded dependencies | Targets |
| --- | ---: |
| Excluded middle | 79,818 |
| Excluded middle and the choice function eps | 28,270 |
| None reported | 2 |

We were ready for the first two lines. The third sent us back to the catalogue. Which two?

One is about [endives](https://github.com/firstpair/verifiedtalmud/blob/104d875724e467f272a579a858723d1e6e183a18/VerifiedTalmud/FieldVegetables.lean#L27).

In Jerusalem Talmud Nedarim 6:8:3, the model isolates a question about classifying endives alike across two years. If you know the treatment is the same in both, how much have you learnt about the treatment in the first? Supply any baseline proposition. Make a function that ignores the choice of year and returns that baseline. It has the same value in both years and agrees with the baseline. The argument works whichever baseline you brought to it. There is no need to decide whether the baseline holds.

The other is about [copying an inscription](https://github.com/firstpair/verifiedtalmud/blob/104d875724e467f272a579a858723d1e6e183a18/VerifiedTalmud/InscribedStones.lean#L22). In the model of Jerusalem Talmud Sotah 7:5:2 the stones might be at the camp or at the altar. The two accounts provide different explanations of access, daily visits in one and extraordinary insight in the other. If you have an explanation at every location, ask for the camp and then the altar. That gives you both conditions. Conversely, if given both conditions, inspect the location and produce the appropriate one.

These results supply instructive contrast cases for the other 108,088. A reported dependency tells us about the proof and its imported definitions as translated. It cannot tell us that every conceivable proof of the underlying claim requires the same axiom. Deciding that question would be another project.

Our project allowed excluded middle, choice for sets and a choice function for coded types called `eps`. The upstream check examines the type of that function against a separate existence result and rejects a displayed target resting on the set-choice axiom `ac`. The [trust discussion](https://github.com/anthropics/rattle/blob/3237c1496bb7566637d2bacf51c67d8c984d4e56/antt/mathlib/DETAILS.md) distinguishes what is checked there from the mathematical argument about eliminating a choice function. The table is a report on actual dependencies, with all those qualifications.

The two proofs about endives and stones and the two proofs about the world make four theorems. We mention this because “the two exceptions” came to mean quite different things at different ends of the workbench.

## The reward of one letter

Try to predict the last line of the report for [2 Samuel 22:21–26](https://github.com/firstpair/verifiedbible/blob/47c31b014bdcd31ff7e5e8c7efe84ee8a9f590a5/Bible/TwoSamuelMighty.lean#L214). David sings of being rewarded according to his righteousness. Here is the whole Lean theorem in our collection, with room to see both sides of the implication.

```lean
theorem according (justice reward : Nat)
    (h : reward = justice) : reward = justice := h
```

Everything to the right of the last equals sign is a single letter. If somebody gives you the equality, hand it back. The model takes a considerable liberty in measuring both reward and justice in natural numbers. It also takes the relation between them as given. What arithmetic could there possibly be for the computer to do?

We opened the report. Four other items. Two items that took an answer from native code. Axioms, none.

One small qualification will matter when we come to [the evening prayer](15-a-readers-bench.md#a-difference-of-eighteen). The native counts in this chapter come from the `proved` kernel. Both kernels checked the proof. In the ordinary combined run only the last of the two supplied the figures.

We had been asking the wrong question. The number two counts items, and the checker has had to handle natural numbers even to *state* this theorem. The [counting code](https://github.com/anthropics/rattle/blob/3237c1496bb7566637d2bacf51c67d8c984d4e56/antt/crates/antt-core/src/shown.rs#L217) looks at the target together with everything it rests on. It counts each item that used the extension once, however often it may have used it. One cannot work backwards from two to two arithmetical operations in David’s song.

There is a pleasing converse in the Talmud. At the end of [a study of a bundled leaf](https://github.com/firstpair/verifiedtalmud/blob/104d875724e467f272a579a858723d1e6e183a18/VerifiedTalmud/BundledLeaf.lean#L66) we are invited to reason from a local exemption to an exemption for a city. Someone supplies a rule for crossing that distance, provided we can establish that the areas agree. Can we always get across with just the local fact and the rule?

If the areas agree, of course. To test the converse, choose the easiest local fact in the world, `True`. For the conclusion we want in the city, choose the very proposition that the areas agree. The rule now says that if the areas agree, and we have our easy fact, then the areas agree. We can furnish that rule on the spot. Anyone who can get us across in every case has just established that the areas agree.

The translated proof rests on 49 other items. Here the native count is zero. The report lists excluded middle. A reader who has just followed the argument may find that last detail surprising. It is a good reason to remember the difference between a dependency of the particular translation and a logical necessity.

We took the two questions to all 19,225 Bible reports. Do any items in the proof and its dependencies use native code? Does the axiom list contain anything? All four answers occur.

| Report for a Bible target | No native items | One or more |
| --- | ---: | ---: |
| Empty axiom list | 777 | 289 |
| At least one axiom | 811 | 17,348 |

And the endives and the stones? We unpacked the two Talmud batches again, started with empty caches and asked for those proofs by name. For the endives the checker counted 4,689 items using native code in the batch. For the stones it counted 4,663. Each named proof rested on exactly eighteen other items. Each had a native count of zero.

We read the last lines of all 108,090 Talmud reports to see how unusual that was. Seventy-eight had a native count of zero. Seventy-six of those named excluded middle. Only the endives and the stones had both columns clear. They shared another distinction. Eighteen was the smallest number of supporting items we found anywhere in that collection. The next smallest was forty-two.

In each of those batches there are over ten thousand items. One can tell a very misleading story about an endive by quoting the right number from the wrong line.
