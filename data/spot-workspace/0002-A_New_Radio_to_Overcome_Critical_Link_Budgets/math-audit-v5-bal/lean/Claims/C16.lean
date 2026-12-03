import Mathlib

/-!
Claim C16 — §IV.A.2.a, paper line 138.

Verbatim: "If ST ≥ LN, a single D/A-converter can serve all antennas."

Translation: One converter serves the antennas one after the other: it suffices that N pairwise disjoint windows of L consecutive samples fit in the ST samples of a symbol period.
Deviations from the paper: S, T as natural numbers (the example of §V has non-integer T but integer S·T is the sample count).
-/

open scoped Matrix

namespace PaperAudit.C16


def claim : Prop :=
  ∀ (S T L N : ℕ), L * N ≤ S * T →
    ∃ start : Fin N → ℕ, (∀ n, start n + L ≤ S * T) ∧
      ∀ n m, n ≠ m → Disjoint (Finset.Ico (start n) (start n + L)) (Finset.Ico (start m) (start m + L))

end PaperAudit.C16
