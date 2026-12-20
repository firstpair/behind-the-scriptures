import VerifiedTalmud.OccurrenceLookup

/-!
An experiment for *The second Joḥanan*. The reference and the original
English token cannot recover all eighteen readings of the pointed witness.
How close can any rule of that form get? Count an abstention as a miss.
The examples attaining the bounds are fitted to this sample.
-/

namespace Workshop.TwoColons
open Talmud Talmud.Catalog Talmud.NameWitnesses

abbrev ReadName := Row → Option Person

def miss (f : ReadName) (r : Row) : Nat :=
  if f r = decode r.pointed then 0 else 1

def errors (f : ReadName) : Nat := (sample.map (miss f)).sum

private theorem collision (f : ReadName) (a b : Row) (same : f a = f b)
    (different : decode a.pointed ≠ decode b.pointed) :
    1 ≤ miss f a + miss f b := by
  unfold miss
  split <;> split
  · rename_i ha hb
    exact False.elim (different (ha.symm.trans (same.trans hb)))
  all_goals decide

-- Separate the two rows each in Ketubot, Eruvin and Maaser Sheni.
-- The intervening blocks have seven and five rows respectively.
private theorem tally (f : ReadName) :
    errors f =
      (miss f sample[0] + miss f sample[1]) +
      (((sample.drop 2).take 7).map (miss f)).sum +
      (miss f sample[9] + miss f sample[10]) +
      (((sample.drop 11).take 5).map (miss f)).sum +
      (miss f sample[16] + miss f sample[17]) := by
  have parts : sample = [sample[0], sample[1]] ++ (sample.drop 2).take 7 ++
      [sample[9], sample[10]] ++ (sample.drop 11).take 5 ++
      [sample[16], sample[17]] := by rfl
  unfold errors
  conv =>
    lhs
    rw [parts]
  simp only [List.map_append, List.sum_append, List.map_cons, List.sum_cons,
    List.map_nil, List.sum_nil, Nat.add_zero]

def exactWord (rule : String → String → Option Person) : ReadName :=
  fun r => rule r.ref r.original

def asName (rule : String → Option Person → Option Person) : ReadName :=
  fun r => rule r.ref (decode r.original)

theorem twoUnavoidable (rule : String → String → Option Person) :
    2 ≤ errors (exactWord rule) := by
  have k := collision (exactWord rule) sample[0] sample[1] rfl (by decide)
  have m := collision (exactWord rule) sample[16] sample[17] rfl (by decide)
  rw [tally]
  omega

theorem threeUnavoidable (rule : String → Option Person → Option Person) :
    3 ≤ errors (asName rule) := by
  have k := collision (asName rule) sample[0] sample[1] rfl (by decide)
  have e := collision (asName rule) sample[9] sample[10] rfl (by decide)
  have m := collision (asName rule) sample[16] sample[17] rfl (by decide)
  rw [tally]
  omega

-- Inverting both names is a poor editorial policy but exhibits a sharp bound.
def exchange (_ : String) (p : Option Person) : Option Person :=
  if p = some «rabbi-yonatan» then some «rabbi-yochanan-b-napacha»
  else if p = some «rabbi-yochanan-b-napacha» then some «rabbi-yonatan»
  else none

def keepFirst (ref word : String) : Option Person :=
  if ref = "Jerusalem Talmud Eruvin 8:3:4" ∧ word = "Joḥanan"
    then some «rabbi-yochanan-b-napacha»
    else exchange ref (decode word)

def byPosition : ReadName :=
  fun r => OccurrenceLookup.locate sample (position r)

set_option maxRecDepth 8192 in
set_option maxHeartbeats 1500000 in
theorem attained :
    errors (exactWord keepFirst) = 2 ∧ errors (asName exchange) = 3 := by decide

private theorem noErrors (f : ReadName) (rows : List Row)
    (ok : ∀ r ∈ rows, f r = decode r.pointed) :
    (rows.map (miss f)).sum = 0 := by
  induction rows with
  | nil => rfl
  | cons r rs ih =>
    have head : miss f r = 0 := by simp [miss, ok r (by simp)]
    have tail := ih (fun a h => ok a (by simp [h]))
    simp only [List.map_cons, List.sum_cons, head, tail, Nat.add_zero]

theorem allEighteen : errors byPosition = 0 :=
  noErrors byPosition sample OccurrenceLookup.sufficient

end Workshop.TwoColons

#print axioms Workshop.TwoColons.twoUnavoidable
#print axioms Workshop.TwoColons.threeUnavoidable
#print axioms Workshop.TwoColons.attained
#print axioms Workshop.TwoColons.allEighteen
