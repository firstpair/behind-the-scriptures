# The theorem that missed its train

We nearly lost a theorem about being on time.

It concerns the evening Shema, at the very beginning of the Mishnah. It had a name, a type, a proof, a registration entry, a source reference and a note in English. Yet the Talmud worker failed to find it. In the middle of the traceback sat a name so short that for a moment it looked like a complete diagnosis.

```text
KeyError: 'onTime_mono'
```

To see why the theorem mattered, draw a line for a night. Put four marks on it in increasing order. The first marks the opening of the permitted interval. Then come the end of the first watch, midnight and dawn. The [Lean file](https://github.com/firstpair/verifiedtalmud/blob/104d875724e467f272a579a858723d1e6e183a18/VerifiedTalmud/Shema.lean) offers 0, 4, 6 and 12 as one possible night. The numbers are ticks. Nobody has had to calculate sunset.

Three rules share the first mark and each has a different closing mark. The interval includes its opening and excludes its deadline.

| Tick | First watch | Midnight | Dawn |
| ---: | --- | --- | --- |
| 0 | In | In | In |
| 4 | Out | In | In |
| 6 | Out | Out | In |
| 12 | Out | Out | Out |

Slide a finger along the table. At every tick in the first window, you are also in the other two. Meeting an earlier deadline suffices for meeting a later one. The proof even permits two rules whose deadlines agree.

The file takes care to distinguish meeting a stated time from the question whether a duty remains. The late return of Rabban Gamliel’s sons makes that distinction worth preserving. A little programme that emitted a single red light at midnight would have made its own ruling.

## The missing address

The worker did something eminently sensible for the first fifty thousand or so cases that obeyed our convention. Take a register file, say `WorldAsALidForGehenna.json`. Take its name without the extension. Look in the corresponding Lean module. Collect the theorems to request from that module.

The catch is in the word *corresponding*.

We had 50,352 register files. Two of them, `BavaKamma.json` and `Remaining.json`, are collections. Between them they specify 32 targets. A file with the word *Remaining* on its spine was a perfectly good place for a human being to put a few additional results. No Lean module called `VerifiedTalmud.Remaining` was waiting at the other end.

The first attempt recorded an assertion failure. We had asked the programme to establish that every module we intended to use belonged to its map of available modules. It couldn’t. There was also an attempt to take the worker lock while it was unavailable. The lock did its job. Later, an exception table meant to account for the early collections failed on `onTime_mono`.

Here is where the 32 targets actually lived.

| Lean file | Targets from the two collections |
| --- | ---: |
| KalVachomer | 13 |
| Payment | 8 |
| Muad | 6 |
| Attribution | 2 |
| Damages | 2 |
| Shema | 1 |

The last line counted for very little in a progress display. It counted for everything in the assertion that the selection was complete.

The worker looked up exceptional declarations in the actual source modules, including Shema. The final inventory assigned the 108,090 distinct target names to 50,354 target modules. We could check uniqueness, check that the modules existed, and then hold each successful batch to the list of names it had promised.

Anyone adapting the programme should know a limitation of this repair. For those few exceptional sources the lookup used the final component of a theorem name. It worked for this collection. Two different namespaces can each quite lawfully contain a theorem called `consequence`. A general replacement should obtain the qualified names and their home modules from the compiled Lean environment. Retain the odd little test with the Shema when you do it.

## A second missed connection

The Bible worker, too, once knew a little less about filing than we thought. A Python line asked for the single namespace in a source file. The machine replied that it had too many values to unpack.

Look at the [Genesis volume in the canon](https://github.com/firstpair/verifiedbible/blob/47c31b014bdcd31ff7e5e8c7efe84ee8a9f590a5/Canon/Books/BGen.lean). It opens a namespace called `Bible.Canon`. It then opens another called `BGen`. Near the end it declares `correct` and `retained`. Then it closes the two namespaces in reverse order.

All 73 generated book files in the snapshot we inspected used this two-level arrangement. An attempt to use the first namespace would have given dozens of theorems the same apparent name. Taking only the last would have thrown away their family name.

We followed the openings and closings with a stack. Enter a namespace, put the name on the stack. Leave it, take the name off. At a declaration, read the stack in order and append the local name. In our example the first result becomes `Bible.Canon.BGen.correct`.

The two runs on either side of this failure even had the same source snapshot identifier. Fixing our way of reading the sources let us get on with checking them. The Bible had stood still for once.

The scanner understands the conventions of these files. Lean’s language permits a great many other ways of introducing a name. At several points in this book it will be convenient to say “all the theorems”. Our counting unit is a declared target in the specified inventory. That statement can be checked by comparing two finite lists. It makes an excellent defence against a spelling mistake and a poor substitute for reviewing the rules that produced the first list.

## Follow the ticket

Here are the names on the evening prayer’s journey.

| Where we looked | What we found |
| --- | --- |
| Source reference | Mishnah Berakhot 1:1 |
| Register | Remaining |
| Lean module | VerifiedTalmud.Shema |
| Lean theorem | Talmud.Shema.onTime_mono |
| AnTT module file | VerifiedTalmud/Shema.antt |
| AnTT declaration | OnTime_mono |

Its batch carries the name of a different module, *ShemFromShimonAndTheOpenedMem*. That happened to be the first module in a group. Imagine trying to reconstruct this itinerary by guessing from the name of the batch alone.

The most useful small object we made for the release may be the index that lets you start with the Lean theorem and walk the whole way. Let us follow it one step further, into the proof itself.
