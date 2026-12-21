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

Here and below we use a Unix shell. Work in a new directory. The [Talmud collection](https://github.com/firstpair/verifiedtalmud/tree/104d875724e467f272a579a858723d1e6e183a18) is large. Allow several gigabytes for the checkout and the extracted material. The replay utility uses Python 3.11 or later and the `zstd` command.

```sh
git clone https://github.com/firstpair/verifiedtalmud.git
cd verifiedtalmud
git switch --detach 104d875724e467f272a579a858723d1e6e183a18
name=Talmud.Shema.onTime_mono
python3 AnTT/replay.py "$name"
```

You should see a batch ending in `OpenedMem-24`, a path ending in `Shema.antt`, the symbol `OnTime_mono`, the axiom `Prim.Axiom.lem` and the verdict. There were 4,677 declarations retained in that batch. Each kernel checked 10,438 items.

The utility has just read somebody else’s report. Try going a step further.

```sh
work=$(mktemp -d)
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

Start with an empty cache. The first command that does proof work elaborates the project and checks it. Only if that succeeds do we hand the cache to the two kernels.

```sh
(
  set -e
  cd "$work/shema"
  export ANTT_CACHE_DIR="$PWD/cache"
  mkdir "$ANTT_CACHE_DIR"
  antt check -j 1 --memory-limit 4GiB \
    --step-limit 500000000 src
  axioms=Prim.Axiom.ac,Prim.Axiom.lem,ml.Base.Choice.eps
  antt-core --kernel both -j 1 --memory-limit 4GiB \
    --step-limit 500000000 --arena-nodes 1073741823 \
    --allow-native-ext nat --allow-axioms "$axioms" \
    "$ANTT_CACHE_DIR"
)
```

For this chapter we extracted the evening prayer’s batch anew and checked it on the Linux worker with the installed library. We saw the names of the kernels, `new` and `proved`. Each processed 208 modules. The report gave us the same 10,438 items, with 4,704 items taking an answer from native code. The last line was one word.

```text
passed
```

There are three names on the command line after we expand the variable `axioms`. There was just one in the report for the movement theorem. The command specifies what we would allow in the project. The theorem’s own report records what it used.

Ask for that report from your own cache. The translated name has a capital O where the Lean name had a small one.

```sh
(
  set -e
  cd "$work/shema"
  axioms=Prim.Axiom.ac,Prim.Axiom.lem,ml.Base.Choice.eps
  antt-core --kernel both -j 1 --memory-limit 4GiB \
    --step-limit 500000000 --arena-nodes 1073741823 \
    --allow-native-ext nat --allow-axioms "$axioms" \
    --show ml.VerifiedTalmud.Shema.OnTime_mono "$PWD/cache"
)
```

Look near the end. The evening rule rests on 285 other items. For the named proof and its dependencies you should read 47 where the whole batch said 4,704. Only excluded middle appears on this line.

## Three more names

Choose any of these for the extraction command. Give each its own directory in place of `shema` in all three steps.

```text
Talmud.WorldAsALidForGehenna.consequence
Talmud.FieldVegetables.same_years
Talmud.InscribedStones.successful_copy
```

For these three, replace the prefix `Talmud.` with `ml.VerifiedTalmud.` to get the argument to `--show`. The spelling of the rest happens to carry across unchanged. As we saw with the evening prayer, this shortcut can let you down. You can look up the actual translations in the [record of fresh checks](https://github.com/firstpair/behind-the-scriptures/blob/main/evidence/replays.json).

Try predicting the order of these three by the number of items checked in each batch. Then try ordering them by the number of items on which the individual theorem rests.

| Subject | Checked per kernel | Other items for the theorem |
| --- | ---: | ---: |
| The pot lid | 4,682 | 2,008 |
| The endives | 10,535 | 18 |
| The stones | 10,430 | 18 |

We have put the smallest batch first. It contains the proof with the longest list of dependencies of these three. Now look at the last word on each theorem’s own line. Twice you should read `none`.

## Whose name is on the door?

Now look for the objection in Esther’s prayer. We extracted the public batch and started again with empty caches. This is the name you can give to `--show`.

```text
ml.VerifiedTalmud.EstherInTheHouseOfIdols.Talmud-EstherInTheHouseOfIdols-consequence
```

The name has doubled back on itself. A simple change of prefix would have left us asking for the wrong thing. Each kernel checked 8,525 items. Esther’s theorem rested on 1,948 others. For the shepherd in the discussion of the flock the two figures were 8,403 and 4,570. That little detour in the commentary has taken us into a larger family of dependencies than the prayer that sent us there.

These are replays of the published Talmud. The experiments with the dog and the lion used a separate copy of the earlier text imported by the Bible. A reader repeating the two exercises should expect different totals.

Keep the pencil on the desk. A machine has just finished a great deal of work. It still has no way to tell you which of your two midnight squares you meant to mark.
