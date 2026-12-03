import Mathlib

/-!
Claim C20 — Claim 4.4 (2-queue layout of a level component), proof of Theorem 1.4, §4.1,
paper lines 333–337.

Verbatim (construction, l. 333): "We obtain ≺_C by concatenating ≺_1, ≺_2, …, ≺_h ... we
assign each edge of C with span 1 to L_1 and each edge of C with span 2 to L_2."
Verbatim (proof, l. 335–337): "Assume for a contradiction that two edges (u, v), (u', v')
assigned to L_i nest. ... But this contradicts the planarity of the layered drawing Γ_C as
(u, v) and (u', v') are straight-line, start and end at the same layers, respectively, but
have to swap horizontal order in-between these layers."

Translation: vertices of C are placed at (x v, ℓ v) with distinct positions; ≺_C is "lower
layer first, then smaller x". `E` is the set of edges assigned to queue L_i, all of span
exactly `i ≥ 1`. Planarity of the straight-line layered drawing (Lemma 4.1) is used only as:
two edges with lower endpoints on the same layer and upper endpoints on the same layer do not
swap horizontal order (`planar`). Nesting is u ≺ u' ≺ v' ≺ v.
Deviations from the paper: planarity is encoded as the order-preservation hypothesis
(the exact consequence the paper's proof uses); the lost statement is reconstructed
from l. 333 and the proof.
-/

namespace PaperAudit.C20

/-- The order ≺_C: by layer, then left to right. -/
def prec {V : Type} (ℓ : V → ℕ) (x : V → ℝ) (u v : V) : Prop :=
  ℓ u < ℓ v ∨ (ℓ u = ℓ v ∧ x u < x v)

def claim : Prop :=
  ∀ (V : Type) (ℓ : V → ℕ) (x : V → ℝ) (E : V → V → Prop) (i : ℕ),
    1 ≤ i →
    (∀ u v, ℓ u = ℓ v → x u = x v → u = v) →
    (∀ u v, E u v → E v u) →
    (∀ u v, E u v → ℓ v = ℓ u + i ∨ ℓ u = ℓ v + i) →
    (∀ u v u' v', E u v → E u' v' → ℓ v = ℓ u + i → ℓ v' = ℓ u' + i →
        ℓ u = ℓ u' → x u < x u' → x v ≤ x v') →
    ¬ ∃ u v u' v', E u v ∧ E u' v' ∧
        prec ℓ x u u' ∧ prec ℓ x u' v' ∧ prec ℓ x v' v

end PaperAudit.C20

-- ==== FROZEN STATEMENT ABOVE (byte-identical to Claims/C20.lean): DO NOT EDIT ====

namespace PaperAudit.C20

-- Helper lemmas may go here. Finish with EXACTLY ONE of:
--   theorem proved  : claim   := by ...
--   theorem refuted : ¬ claim := by ...
-- Optional extras, reported but never a substitute for the two above:
--   theorem nonvacuous : <the hypotheses of `claim` are jointly satisfiable> := ...
--   theorem repaired   : <claim with the missing hypothesis added>          := ...

theorem proved : claim := by
  intro V ℓ x E i hi _ _ hspan hplanar ⟨u, v, u', v', h1, h2, p1, p2, p3⟩
  unfold prec at p1 p2 p3
  have l1 : ℓ u ≤ ℓ u' := by rcases p1 with h | ⟨h, _⟩ <;> omega
  have l2 : ℓ u' ≤ ℓ v' := by rcases p2 with h | ⟨h, _⟩ <;> omega
  have l3 : ℓ v' ≤ ℓ v := by rcases p3 with h | ⟨h, _⟩ <;> omega
  have o1 : ℓ v = ℓ u + i := by rcases hspan u v h1 with h | h <;> omega
  have o2 : ℓ v' = ℓ u' + i := by rcases hspan u' v' h2 with h | h <;> omega
  have e1 : ℓ u = ℓ u' := by omega
  have xu : x u < x u' := by rcases p1 with h | ⟨_, h⟩ <;> [omega; exact h]
  have xv : x v' < x v := by rcases p3 with h | ⟨_, h⟩ <;> [omega; exact h]
  have := hplanar u v u' v' h1 h2 o1 o2 e1 xu
  linarith

end PaperAudit.C20
