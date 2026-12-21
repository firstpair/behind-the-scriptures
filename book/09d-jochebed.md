# The two names of Jochebed

You can get to Jochebed in our directory by typing Yocheved, Yokhebed, Jochebed or Jokheved. Her heading is *Yokheved*. Allow us two more names for her. Under one of them we could build a proof we could not replay.

## An ox in a courtyard

The first [little library](https://github.com/firstpair/verifiedtalmud/tree/58013a4d23e4c7c9460929fde47d08f9b7057644) in the history of our project, on 8 December 2026, concerns damages. Put an ox with no established propensity to gore in the injured party’s courtyard. It gores. Hold the facts still and change the opinion under which we assess the damage. Under Rabbi Tarfon we have full liability. Under the Sages we have half.

That is an admirable way of beginning a Talmud in Lean. Give the disagreement somewhere to live.

In those files a theorem can ask for a whole set of opinions. Which settings could we let a reader change and still have a proof? We took that question with us.

By [12 December](https://github.com/firstpair/verifiedtalmud/commit/bcda5fcc6095703d2eab724efe2fcaa9a46087f1) the register had 402 results with references, and we were working in both Talmuds. Claude and Codex worked in parallel on the Lean files. Alexy kept asking for more of the text, and for the people in it. While a machine was checking one stretch we could be well into the next. We could write a batch before we knew which of our habits in the previous one we were going to regret.

## The anonymous middle

Consider [our first night](https://github.com/firstpair/verifiedtalmud/blob/104d875724e467f272a579a858723d1e6e183a18/VerifiedTalmud/Shema.lean), the one at the beginning of Mishnah Berakhot. The opening of the time for saying the Shema is given by what the priests do. They come in to eat their *terumah*, the portion set aside for them. How many hours from there to the end of the first watch?

Here we could leave the length of a watch open. Require only that the first watch end after the opening and before midnight, with dawn still to come. Let the reader move all four marks.

Then there was a small decision for the name index.

```lean
def speaker : Rule → Option Person
  | .firstWatch => some .eliezer
  | .midnight => none
  | .dawn => some .gamliel
```

Why `none` when we know the speakers? The Sages speak collectively. The function has a place for one person. We were unwilling to promote a spokesman.

The most consequential decision was to ask two questions of a man coming home at midnight. Has he met the safeguard? If he has yet to recite, does he still owe the recitation? Treat the closing instant as outside its window and follow Rabban Gamliel’s answer to his sons. At the very same tick the answers are no and yes. We wanted that exact instant among the theorems. A test at a quarter past twelve would have let us get away with either convention at the boundary.

There is a small historical curiosity here. Go all the way back to the register of 402. Look for `onTime_mono` in the five entries filed under Shema. It is missing. Look under [Remaining](https://github.com/firstpair/verifiedtalmud/blob/bcda5fcc6095703d2eab724efe2fcaa9a46087f1/statements/Remaining.json). There it is. It already travelled separately from its companions. In the release register its editorial links include Eliezer and Gamliel. The general comparison of deadlines in its type needs neither man by name. This arrangement long preceded the search for the missing theorem on the way into AnTT.

## The palanquin

On the morning of 14 December we had a problem with [Bava Batra 120a, paragraphs 2 and 3](https://www.sefaria.org/Bava_Batra.120a.2-3).

Take the tradition that Jochebed was born at the entry into Egypt, that the stay lasted 210 years and that Moses was eighty at the Exodus. How old was his mother at his birth? We had given a theorem three numbers to work with, two as conditions and one as the answer. It did the subtraction and got 130.

The passage is concerned with the startling youth of this woman and with a verb. Why do we read that Amram *took* her when he took her *back*? He made a wedding of it. He seated her in a palanquin. Aaron and Miriam sang before her.

Here we ran into precisely the opposite difficulty to the one with the ox. There is nothing particularly enlightening about asking a computer which verb it likes. We gave it the distinction made in this reading. If it is a remarriage, will performing the wedding ceremony afresh make any difference to the verb we expect? In the second theorem we quote the words for seating her in the palanquin, check the two singers and calculate the answer both ways. Our two little numbers for the verbs, zero and one, have all the poetry you would expect.

Notice who has a formal part. The two singers do. The authority reporting the interpretation does. Jochebed herself has her name in the title of the question and in the name of the Lean file. You can go from her directory entry to the folio. Her own key is absent from both propositions in this file.

The file compiled. When the checker went back over it in a fresh environment it objected to the second theorem.

```text
(kernel) application type mismatch
  id (Eq.refl Bool.true)
```

The [old file](https://github.com/firstpair/verifiedtalmud/blob/6f36bae89559a9d457c78cfd1a703beacc8bb7f9/VerifiedTalmud/JochebedAtOneHundredThirty.lean) was called `JochebedAtOneHundredThirty`. The [new one](https://github.com/firstpair/verifiedtalmud/commit/11b648d003c2165abbe54acfdfe35b022ffdd328) was called `JochebedYouthRestored`. We changed the namespace at the beginning and the corresponding name at the end. Everything between those two lines remained letter for letter the same.

The proof passed.

## Change one name at a time

Two things had changed, the file on disk and the names Lean gave the declarations inside it. For this chapter we retrieved both versions. Their imports were identical. We crossed the names.

| File | Namespace | Build | Fresh replay |
| --- | --- | --- | --- |
| Age | Age | Pass | Fail |
| Age | Youth | Pass | Pass |
| Youth | Age | Pass | Fail |
| Youth | Youth | Pass | Pass |

*Age* and *Youth* abbreviate the names above. After each build we asked `leanchecker --fresh` to replay the compiled module. Both failures identified `consequence` in the old namespace. We have put the [four results](https://github.com/firstpair/behind-the-scriptures/blob/main/evidence/jochebed.json), with the exact version of Lean 4.35.0 and the beginning of each diagnostic, beside this book.

The failure followed the internal name. We cannot tell you why. The arithmetic was in the other theorem.

Change the owner of an objection and both proofs pass. Change the name under which we file a wedding and the fresh checker accepts only one. We needed to go back to the page for the first and back to the machine for the second.
