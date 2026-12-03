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

-- ==== FROZEN STATEMENT ABOVE (byte-identical to Claims/C16.lean): DO NOT EDIT ====

namespace PaperAudit.C16

theorem proved : claim := by
  intro S T L N h
  refine ⟨fun n => n.val * L, ?_, ?_⟩
  · intro n
    have h1 : (n.val + 1) * L ≤ N * L := Nat.mul_le_mul_right _ n.isLt
    nlinarith [Nat.mul_comm L N]
  · have key : ∀ n m : Fin N, n < m → Disjoint (Finset.Ico (n.val * L) (n.val * L + L))
        (Finset.Ico (m.val * L) (m.val * L + L)) := by
      intro n m hnm
      rw [Finset.disjoint_left]
      intro a ha hb
      simp only [Finset.mem_Ico] at ha hb
      have : (n.val + 1) * L ≤ m.val * L := Nat.mul_le_mul_right _ hnm
      nlinarith
    intro n m hne
    rcases lt_or_gt_of_ne hne with h | h
    · exact key n m h
    · exact (key m n h).symm

end PaperAudit.C16
