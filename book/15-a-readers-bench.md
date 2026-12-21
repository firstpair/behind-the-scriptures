# A reader at the bench

A source note can say “both kernels passed”. You can make the two kernels say it to you.

There are three stopping places in this chapter. At the first you need a pencil. At the second you need a copy of the release. At the third you need the AnTT tools and a few minutes in which to let a machine read.

## The pencil

We are going back to the evening Shema. Copy down four numbers from the [example night in the source](https://github.com/firstpair/verifiedtalmud/blob/104d875724e467f272a579a858723d1e6e183a18/VerifiedTalmud/Shema.lean#L23). The opening is at zero, the first watch ends at four, midnight is six and dawn is twelve. Across the top of a piece of paper write the three deadlines. Down the left write 0, 4, 6 and 12.

Put a mark in a square if the reading is on time. The opening counts. The deadline itself is too late.

Before you look at the answer, try this. Circle one mark that can be moved to the right without going off the paper. Can you land on a blank?

| Tick | First watch | Midnight | Dawn |
| ---: | :---: | :---: | :---: |
| 0 | yes | yes | yes |
| 4 | — | yes | yes |
| 6 | — | — | yes |
| 12 | — | — | — |

Read the [theorem in Lean](https://github.com/firstpair/verifiedtalmud/blob/104d875724e467f272a579a858723d1e6e183a18/VerifiedTalmud/Shema.lean#L46). The first inequality in its hypotheses licenses the movement to the right. The other hypothesis says you started on a mark. Its conclusion says there will be a mark where you land.

Now count the tick at the deadline as on time. You have changed three squares. Run the pencil test again.

It still works.

We can get the movement theorem right in two different models that disagree about exactly what happens at midnight. A condition at the boundary can matter enormously to someone reading the passage and be quite invisible to a property of the whole table.

Look a little further down [the same file](https://github.com/firstpair/verifiedtalmud/blob/104d875724e467f272a579a858723d1e6e183a18/VerifiedTalmud/Shema.lean#L74). There is a separate result about a person who has yet to read, at the very tick of midnight. Test *that* result under the altered rule.

This is a good place to stop if you have only the pencil. You have found a test for the meaning of the model that the first theorem could never supply.

## A translation from scratch

To try Joseph and the frogs you need the [book repository](https://github.com/firstpair/behind-the-scriptures) and the AnTT checkout described below. You can leave both scripture collections on the shelf. Use a Linux machine with Lean 4.35.0, Rust, a C compiler, Python 3.11 or later, and the matching `antt` and `antt-core` executables. The [experiment notes](https://github.com/firstpair/behind-the-scriptures/blob/main/evidence/README.md#the-frogs-and-the-dreams) describe the setup.

In the book directory, set `ANTT` to the absolute path of the `antt` directory in the Rattle checkout. Choose a new output directory. We shall call ours `river`.

```sh
bash scripts/translate-frogs.sh river
```

The script compiles the exporter and translator, compiles the little file of Lean theorems once, and makes seven trips through the bridge. It leaves the materials for each trip in a directory of its own. Try comparing these two files.

```sh
diff -u river/alone/tree/src/Frogs.antt \
        river/forwards/tree/src/Frogs.antt
```

Look for `pub frogs` in each file. Can you find the first change inside the proof? Now compare `forwards` with `dreams-export-only`. You can give the translator the benefit of Joseph’s vocabulary without asking it to prove anything about the dreams.

## The release

Here and below we use a Unix shell. Start in the book directory. We shall take one small [programme](https://github.com/firstpair/behind-the-scriptures/blob/main/scripts/kernel_pair.py) with us, the one that gives each examiner a chair. It asks the two kernels to work at once, compares their item counts and checks the fingerprints of their input files.

The [Talmud collection](https://github.com/firstpair/verifiedtalmud/tree/104d875724e467f272a579a858723d1e6e183a18) is large. Allow several gigabytes for the checkout and the extracted material. The replay utility uses Python 3.11 or later and the `zstd` command.

```sh
runner="$PWD/scripts/kernel_pair.py"
work=$(mktemp -d)
cd "$work"
git clone https://github.com/firstpair/verifiedtalmud.git
cd verifiedtalmud
git switch --detach 104d875724e467f272a579a858723d1e6e183a18
name=Talmud.Shema.onTime_mono
python3 AnTT/replay.py "$name"
```

You should see a batch ending in `OpenedMem-24`, a path ending in `Shema.antt`, the symbol `OnTime_mono`, the axiom `Prim.Axiom.lem` and the verdict. There were 4,677 declarations retained in that batch. Each kernel checked 10,438 items.

The utility has just read somebody else’s report. Try going a step further.

```sh
python3 AnTT/replay.py --audit --links "$work/links.json"
```

The audit reads the stored inputs, source files, compressed alternatives and batch manifests. It compares digests. It looks for the declarations. It checks the count of results using each combination of axioms. For this edition the totals are 108,090 targets, 2,104 batches and 72,841 source files. The exported map should take you to [line 69 of the AnTT file](https://github.com/firstpair/verifiedtalmud/blob/104d875724e467f272a579a858723d1e6e183a18/AnTT/sources/src/VerifiedTalmud/Shema.antt#L69).

The release audit answers a question the pencil could never settle. Have you got the very files whose contents this edition promises? It takes considerable reading to find out. We still have not run either kernel.

## A clean desk

For the last step use the [AnTT tools at the revision we used](https://github.com/anthropics/rattle/tree/3237c1496bb7566637d2bacf51c67d8c984d4e56/antt). With Rustup and a C compiler available, a build from a separate checkout might look like this. Stay in the same shell so that the variables above keep their values.

```sh
git clone https://github.com/anthropics/rattle.git "$work/rattle"
anttdir="$work/rattle/antt"
(
  cd "$anttdir" &&
  git switch --detach 3237c1496bb7566637d2bacf51c67d8c984d4e56 &&
  cargo build --release -p antt -p antt-core
)
export PATH="$anttdir/target/release:$PATH"
```

If you already have the matching tools on your path, set `anttdir` to point at the directory containing the matching `lib` tree. The checkout includes links into other directories. Keep its layout intact. If your installation uses the original mount at `/opt/antt`, you can leave out the `--antt-root` option entirely.

```sh
python3 AnTT/replay.py "$name" \
  --extract "$work/shema" --antt-root "$anttdir"
```

Start with an empty cache. The first command that does proof work elaborates the project and checks it. Only if that succeeds do we hand the cache to the two kernels. See if you can find the number 10,438 in both their reports. Tell the programme to complain if either examiner comes back with a different number.

```sh
(
  set -e
  cd "$work/shema"
  export ANTT_CACHE_DIR="$PWD/cache"
  mkdir "$ANTT_CACHE_DIR"
  antt check -j 2 --memory-limit 4GiB \
    --step-limit 500000000 src
  ITEMS=10438 python3 "$runner" "$ANTT_CACHE_DIR"
)
```

For this chapter we extracted the evening prayer’s batch anew and checked it on the Linux worker with the installed library. We saw the names of the kernels, `new` and `proved`. Each processed 208 modules. Each reported 10,438 items. At the end of each report we read one word.

```text
passed
```

Open the little programme. Under `--allow-axioms` we have given the examiners three names. How many appeared in the report for the movement theorem? Just one. The three tell you what we would permit the whole project to use. The theorem’s own report tells you what it used.

## A difference of eighteen

We once had a programme that read the first native count it could find. On the evening prayer it had always said 4,704. After we gave the two examiners separate desks it said 3,541. We had lost 1,163 items. Or had we?

Ask for the movement theorem by name. The translated name has a capital O where the Lean name had a small one. Give both examiners exactly the same question.

```sh
(
  set -e
  cd "$work/shema"
  ITEMS=10438 python3 "$runner" --show-both "$PWD/cache" \
    ml.VerifiedTalmud.Shema.OnTime_mono
)
```

Each examiner now prints a line for the batch and a line for this theorem. [Here are the four numbers](https://github.com/firstpair/behind-the-scriptures/blob/main/evidence/parallel-replays.json) in the column headed `items that took an answer from native code`.

| Counted over | new | proved |
| --- | ---: | ---: |
| The whole batch | 3,541 | 4,704 |
| The evening rule and its dependencies | 29 | 47 |

The difference has shrunk to eighteen. We compared every byte of the two listings between the batch count and the final tally. They were identical. The evening rule rests on 285 other items whichever report we read. Both name just one axiom, excluded middle.

Our old command had sent the papers to both examiners and printed [the last examiner’s figures](https://github.com/anthropics/rattle/blob/3237c1496bb7566637d2bacf51c67d8c984d4e56/antt/crates/antt-core/src/lib.rs#L387-L405). With two reports in front of us, we had read the first. Now look at [the counter](https://github.com/anthropics/rattle/blob/3237c1496bb7566637d2bacf51c67d8c984d4e56/antt/crates/antt-core/src/direct.rs#L674-L681). It makes a mark against an item when the kernel takes an answer from native code. That mark records something that happened during the examination. You cannot find it by reading the statement of the theorem.

We tried eleven Talmud theorems, one from each of eleven batches. Every time, the two examiners printed the same listing, down to the last byte. Eight times they disagreed about the number of items that had taken a native answer in the theorem and its dependencies. In the three remaining cases both answers were zero. Those were the bundled leaf, the endives and the stones.

And [David’s song](06-the-second-reading.md#the-reward-of-one-letter)? That seemed the fairest possible test. The whole proof in Lean consists of handing back the assumption `h`. Both examiners printed the same statement and counted the same four other items. How many items, including the theorem itself, took a native answer?

`proved` said two. `new` said none.

One might have hoped to put a tick beside a theorem in a catalogue to say whether it used native calculation. We should have to leave room on the card for the name of the examiner.

## Three more names

Choose any of these for the extraction command. Give each its own directory in place of `shema` in all three steps. Change `ITEMS` to the number in the batch verdict, without a comma. To make a prediction first, leave off `ITEMS=10438` and do the comparison yourself.

```text
Talmud.WorldAsALidForGehenna.consequence
Talmud.FieldVegetables.same_years
Talmud.InscribedStones.successful_copy
```

For these three, replace the prefix `Talmud.` with `ml.VerifiedTalmud.` to get the final argument to the programme. It passes that name to each kernel with `--show`. The spelling of the rest happens to carry across unchanged. As we saw with the evening prayer, this shortcut can let you down. You can look up the actual translations in the [record of fresh checks](https://github.com/firstpair/behind-the-scriptures/blob/main/evidence/replays.json).

Try predicting the order of these three by the number of items checked in each batch. Then try ordering them by the number of items on which the individual theorem rests.

| Subject | Checked per kernel | Other items for the theorem |
| --- | ---: | ---: |
| The pot lid | 4,682 | 2,008 |
| The endives | 10,535 | 18 |
| The stones | 10,430 | 18 |

We have put the smallest batch first. It contains the proof with the longest list of dependencies of these three. Now look at the last word on each theorem’s own line. Twice you should read `none`.

## Whose name is on the door?

Now look for the objection in Esther’s prayer. We extracted the public batch and started again with empty caches. This is the name you can give to the programme in place of `ml.VerifiedTalmud.Shema.OnTime_mono`.

```text
ml.VerifiedTalmud.EstherInTheHouseOfIdols.Talmud-EstherInTheHouseOfIdols-consequence
```

The name has doubled back on itself. A simple change of prefix would have left us asking for the wrong thing. Each kernel checked 8,525 items. Esther’s theorem rested on 1,948 others. For the shepherd in the discussion of the flock the two figures were 8,403 and 4,570. That little detour in the commentary has taken us into a larger family of dependencies than the prayer that sent us there.

These are replays of the published Talmud. The experiments with the dog and the lion used a separate copy of the earlier text imported by the Bible. A reader repeating the two exercises should expect different totals.

## Back to the river

You can repeat the last exercise in the [Bible collection](https://github.com/firstpair/verifiedbible/tree/871e5ff16cc5a01081caace9b12b58c1e5f4f412/AnTT). Keep the directory called `work`, the programme called `runner` and the installation of AnTT from the evening prayer. The Bible will have a new cache.

```sh
git clone https://github.com/firstpair/verifiedbible.git \
  "$work/bible"
cd "$work/bible"
git switch --detach 871e5ff16cc5a01081caace9b12b58c1e5f4f412
name=Bible.Nile.frogs
python3 AnTT/replay.py --audit
python3 AnTT/replay.py "$name" \
  --extract "$work/frogs" --antt-root "$anttdir"
```

Did you get the neighbours and the elders? They gave this batch its name. Between them and the Nile come three more files, the last one about night visions. In this batch there are 76 requested results. The [proof about frogs](https://github.com/firstpair/verifiedbible/blob/871e5ff16cc5a01081caace9b12b58c1e5f4f412/AnTT/sources/src/Bible/Nile.antt#L165) is among them.

Look for `pub frogs`, just as you did in the little export at the start of this chapter. This time the file is `src/Bible/Nile.antt`. Use the two commands below in the same shell. We ask the kernels to show the proof’s dependencies on this first visit.

```sh
(
  set -e
  cd "$work/frogs"
  export ANTT_CACHE_DIR="$PWD/cache"
  mkdir "$ANTT_CACHE_DIR"
  antt check -j 2 --memory-limit 4GiB \
    --step-limit 500000000 src
  ITEMS=5983 python3 "$runner" --show-both "$ANTT_CACHE_DIR" \
    ml.Bible.Nile.frogs
)
```

We went back to the river, the light and the choice in Sirach with clean caches. These are the three names to give to the reader.

```text
Bible.Nile.frogs
Bible.FirstJohn.light
Bible.SirachChoices.choice
```

Before you read the last column, guess which theorem relies on the fewest other items.

| Result | Checked per kernel | Other items |
| --- | ---: | ---: |
| Frogs | 5,983 | 8 |
| Light | 6,062 | 13 |
| Choice | 7,987 | 6 |

Of these three, the result in the largest batch had the fewest dependencies. Its [name](https://github.com/firstpair/verifiedbible/blob/871e5ff16cc5a01081caace9b12b58c1e5f4f412/AnTT/sources/src/Bible/SirachChoices.antt#L296) has had the same adventure as Esther’s. Look what the kernel expects.

```text
ml.Bible.SirachChoices.Bible-SirachChoices-choice
```

Look also at the end of the line for each theorem. All three have a native count of zero. All three say `none`. Even [the light in First John](https://github.com/firstpair/verifiedbible/blob/871e5ff16cc5a01081caace9b12b58c1e5f4f412/AnTT/sources/src/Bible/FirstJohn.antt#L99), in the very batch where we thought we had lost 101 declarations, has come back with every one of the thirteen items it needs.

Now try [David’s song](https://github.com/firstpair/verifiedbible/blob/871e5ff16cc5a01081caace9b12b58c1e5f4f412/AnTT/sources/src/Bible/TwoSamuelMighty.antt#L1459). To hear the two answers we got, repeat the extraction with `name=Bible.TwoSamuelMighty.according`. Use `"$work/song"` in place of `"$work/frogs"` throughout. In the last command give `ITEMS` the value `6828` and ask for `ml.Bible.TwoSamuelMighty.according`.

If it is the verdict you want, the Bible collection has a shorter way of getting it. From `"$work/bible"` run

```sh
python3 AnTT/check.py Bible.TwoSamuelMighty.according \
  --antt-root "$anttdir" --parallel-kernels --timing
```

You will find two start times and two finishing times. Was the second examiner at work before the first had finished? You have the evidence to answer that question for your own reading.

Keep the pencil on the desk. A machine has just finished a great deal of work. It still has no way to tell you which of your two midnight squares you meant to mark.
