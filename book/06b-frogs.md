# What happened to the frogs?

There was one more question we could put to the reports. Did an axiom ever disappear on the journey from Lean to AnTT?

We made a list of the 13,539 arguments in the Bible register. We asked Lean to print the axioms of each compiled theorem. We compared the answers with the lists in the register, all of which agreed. Then we set the new lists beside them, matching on the full name of each theorem. We wanted to see the rows where the first list had at least one entry and the second list was empty.

Three rows came back.

The frogs in the Nile. The choice between fire and water. The difference in the fortunes of two working people.

## An exception for the river

In [Exodus 8](https://github.com/firstpair/verifiedbible/blob/47c31b014bdcd31ff7e5e8c7efe84ee8a9f590a5/Bible/Nile.lean#L35), Pharaoh has an urgent interest in the departure of the frogs. Moses can promise him an end to the plague and still leave frogs in the river. There is a respectable logical problem here about what it means for something to be gone.

We have three lamps on a panel. A lamp is lit if there are frogs in the place named underneath it. The labels are *houses*, *people*, *channel*. Put out the first two lamps. Leave the third lit.

We want a little instrument with two windows. In one we display the answer to “Are there frogs in the houses or among the people?” In the other we display the answer to “Are there frogs anywhere on this panel?”

Put the switches behind the panel and show a friend only the windows. Can your friend tell whether there are frogs in the river? With *no* and *yes* showing, there is only one possible setting. Now switch on the lamp for houses. Both windows say *yes*. You can empty the river and fill it again without your friend noticing a thing. In fact six of the eight possible settings give that same pair of answers.

Here is the instrument in Lean. A pair of upright strokes means *or*.

```lean
theorem frogs (houses people channel : Bool)
    (hh : houses = false) (hp : people = false)
    (hc : channel = true) :
    (houses || people) = false ∧
    (houses || people || channel) = true := by
  simp [hh, hp, hc]
```

We asked about the assumptions of this theorem. Lean returned `propext`. This principle lets us turn an equivalence between two propositions into an equality between them. Where in the world did we need such a principle to look at three lamps?

Look at the last line. We had invited the simplifier to decide how to get from the question to the answer. We could ask it to step aside.

In [a separate copy of the experiment](https://github.com/firstpair/behind-the-scriptures/blob/main/evidence/Frogs.lean) we kept the same hypotheses and conclusion. In place of the last line we wrote these four.

```lean
  cases hh
  cases hp
  cases hc
  exact ⟨rfl, rfl⟩
```

Each of the first three lines uses an equality to put the specified value in place of a switch. After that, each window gives the right answer just by the rules of calculation. `rfl` means that both sides agree by those rules. We asked Lean the same question again.

```text
'Workshop.frogs' depends on axioms: [propext]
'Workshop.frogsByCases' does not depend on any axioms
```

We had made an axiom disappear without leaving Lean.

Now open the AnTT translation of the **first** proof in its Bible batch. You can follow a temporary result called `s1` for the first two lamps together. There is another, `s2`, for the evidence that their combined reading is false. The second half of the proof carries this result into a calculation involving the river. The whole translated theorem rests on eight other items. Its axiom list is empty.

Which answer should we give to the question “Does this passage depend on propositional extensionality?” We should start by asking which of the three proofs is meant. We should also make sure the person asking knows how much of Exodus is in the three lamps. There is no clock on our panel. We have proved nothing about how quickly relief came.

## The choice that needed no choice

The second row belonged to [Sirach 15:14–18](https://github.com/firstpair/verifiedbible/blob/47c31b014bdcd31ff7e5e8c7efe84ee8a9f590a5/Bible/SirachChoices.lean#L101). The images come in pairs. Fire and water. Life and death. What would it take to honour either selection a person could make?

Call the arrangement for giving a person the thing selected `grant`. It has two possible inputs. We have a guarantee that if we select the first, we get the first. We have another guarantee that if we select the second, we get the second. We want to identify the entire arrangement with the identity function, the one that gives back just what it was handed.

```lean
theorem choice (grant : Bool → Bool)
    (one : grant true = true)
    (other : grant false = false) : grant = id := by
  funext a
  cases a
  · exact other
  · exact one
```

The delightful thing about looking up a theorem called `choice` in two lists of axioms is that one can find no axiom of choice in either list. The guarantees have already been given to us. The step that leaves a mark in Lean is `funext`. We are allowed to establish equality of functions by checking their agreement at every input.

Ask Lean what its proof of function extensionality uses and it answers `Quot.sound`, a principle about identifying equivalent representatives in a quotient. That is also the sole entry beside our theorem in the Lean register. There are no quotients in the story of the two alternatives. We have followed an ordinary move in the written proof down to the way a library provides it.

In AnTT the equality of these functions can be supplied as a path. At a position along the path, ask for the value of the function at a particular input. Look up the corresponding position on the path for that input. The [bridge library](https://github.com/anthropics/rattle/blob/3237c1496bb7566637d2bacf51c67d8c984d4e56/antt/mathlib/tools/translate/base/src/Base/Primitives.antt#L78) expresses the move in a line. In the generated proof we saw the two binders, `λ i a`, and then the cases for the two inputs. Its list is empty.

## Two people at work

Our third case was about [Sirach 31:1–6](https://github.com/firstpair/verifiedbible/blob/47c31b014bdcd31ff7e5e8c7efe84ee8a9f590a5/Bible/SirachNeighbours.lean#L157). Both people labour. One is wealthy. The other is poor. Imagine a clerk determined to keep only one fact about each person, whether that person labours. Can the clerk devise a rule that recovers the right answer to the question about wealth for everybody?

Give the clerk every advantage. The rule can be any function from propositions to propositions. There are no demands about speed or simplicity. We shall never ask the clerk to tell us how the rule works.

The Lean proof actually calls `propext` by name. To see why, suppose we write *A labours* on one card and *B labours* on another. We can give a proof of either assertion whenever we are given a proof of the other, since we already have both proofs. The assertions are equivalent. By propositional extensionality we can use them as equal inputs to the clerk’s function. The output about A can now be carried across to B. A rule which was right about A must be wrong about B.

This time we could still see the name `propext` in the translated proof. How could the final list be empty?

Follow the name. In Lean we arrive at an axiom. In [the translator’s representation of propositions](https://github.com/anthropics/rattle/blob/3237c1496bb7566637d2bacf51c67d8c984d4e56/antt/mathlib/tools/translate/base/src/Base/Prop.antt#L88) we arrive at a definition with a proof. The truth values are represented by a type with two possibilities. One can inspect the cases. If the values disagree, one of the two directions of the proposed equivalence leads to a contradiction. The remaining cases give equality.

Among our three vanished entries, this was the one that most repaid looking for the missing name. It was right there on the page, doing its old job with a different warrant.

The clerk’s difficulty deserves a qualification of its own. Let the clerk also ask how many hours each person laboured. The proof has nothing to say about the new file. It is a small and exact result about what has been lost by keeping a single fact.

## The traffic in the other direction

Here are all the Bible arguments, leaving the quotation and index jobs aside. Each cell counts names.

| Lean report | AnTT list empty | AnTT lists an axiom |
| --- | ---: | ---: |
| Empty | 1,056 | 6,711 |
| Lists an axiom | 3 | 5,769 |

The number across the diagonal from three is 6,711. All those AnTT lists name excluded middle alone. If we had taken a change in one direction as evidence of a miracle, the change in the other would have looked like a catastrophe.

We have an example of the much more common direction ready to hand in the Talmud. Remember the evening prayer? Lean reports no axioms. AnTT reports excluded middle. We extracted that particular batch again to find a route from the familiar proof to the unfamiliar entry.

Start with the comparison `≤` in the time window. Follow the operation for natural numbers into the batch’s own `Init/Prelude.antt`. The definition at line 21 says, roughly, that if a property holds at the smaller number and survives each step to a successor, it holds at the larger. This is a way of expressing an order relation by quantifying over properties. We have met the word *every*.

Now follow [the universal quantifier](https://github.com/firstpair/verifiedtalmud/blob/104d875724e467f272a579a858723d1e6e183a18/AnTT/sources/src/Base/Logic.antt#L22). There is a type of functions giving evidence at every input. The translator needs a truth value for the assertion that there is such evidence. The [operation that supplies the truth value](https://github.com/firstpair/verifiedtalmud/blob/104d875724e467f272a579a858723d1e6e183a18/AnTT/sources/src/Base/Prop.antt#L32) uses excluded middle. We can see the name `lem`.

Nothing in the last line of the evening proof asks us to decide an arbitrary proposition. We found a route to excluded middle by following the meaning of a comparison in its *statement*. The same name can enter by other routes too. We have found enough to explain its presence.

How often did we see this sort of change in the Talmud? We asked Lean about all 108,090 names, taking care to use the two revised proofs for the pot lid. We counted 55,379 empty lists in Lean. Two were empty in AnTT too. The remaining 55,377 named excluded middle in AnTT. We would have to read a great many more definitions to give the particular route for each one.

There is a small pleasure in the two ends of this excursion. The story of the frogs led us into a simplifier, and the story of the evening prayer led us into the meaning of *every*. In neither story could we have guessed the contents of the report from the size of the problem.

## What Joseph did for the frogs

We thought this chapter was finished. Then we tried the instructions we meant to give the reader.

Our plan was to save everybody the trouble of installing two enormous collections in order to see a single translation. We copied the little theorem about frogs into a file of its own. We asked Lean to compile it and the bridge to translate it. We ran both kernels. Everything passed. We looked for our eight supporting items.

There were 298.

There was an axiom too. Excluded middle. We had produced a successful demonstration that the reader following our instructions would fail to reproduce our result.

First we suspected the copy. We went back to the file `Bible/Nile.lean` from the exact Bible revision. It has thirteen theorems. We compiled it once. We sent just the frogs to AnTT. The report said 298. We sent all thirteen theorems. The frogs were back to eight.

We tried asking for the frogs and just one neighbour, the [first theorem in the file](https://github.com/firstpair/verifiedbible/blob/47c31b014bdcd31ff7e5e8c7efe84ee8a9f590a5/Bible/Nile.lean#L4).

In Genesis 41 Pharaoh has two dreams. One concerns cattle, the other ears of grain. Joseph says the two dreams are one. In the model we must count seven years of plenty and seven lean years once. Counting a separate period for each dream would give twice as many years.

```lean
theorem twoDreams (good lean : Nat)
    (hg : good = 7) (hl : lean = 7) :
    good + lean = 14 ∧
    good + lean < 2 * (good + lean) := by
  omega
```

Joseph and the frogs together gave us eight. Putting Joseph first or last made no difference. Some neighbours worked as well as Joseph. Others made no difference at all.

There are two lists in this operation. The first is the list of names given to the **exporter**. It goes into Lean’s compiled material and writes a file of declarations that the translator can use. The second is the list of **targets** for which we actually want results. We had always had good administrative reasons for keeping those lists the same.

We let them come apart. We exported Joseph and the frogs. From that file we asked for the frogs alone.

Eight.

We went looking in the translator. Near the top of [a file called `lines.rs`](https://github.com/anthropics/rattle/blob/3237c1496bb7566637d2bacf51c67d8c984d4e56/antt/mathlib/tools/translate/src/lines.rs#L17) is a list of seven declarations. The file provides rules for shortening proofs. To use those rules the translator wants all seven declarations available. If even one is missing it starts with an empty table of rules.

In the export for the frogs alone, six were present. The missing name was `Eq.mp`.

Suppose that two propositions are equal. A proof of the first can serve as a proof of the second. The operation called `Eq.mp` makes the trip in that direction. Its partner, `Eq.mpr`, goes the other way. Our small export already contained `Eq.mpr`. The export that included Joseph’s arithmetic contained both.

We could do a very precise experiment now. We put both theorems in our little file with the exercises about the lamps. We compiled the file once. In the four trials below we kept asking for the frogs alone. We changed only which declarations we asked the exporter to bring along.

| Extra name for export | Constants exported | Other items for the frogs | Axioms |
| --- | ---: | ---: | --- |
| None | 571 | 298 | Excluded middle |
| `Eq.mpr` | 571 | 298 | Excluded middle |
| `Eq.mp` | 572 | 8 | None |
| `twoDreams` | 1,499 | 8 | None |

The first two runs gave identical proof text after we folded the white space. The last two also agreed. The printed AnTT type of the theorem was the same in every run. We finished by asking for the original small export again. Back came the 298.

You can see the change on the second working line of the generated proof. In the long version `s2` names a proposition, that the first two lamps together read false. In the shorter one `s2` already contains the evidence. The extra declaration has made a different way of writing the proof available to the translator. The frogs have no mathematical dependence on Joseph’s interpretation of Pharaoh’s dreams.

This is why we have kept the batch names beside individual results. Even the exact Lean file, the version of the translator and the name of the theorem can leave out a fact needed to reproduce the proof. One may have to know who else was travelling that day.
