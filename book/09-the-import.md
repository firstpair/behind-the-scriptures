# Two Talmuds on the same desk

Which Talmud did we just search?

While we were putting the Bible into Lean we borrowed names, word lists and whole arguments from Verified Talmud. The Bible kept the address of the edition from which we borrowed them. The Talmud went on growing.

By the time a second worker took up the Talmud in earnest, the Bible worker had already translated a considerable amount of it into AnTT. It seemed an obvious kindness to introduce the two workers.

Alexy asked us to find out which shared theorems we had already translated. The question sounded like an afternoon’s work with two alphabetical lists. It produced one of the least intuitive results of the project.

Of 2,514 shared Talmud modules with registered results, we could certify **two** as having the same source all the way down.

## Which Talmud?

There was the copy of Verified Talmud specified in the Bible’s build file, and there was the much newer copy on which we were running the full Talmud verification. Either copy could supply a file called *YehudaAndYoseOnTwoVisions*. Both could supply a theorem called `textualCase`. We had good reason to expect agreement on the passage about the flash of light.

We compared the two files. They agreed byte for byte.

At the top of each was this line.

```lean
import VerifiedTalmud.Catalog
```

We compared the catalogues. They differed.

Perhaps the difference was the addition of a name on the other side of the alphabet, one that could have no bearing on Ezekiel. Our test had no means of proving that. We had chosen the module as our unit of comparison. Under that rule the two otherwise identical files went into the pile marked *check again*.

The distinction is important enough to put some actual numbers beside it.

| Question | Count |
| --- | ---: |
| Talmud files brought into the Bible source snapshot | 2,517 |
| Of these, files with identical text in the newer collection | 2,347 |
| Imported files containing registered Talmud targets | 2,514 |
| Of these, files with identical text | 2,346 |
| Target modules with identical text throughout their imports | 2 |
| Registered targets in those two modules | 40 |

The difference of three files in the first and third rows is perfectly prosaic. *Person*, *Catalog* and *CatalogAdditions* were needed in the library without being members of the target selection under comparison. The difference between 2,346 and two tells us something substantial about how the library was organised.

The survivors were *Damages* with 27 targets and *KalVachomer* with 13. Within our map of project imports, Damages has no predecessors. KalVachomer imports Damages. The changed roll of names could not reach them by either route.

This was a conservative test of reuse. It says nothing about 2,344 identical texts having become mathematically different. If we wanted to recover more work safely, we could try comparing the particular declarations a proof used, right down to their types, bodies and relevant environment. We would then owe the reader a convincing account of the new test. For the release we were prepared to spend the extra computer time.

## A proof at the bottom of somebody else’s page

There was another trap. Search the Bible archives for a Talmud name and you can find it in at least three places.

It may occur on a line importing another module. That tells us where to look. It may have its own translated declaration and proof body in a project the kernels accepted. That is substantial evidence. Or it may appear on the list of theorems we expressly asked the checker to print and report on. In that last case we can hand a reader its individual statement and axiom report.

We wanted all three distinctions to survive our account of sharing. One scan of historical Bible results found 5,036 distinct Talmud theorem names represented by translated proofs as dependencies. On that scan **zero** had been expressly requested as Talmud targets. The worker had been asked for Bible propositions. It had brought along a library.

The number 5,036 belongs to a running historical search across archives. The 5,014 different names in the final quotation register belong to a specific list of links. Neither is a correction to the other. In particular a dependency can be needed for a Bible reading outside the set of quotation links we counted earlier.

So the Talmud worker got its own list. A shared index let it report prior occurrences and let the Bible worker see compatible Talmud work in return. A matching name never earned a tick by itself. The selected theorem had to be accounted for, and the kernels received the dependencies for the particular project they were checking.

## The expensive flash

Remember the two images of light in Chagigah? We found the same named proof in the timing reports for the Talmud and the Bible.

In the Talmud batch the translator listed the time on `YehudaAndYoseOnTwoVisions.textualCase` as 0.4 seconds. In a large combined Bible index job the line telling us it was still working on that term appeared again and again, roughly twenty seconds apart. Past one minute. Past five. Past ten.

We checked the source file. Same words. Same calculation with lists of letters. Same distinction between the openings and endings of the two answers.

The translator eventually reported 733.7 seconds in one Bible job and 744.0 in the other. A second imported proof, about two faces, took 180.7 and 184.3 seconds respectively. We had started a separate experiment combining the two selections and putting the troublesome import first. Both original translations completed with no failures before that experiment was needed. We stopped the duplicate. It supplied no release result and settled no question about the cause.

A ratio is terribly easy to calculate here and terribly hard to interpret. We were comparing runs with different enclosing projects, import environments, numbers of declarations and competing jobs. The measurement is for work attributed to an item during translation. It includes neither the whole batch nor just a kernel’s decision about the theorem. We cannot use it to rank two proof assistants.

What the observation did change was the way we watched a long run. If the name of a small theorem persists on the screen, we now want to know what else is open on the desk. And if one worker reports that the theorem was quick, we ask which worker, which imports and which part of the job supplied the clock.

## The courtesy of an old address

A new release of Verified Talmud reached its public repository during the Bible run. The Bible’s Lake file still referred to [the older revision](https://github.com/firstpair/verifiedtalmud/tree/448b26fac52a38d5c1605f9d49daa2af772ae5df). We checked all 2,517 imported files against that revision and kept the pin.

An upgrade would require a new build and a new record of the results. The exact old address is a courtesy to the next reader. With both versions to hand we could ask a question that had been bothering us since we first did the subtraction.

What had disturbed the dependencies of **2,344 proof files** without changing a single letter in the files themselves?
