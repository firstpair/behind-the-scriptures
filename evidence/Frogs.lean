-- The first proof and twoDreams come from First Pair's Verified Bible,
-- Bible/Nile.lean at 47c31b014bdcd31ff7e5e8c7efe84ee8a9f590a5,
-- lines 37 to 40 and 6 to 8, respectively.
-- The second proof is a separate experiment for this book.
namespace Workshop

theorem frogs (houses people channel : Bool) (hh : houses = false)
    (hp : people = false) (hc : channel = true) :
    (houses || people) = false ∧ (houses || people || channel) = true := by
  simp [hh, hp, hc]

theorem frogsByCases (houses people channel : Bool) (hh : houses = false)
    (hp : people = false) (hc : channel = true) :
    (houses || people) = false ∧ (houses || people || channel) = true := by
  cases hh
  cases hp
  cases hc
  exact ⟨rfl, rfl⟩

#print axioms frogs
#print axioms frogsByCases
#print axioms funext

-- In our extension, a reader can see the two answers but not the three switches.
def windows (houses people channel : Bool) : Bool × Bool :=
  (houses || people, houses || people || channel)

theorem sameReading (houses people : Bool) :
    windows houses people true = windows houses people false ↔
    (houses || people) = true := by
  cases houses <;> cases people <;> decide

theorem relief (houses people channel : Bool) :
    windows houses people channel = (false, true) ↔
    houses = false ∧ people = false ∧ channel = true := by
  cases houses <;> cases people <;> cases channel <;> decide

theorem twoDreams (good lean : Nat) (hg : good = 7) (hl : lean = 7) :
    good + lean = 14 ∧ good + lean < 2 * (good + lean) := by
  omega

end Workshop
