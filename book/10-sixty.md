# A proof in three small pieces

The prologue gave away the end of the pot-lid story. The middle is rather more useful to anyone who might have to do the work again.

A worker reported two refusals in a batch of 57 targets. The label of the batch began *WorkerProofShift*, which sends a reader in entirely the wrong direction if the reader is looking for the dimensions of Gehenna. It was a group of 24 modules. A scheduling decision had made 55 innocent bystanders wait for two troublesome propositions.

We separated the other 23 modules and submitted them together. The 55 targets passed. In the isolated pair we could now change one thing at a time.

## A record of three refusals

| Selection | Time at refusal | What stopped the check |
| --- | ---: | --- |
| Original group | 308 s | 8 GiB per task |
| Pair alone | 559 s | 13 GiB per task |
| Pair with a larger memory allowance | 913 s | 500,000,000 steps per task |

These times are readings in the respective checking logs. The first includes work on the rest of the group. The retry programme eventually specified 26 GiB for the isolated module. The third diagnostic told us which limit it reached. It did not say that the task used 26 GiB.

Each retry bought information. The first split showed that the rest of the batch could be recovered intact. The higher memory budget gave the checker room to encounter another constraint. A half-billion-step ceiling is already ten times the fifty million mentioned as the default in the message. At some point the attractive question changes from “How high can we set this?” to “What exactly have we asked the checker to do?”

In the last failed run, two successive lines could have led an inattentive reader badly astray. The checker reported two refusals. Then it reported zero refusals. The kept set had changed. Read to the end and the meaning is plain. Of 232 declarations, 230 were kept. The two named targets were the very two left out.

It is possible to finish with a collection of impeccable auxiliary work and no proof of either thing you came for.

## Hold the sentences still

We took a working copy of the module. The second conjunct of each theorem was arithmetic. The first checked a piece of Hebrew. Lean’s conjunction introduction let us keep the text check and leave a place for new arithmetic evidence.

Here is the outline before the change.

```lean
  refine ⟨by decide, ?_⟩
  decide
```

In a proof under construction, the question mark asks Lean to give us the remaining goal. The second line supplies its proof. A finished release must have no unanswered question marks of this kind in the proof term.

Think of two columns of quantities. The first carries the numerical value all the way to the right. The second carries a multiplier applied to the world.

| Region | Area in square parasangs | In terms of the world |
| --- | ---: | --- |
| Egypt | 160,000 | 1/3,600 |
| Cush | 9,600,000 | 1/60 |
| World | 576,000,000 | 1 |
| Garden | 34,560,000,000 | 60 |
| Eden | 2,073,600,000,000 | 3,600 |
| Gehenna | 124,416,000,000,000 | 216,000 |

Every row after the world can be described without knowing Egypt’s dimensions. This is the clue. Name the starting area *n*. Leave it alone.

## First piece, two steps

```lean
theorem scale2 (n : Nat) :
    60 * (60 * n) = 3600 * n :=
  (Nat.mul_assoc 60 60 n).symm
```

Associativity usually takes us from the grouping on the right of this equation to the grouping on the left, with 3,600 written as sixty times sixty. The suffix `.symm` turns that equality round. Lean can recognise the little multiplication in the coefficient. We can use the lemma on Egypt. It has nothing to say about the value of *n*.

## Second piece, three steps

```lean
theorem scale3 (n : Nat) :
    60 * (60 * (60 * n)) = 60 ^ 3 * n := by
  rw [← Nat.mul_assoc 60 60,
      ← Nat.mul_assoc 3600 60]
```

Gather two sixties together. Gather the third into the same coefficient. This is the large numerical conclusion in the second proof, obtained by a small number of rearrangements. The number representing Gehenna need never be offered as the answer to an enormous equality test.

Notice a rather pleasing oddity. Both lemmas cover a starting area of zero. We have reached the last row of the table without using the fact that anything has positive area.

## Third piece, one step up

```lean
theorem larger (n : Nat) (h : 0 < n) :
    n < 60 * n :=
  calc
    n = 1 * n := (Nat.one_mul n).symm
    _ < 60 * n :=
      Nat.mul_lt_mul_of_pos_right (by decide) h
```

This is where the impossible world of area zero finally helps. It tells us to make positivity explicit. With that fact in hand, multiplication on the right by *n* preserves the strict comparison between one and sixty.

The word `decide` is still there. We have given it a question it can settle very cheaply.

The final proof starts with positivity of the factors in the area of the world. Positivity passes to the garden, then to Eden. We use `larger` at each of the three places. Transitivity of strict inequality joins the three pieces. In the other hand we hold `scale3 world`, which supplies the exact ratio.

One hand knows how much bigger. The other knows why it must be bigger. If the starting quantity were allowed to vanish, only the first hand could still deliver its equation.

## The experiment

We had two different sorts of correction in front of us. The Magog result required a better proposition. Here it was essential that the propositions stay as they were. A proof of a convenient new claim would have done nothing for the two empty places in the register.

The [before](https://github.com/firstpair/verifiedtalmud/blob/9ff67c7907c670927e0779bbe252638bd9e3b797/VerifiedTalmud/WorldAsALidForGehenna.lean) and [after](https://github.com/firstpair/verifiedtalmud/blob/104d875724e467f272a579a858723d1e6e183a18/VerifiedTalmud/WorldAsALidForGehenna.lean) files are available for comparison. The word list and the quantities are the same. The two registered theorem statements are the same. The two arithmetic proof bodies changed and three auxiliary results appeared. No other module in the inventory imported the changed leaf. We checked that fact before combining its new receipt with the old receipts.

Lean 4.35.0 accepted the revision with the warning about proofs using `sorry` elevated to an error. The isolated AnTT run used one job and a four-gibibyte task limit. Its [batch record](https://github.com/firstpair/verifiedtalmud/blob/104d875724e467f272a579a858723d1e6e183a18/AnTT/batches/VerifiedTalmud.WorldAsALidForGehenna-lemmas.json) accounts for both targets. Seven seconds elapsed in the recorded translation and check. Both targets reported excluded middle.

Remember the earlier 232 declarations? In the success there were **276**. We had increased the number of declarations while making the checking task tractable. Anyone who proposed minimising the declaration count as a way of making the proofs cheaper would have sent us in precisely the wrong direction.

## What we can repeat

There is a difference between repeating a proof and repeating a time measurement. The released source is enough to reconstruct the accepted batch on a compatible installation. Reproducing seven seconds would require, among other things, the same preparation of the Lean objects, much the same hardware and a similar set of other jobs. Even then clocks vary.

The experiment supports a useful working rule. When a large concrete decision defeats a checker, identify the part of the argument that can be made with a variable in place of the largest value. Ask what additional hypothesis that variable needs. Try the smallest counterexample before you start writing. In our case the counterexample and the successful proof both fitted on a pot lid.
