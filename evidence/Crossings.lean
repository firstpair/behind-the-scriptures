import Citations

/-! An experiment for Behind the Scriptures, written after the release.
A pair consists of two Hebrew quotations on opposite sides of an English
index. Keep the very same Talmud theorem in both quotations and in a
Bible argument at every address of each quotation. -/
namespace Crossings
open Bible.Canon Bible.Register Bible.Citations

def witnesses (c : Citation) (k : Lean.Name) : List Reading :=
  (arguments c.first).filter fun a =>
    decide (k ∈ a.imports) && c.further.all fun r =>
      (arguments r).any fun b => decide (b.name = a.name ∧ k ∈ b.imports)

def carries (c : Citation) (k : Lean.Name) : Bool :=
  decide (k ∈ c.text.imports) && !(witnesses c k).isEmpty

/-- A single reading on this side of the pair uses k throughout the passage.
The opposite side may use a different reading. -/
def Supported (c : Citation) (k : Lean.Name) : Prop :=
  c.text.sourceWords = c.text.words ∧ c.text.checks ∧ k ∈ c.text.imports ∧
  ∃ name, ∀ r ∈ c.refs, ∃ a ∈ arguments r, a.name = name ∧ k ∈ a.imports ∧ a.claim

theorem carries_iff (c : Citation) (k : Lean.Name) :
    carries c k = true ↔ Supported c k := by
  simp only [carries, Bool.and_eq_true, decide_eq_true_eq, Bool.not_eq_true',
    List.isEmpty_eq_false_iff]
  constructor
  · rintro ⟨used, someReading⟩
    obtain ⟨a, member⟩ := List.exists_mem_of_ne_nil _ someReading
    simp only [witnesses, List.mem_filter, Bool.and_eq_true, decide_eq_true_eq,
      List.all_eq_true, List.any_eq_true] at member
    obtain ⟨first, hit, rest⟩ := member
    refine ⟨c.text.agreement.1, c.text.agreement.2, used, a.name, ?_⟩
    intro r hr
    rcases List.mem_cons.mp hr with rfl | later
    · exact ⟨a, first, rfl, hit, a.proof⟩
    obtain ⟨b, h, same, use⟩ := rest r later
    exact ⟨b, h, same, use, b.proof⟩
  · rintro ⟨_, _, used, name, every⟩
    obtain ⟨a, first, same, hit, _⟩ := every c.first List.mem_cons_self
    refine ⟨used, List.ne_nil_of_mem (a := a) ?_⟩
    simp only [witnesses, List.mem_filter, Bool.and_eq_true, decide_eq_true_eq,
      List.all_eq_true, List.any_eq_true]
    refine ⟨first, hit, ?_⟩
    intro r hr
    obtain ⟨b, h, eq, use, _⟩ := every r (List.mem_cons_of_mem _ hr)
    exact ⟨b, h, eq.trans same.symm, use⟩

def crossings (index : Ref → Bool) (sources : List Citation) :=
  let inside := sources.filter fun c => c.refs.all index
  let outside := sources.filter fun c => c.refs.all fun r => !(index r)
  inside.flatMap fun a =>
    (a.text.imports.filter (carries a)).flatMap fun k =>
      (outside.filter fun b => carries b k).map fun b => (a, b, k)

theorem crossings_iff (index : Ref → Bool) (sources : List Citation)
    (a b : Citation) (k : Lean.Name) :
    (a, b, k) ∈ crossings index sources ↔
      a ∈ sources ∧ (∀ r ∈ a.refs, index r = true) ∧
      b ∈ sources ∧ (∀ r ∈ b.refs, index r = false) ∧
      Supported a k ∧ Supported b k := by
  simp only [crossings, List.mem_flatMap, List.mem_filter, List.mem_map,
    Prod.mk.injEq, List.all_eq_true, Bool.not_eq_true', carries_iff]
  constructor
  · rintro ⟨_, ⟨ha, ia⟩, _, ⟨_, sa⟩, _, ⟨⟨hb, ib⟩, sb⟩, rfl, rfl, rfl⟩
    exact ⟨ha, ia, hb, ib, sa, sb⟩
  · rintro ⟨ha, ia, hb, ib, sa, sb⟩
    exact ⟨a, ⟨ha, ia⟩, k, ⟨sa.2.2.1, sa⟩, b, ⟨⟨hb, ib⟩, sb⟩, rfl, rfl, rfl⟩

def water (r : Ref) := (lookup library r).any fun line => !line.waters.isEmpty
def episode (r : Ref) := episodes.any fun story => decide (r ∈ story)

def report (label : String) (index : Ref → Bool) : IO Unit := do
  let stream ← IO.getStdout
  for (a, b, k) in crossings index directory do
    let names := fun c => String.intercalate " "
      (((witnesses c k).map fun item => item.name.toString).mergeSort)
    stream.putStrLn (String.intercalate "\t" [label, a.text.name.toString,
      b.text.name.toString, k.toString, names a, names b])

end Crossings

def main : IO Unit := do
  Crossings.report "water" Crossings.water
  Crossings.report "episode" Crossings.episode
