# What kind of wrong?

Imagine receiving a parcel containing three notes about the same manuscript.

*There is no such name.*

*The name is there, but it belongs to a person.*

*We have proved your sentence false.*

In ordinary correspondence these might be successive refinements of one complaint. In our log they marked three separate stages of progress towards a proof. A fourth note, *We had to stop*, might have arrived at almost any stage.

We began keeping track of what would have to change for another attempt to be worth making. The result was a classification of errors by the kind of correction they licensed.

## The tally behind the stories

The live Bible log included 16 failed Lean invocations with the following source diagnostics. One invocation at sea produced two messages. Preserving both makes the sum of the last column seventeen.

| Evidence in the diagnostic | Example | Messages |
| --- | --- | ---: |
| Unknown identifier | Hurl | 7 |
| Wrong argument type | Appaim | 6 |
| Proposition decided false | Magog | 1 |
| Free variables in a decision | Nathan’s lamb | 1 |
| Arithmetic tactic unable to close the goal | Voyages | 1 |
| A command after the goal had closed | The reed | 1 |

That is a census of messages in the recorded run, with a very limited jurisdiction. The Lean authors had their own audit processes. We could observe only those intermediate states that lived long enough to be read by the conversion worker. If somebody changed a false proposition into a true one between scans, it never entered this table.

There is even a little hazard in counting the messages. Search the log for the exact string `error:` and you will miss Hurl seven times. Its lines begin with `error(lean.unknownIdentifier)`. A very short regular expression had briefly given the unknown identifier the additional distinction of being absent from the list of errors.

## Warnings worth listening to

The same follower recorded 1,335 warning lines from Lean with file and line addresses. Fold together occurrences with the same file, line, column and first line of the message and there are 96 left, in 86 files. That folding rule has its own hazards. A single addition at the top of a file can move an old warning to a new line. We kept the original counts beside the folded ones.

Of the 1,335 messages, 1,321 concerned names that were never explicitly referenced. Thirteen reported that the simplifier already closed the goal. One reported an unused argument to the simplifier. These were warnings. The command left over after the rewrite in the reed proof had been an error. A suggestion to shorten a proof can sound very much like an explanation of why it failed.

It would have been easy to blame the Bible’s authors for all the noise. Of the 96 distinct locations in this particular run, 93 were in Talmud files we were compiling as dependencies. The other three were in *Beyond Jordan*, *Hosea Houses* and *Nile Decree*.

One warning said a variable called `daytime` was never explicitly referenced. At first reading it sounded like an excellent candidate for removal.

The [passage model](https://github.com/firstpair/verifiedtalmud/blob/448b26fac52a38d5c1605f9d49daa2af772ae5df/VerifiedTalmud/PlagueInTheCityGatherYourFeet.lean) concerns an argument in Bava Kamma 60b over whether a distinction between day and night survives a second citation. The model has two switches. It defines the output in terms of the first switch alone. Then it proves a statement about that output for either value of the second switch.

Suppose a programme asks us to set a switch and always ignores it. That can be a defect. Suppose the question we came to ask is whether flipping that switch makes a difference. We shall be rather glad the author kept it on the panel.

There is a critical reading to make here, too. The definition already embodies the conclusion about the irrelevance of the hour. The proof demonstrates the behaviour of that definition. To test the interpretation against a rival, give a second model a day-sensitive rule and ask which words in the passage tell the two apart. The warning has led us straight to the place where the editor exercised judgement.

In the Bible module [*Nile Decree*](https://github.com/firstpair/verifiedbible/blob/47c31b014bdcd31ff7e5e8c7efe84ee8a9f590a5/Bible/NileDecree.lean), a theorem assumes that the departure from Egypt comes no later than the entry into Canaan. Its subject is a seven-day observance. If the last day is six days after the first, counting both ends gives seven. You can see why that part of the conclusion might take no interest in the date of the departure.

The premise gives the interval its intended chronological reading. Subtraction of natural numbers can give a perfectly well-defined answer even when the events are out of order. A mathematically redundant assumption may be the one that keeps a story intelligible.

In a source file, *not explicitly referenced* is quite a precise phrase. A tactic may have access to hypotheses the script never names. Testing redundancy calls for an experiment with the premise removed, or an argument showing exactly where it can be dispensed with. We would hesitate to ask an automatic tidier to decide what the reader ought to know about Egypt.

## A repair guide

Here is the guide we wish we had at the beginning. Work down to the first question whose answer is uncertain.

**Did we select the right object?** A missing module, an unexpected namespace or a theorem filed in a collection can keep a proof out of the job altogether. Compare the manifest with the compiled names and with the register. Keep the missed example as a test case. The evening prayer was our test.

**Were all the inputs read together?** A key without its catalogue declaration can mark a real omission, a stale generated file or a perfectly ordinary interval between two saves. Compare the exact files from the failing snapshot. Recheck a coherent pair. Resist the temptation to invent the missing entry.

**Can the sentence be formed?** A type error says where a proposed object failed to fit. For Appaim we had evidence for a person. The receiving slot expected an entry. That is a reason to read the two constructors and the classification behind them before changing either side.

**Can we give an example on which the sentence fails?** Magog provided one without leaving the catalogue. The sheep supplied two once we tried small numbers. Keep such examples in view when editing the statement. Otherwise a repair that merely removes the troublesome conjunct can look as good as a repair that explains it.

**Is the difficulty with the route to the conclusion?** Recover the exact goal at the failing line. Write out the intermediate dates of the voyages. A tactic’s account of a possible counterexample is a proposal to inspect. A successful rewrite may have left no work for the next tactic.

**What ran out?** A check that reaches a step limit leaves an open question. If a group failed, isolate the difficult cases and recover their neighbours. If the argument is sound but expensive, try a lemma on a variable. Verify the old and new statements against each other before claiming a faster proof.

**Whose failure was it?** A file-table exception belongs to the host. An unavailable lock belongs to the scheduler. A stale snapshot belongs to the inventory. The same terminal can display any of them next to a theorem name. Preserve the distinction in the records you publish.

**What did success mean?** Look for every requested name, a statement, an axiom report, the final verdict, the absence of omissions and a way of reproducing the check. Then go back to the passage and try to think of a defensible reading the model has left out.

## The asymmetric price of a mistake

If we decline to reuse a good proof we spend extra computer time. If we reuse a proof of a subtly different proposition, we can mislead every reader who follows the link. If we stop a run because a dependency changed, we can start again. If we let reports for two incompatible sources masquerade as a single edition, we have given the next editor a detective story.

We like detective stories. We would prefer not to put the reader in one by accident.
