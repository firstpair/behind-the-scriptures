# How many sheep did the rich man own?

The poor man had one ewe lamb. How many sheep should we give the rich man?

There are numbers that would make a reader suspicious on sight. A thousand has a nice roundness to it. A hundred is ample. Two sounds rather mean for a man with so much livestock. Yet two will do for the particular contrast we want to prove.

Nathan tells David about a rich man who spares his own flocks and takes a poor man’s one lamb to feed a traveller. David pronounces judgement. Nathan tells him whom he has judged.

In our working copy of the formalisation of 2 Samuel 12, an identifier for the rich flock appeared three times on a troublesome line. We went looking for the number attached to it.

There was none.

We were looking at dispatch 134. Go back one dispatch and the first lines of the very same file supply a number.

```lean
def richFlock : Nat := 1000
def poorFlock : Nat := 1
```

The thousand we began this chapter with was the actual choice in the earlier book. Between the two snapshots the first definition had disappeared. The old sentence comparing the sizes of the two flocks was still there, word for word.

## The variable that got in

The file did give a number for the poor flock. The first few words of Lean below are enough to define it. The rest is the proposition and proof as they stood in a working snapshot, spread over several lines.

```lean
def poorFlock : Nat := 1

theorem oneLamb :
    poorFlock = 1 ∧ poorFlock < richFlock ∧
    richFlock - 1 ≠ richFlock := by
  decide
```

The name `richFlock` had survived in the theorem without a corresponding definition in that file. Lean can introduce otherwise unbound identifiers as parameters when the context gives it enough information. The word *flock* has no magic in it. No part of that mechanism supplies the information that a rich man has many sheep.

The diagnostic was unusually helpful.

> Expected type must not contain free variables

The tactic was being asked to decide something by computation while a quantity was still unspecified. Lean offered a suggestion about reverting free variables. Before accepting a suggestion about tactics it pays to read the theorem as a sentence.

Try the values zero, one and two. Subtraction on the natural numbers stops at zero.

| Rich flock | More than one? | Left after taking one | Has the flock changed? |
| ---: | --- | ---: | --- |
| 0 | No | 0 | No |
| 1 | No | 0 | Yes |
| 2 | Yes | 1 | Yes |

A universally quantified version of the early statement would fail in the first two rows. Assigning the rich man a particular number larger than one would make the example work. Which verse would we cite for the choice of that number?

At dispatch 135 the [later version](https://github.com/firstpair/verifiedbible/blob/47c31b014bdcd31ff7e5e8c7efe84ee8a9f590a5/Bible/TwoSamuelHouse.lean#L88) has an explicit parameter, `rich : Nat`, and an explicit assumption, `many : poorFlock < rich`. The theorem also names Nathan and David and takes the fact of the telling as a premise. It returns that fact together with three consequences of taking a lamb.

- The poor man is left with zero.
- Something would remain of the rich man’s flock.
- The rich man would have fewer than he had before.

All three can be checked for every number admitted by the premise. We could replace our guess of a thousand with a million without rewriting a line. More pleasingly, we can throw the guess away.

There is a small economy here. “Many” has been given a very weak mathematical reading. A flock of two meets it. If we wanted to formalise the force of the description of the rich man’s wealth, that would be a poor place to stop. For the contrast between *some left* and *none left*, weakening the premise lets us see how little is needed to produce the difference.

## Who owes four?

The next theorem in the early file proved that four times the poor flock equals four. True, and easy to check. A reader could reach the end of it without ever meeting David.

In the revision, an amount is owed by somebody. A first premise gives the verdict against the man in Nathan’s story. A second identifies that man with David. A third identifies the king of Israel with David. A fourth supplies the fact of his rescue from Saul. The conclusion places the obligation and the rescue together on the king.

This is a change of subject in the grammatical sense. Ask who occupies the subject position of the sentence. In the first theorem it is a multiplication. In the later one a series of identifications brings the verdict home to the man who uttered it.

Look for the line that equates the man in the story with David. The proof does not discover that equation by adding sheep. Nathan supplies it. The formal argument makes us write down where we got it.

## A fleet without a calendar

A second working failure presented us with what looked like a counterexample. It concerned ships.

In [Kings at Sea](https://github.com/firstpair/verifiedbible/blob/47c31b014bdcd31ff7e5e8c7efe84ee8a9f590a5/Bible/KingsAtSea.lean#L28), the selected relation between successive voyages is a gap of three years. Call the year of arrival number *i* by the short name *a(i)*. The premise tells us that *a(i + 1) = a(i) + 3* at every index. If we start counting at an arbitrary arrival, when does the fourth one come?

There are three intervals between four arrivals. The fourth comes nine years after the first. Put the years on slips of paper.

| Schedule | First | Second | Third | Fourth |
| --- | ---: | ---: | ---: | ---: |
| A | 0 | 3 | 6 | 9 |
| B | 1 | 4 | 7 | 10 |

In the closed interval from year zero through year nine, A gives us four arrivals. B gives us three. The gap leaves open the calendar date of the first ship. The formal result proves a nine-year difference, preservation of the gaps under a one-year shift, and a difference between the initial date and its shifted value. The little table is our way of making the consequence visible.

The author of an earlier draft had written out three applications of the gap premise and invited Lean’s arithmetic tactic, `omega`, to do the rest. The tactic printed a possible counterexample to the constraints it could see. Its list of quantities included both of these.

```text
a(start + 1 + 1)
a(start + 2)
```

To a reader following the itinerary, there is one ship here. The tactic’s report assigned separate letters to the two expressions. It had abstracted away just the information we needed about the argument of the function. The appearance of a possible counterexample in that report was cause to inspect the abstraction before announcing a new discovery about voyages.

Read the correction slowly. Write the index *start + 3* as *(start + 2) + 1*. The gap rule can now peel off the last voyage. Do the same for *start + 2*. Use the rule once more. Three threes remain, and the arithmetic is over.

We can make a genuine counterexample with the two schedules, too. They disprove the informal claim that knowing the gap alone determines the number of arrivals in our chosen interval. It is worth keeping these two kinds of counterexample apart. One arose in a tactic’s reduced description of a proof problem. The other consists of two complete schedules that satisfy the premise.

## A reed and a superfluous instruction

Ten lines after the first diagnostic, another arrived.

> No goals to be solved

The same file compares two discussions of a reed and the presence of water. One branch of the argument treats the dry case. It applies an existing result called `dry`. In the version we captured, the next instruction was `decide`.

The rewrite had finished the job. The extra command had nowhere to act.

The repair was to erase a few characters. No theory of reeds changed. No new witness was needed. A script giving instructions to a prover has an order in time. A command that was useful yesterday can become an error today because the previous command now does more.

The log put both messages under one failed invocation of Lean. A report organised by file would say we had a problem with *Kings at Sea*. A report organised by tactic would put the reed beside the sheep and Magog, since all three involved `decide`. A report organised by what needed changing would separate every one of them.

That last report is the one we wanted beside us while we worked.
