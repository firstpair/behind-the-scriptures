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

Follow `s2`. It says that the opening of the night precedes or equals *t*. Follow `s3`. It says that *t* precedes the deadline under *r*. Take the left proof out of the record. Feed the right proof and *h* to the order fact. Put the results together and put them in a record again.

We have just done something that counted for more than seeing the word *passed* twice. We have checked, for a small example, what the second proposition means and how its evidence corresponds to the first.

## Where the tactics went

People would ask whether we had written a programme to turn a Lean tactic into the equivalent AnTT tactic. Consider the lamb, the voyages and the reed. What should the translation of `decide` be in the branch where the best thing to do was erase it?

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
