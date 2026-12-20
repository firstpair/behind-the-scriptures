import Editions.he.BGen
import Editions.he.BEst
import Editions.he.BEzk
import VerifiedTalmud.BoilingWatersOfTheFlood
import VerifiedTalmud.DryLandAndTheBoilingFlood
import VerifiedTalmud.WhatIsSoldWithAShip

/-! Three local comparisons for Behind the Scriptures. Use the Hebrew words
in the edition and the actual lists of words in the earlier Verified Talmud.
All offsets start at zero. The test makes no changes to the quotation index. -/
namespace OneLetter
open Bible.Editions

def wordsAt (p : Page) (v : Nat) : List String :=
  (((p[v]?).join).map Line.words).getD []

def wrath := (wordsAt he.BEst.chapter7 9).drop 8
def water := (wordsAt he.BGen.chapter8 0).drop 18
def zevachim := (Talmud.DryLandAndTheBoilingFlood.paragraph4.drop 14).take 2
def rosh := (Talmud.BoilingWatersOfTheFlood.paragraph4.drop 19).take 2
def cedar := ((wordsAt he.BEzk.chapter27 4).drop 7).take 5
def sale := (Talmud.WhatIsSoldWithAShip.paragraph4.drop 9).take 5

/-- Try every gap in a single Hebrew word, including before and after it.
A gap numbered n follows the first n letters in reading order. -/
def insertions (shorter longer : String) : List Nat :=
  let cs := shorter.toList
  (List.range (cs.length + 1)).filter fun i =>
    decide (cs.take i ++ ['ו'] ++ cs.drop i = longer.toList)

theorem water_and_wrath :
    water = ["וישכו", "המים"] ∧
    rosh = water ∧ water.length < 3 ∧
    zevachim = ["וישוכו", "המים"] ∧ zevachim ≠ water ∧
    zevachim.drop 1 = water.drop 1 ∧
    insertions (water.headD "") (zevachim.headD "") = [3] ∧
    wrath = ["וחמת", "המלך", "שככה"] ∧
    Talmud.BoilingWatersOfTheFlood.paragraph4.drop 26 = wrath ∧
    Talmud.DryLandAndTheBoilingFlood.paragraph4.drop 21 = wrath := by
  decide +kernel

theorem the_mast :
    cedar.take 4 = ["ארז", "מלבנון", "לקחו", "לעשות"] ∧
    sale.take 4 = cedar.take 4 ∧ sale ≠ cedar ∧
    cedar.drop 4 = ["תרן"] ∧ sale.drop 4 = ["תורן"] ∧
    insertions (cedar.getLast?.getD "") (sale.getLast?.getD "") = [1] := by
  decide +kernel

end OneLetter
