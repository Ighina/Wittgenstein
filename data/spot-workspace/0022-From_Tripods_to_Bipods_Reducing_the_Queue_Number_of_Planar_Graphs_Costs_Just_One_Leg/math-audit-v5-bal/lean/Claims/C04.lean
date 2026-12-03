import Mathlib

/-!
Claim C04 — proof of Lemma 3.3, uniqueness of the joining edge, §3.2, paper line 165.

Verbatim: "Choose first i and then j maximally, such that (ui, vj) ∈ E ... By the maximal
choice of i and j, it follows that (ui, vj) is the only edge connecting a vertex u ∈ P'1 and
a vertex v ∈ P'2, thus acyclicity is obtained."

Translation: vertices of P1 / P2 are identified with their layer indices `a ∈ [su, tu]`,
`b ∈ [sv, tv]`; `R a b` means (u_a, v_b) ∈ E. "i maximal" = every R-pair has first coordinate
≤ i; "then j maximal" = every R-pair with first coordinate i has second coordinate ≤ j.
P'1 = indices a ≥ i, P'2 = indices b ≥ j.
Deviations from the paper: none.
-/

namespace PaperAudit.C04

def claim : Prop :=
  ∀ (R : ℕ → ℕ → Prop) (su tu sv tv i j : ℕ),
    (su ≤ i ∧ i ≤ tu ∧ sv ≤ j ∧ j ≤ tv ∧ R i j) →
    (∀ a b, su ≤ a → a ≤ tu → sv ≤ b → b ≤ tv → R a b → a ≤ i) →
    (∀ b, sv ≤ b → b ≤ tv → R i b → b ≤ j) →
    ∀ a b, i ≤ a → a ≤ tu → j ≤ b → b ≤ tv → R a b → a = i ∧ b = j

end PaperAudit.C04
