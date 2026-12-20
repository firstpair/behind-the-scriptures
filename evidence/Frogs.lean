-- The first proof comes from First Pair's Verified Bible, Bible/Nile.lean,
-- revision 47c31b014bdcd31ff7e5e8c7efe84ee8a9f590a5, lines 37 to 40.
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

end Workshop
