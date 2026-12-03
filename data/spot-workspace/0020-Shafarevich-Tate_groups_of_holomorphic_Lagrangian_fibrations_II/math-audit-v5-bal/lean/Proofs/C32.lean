import Mathlib

/-!
Claim C32 — Lemma 3.0.4, proof step, §3, paper lines 335–336.

Verbatim: "The map φ_L is a homomorphism ... Therefore φ_L(t) is an r-torsion line bundle"
(t an r-torsion element of A).

Translation: φ_L : A → A^∨ an additive group homomorphism, r·t = 0. Claim r·φ_L(t) = 0.
Deviations from the paper: abelian varieties replaced by their underlying abelian groups.
-/

namespace PaperAudit.C32

def claim : Prop :=
  ∀ (A B : Type) [AddCommGroup A] [AddCommGroup B] (f : A →+ B) (r : ℕ) (t : A),
    r • t = 0 → r • f t = 0

end PaperAudit.C32

-- ==== FROZEN STATEMENT ABOVE (byte-identical to Claims/C32.lean): DO NOT EDIT ====

namespace PaperAudit.C32

theorem proved : claim := by
  intro A B _ _ f r t h
  rw [← map_nsmul, h, map_zero]

end PaperAudit.C32
