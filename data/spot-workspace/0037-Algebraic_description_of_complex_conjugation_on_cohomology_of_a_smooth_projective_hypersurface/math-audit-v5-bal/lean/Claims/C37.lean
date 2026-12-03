import Mathlib

/-!
Claim C37 — Corollary 2.7 (n even), §2.5, paper lines 521–530 (coordinate model).

Verbatim: "wⱼᵢ = (yⁱfⱼᵢ + yⁿ⁻¹⁻ⁱf̃ⱼᵢ) / 2 ... Then we have
(φC⁻¹ ◦ P)(Hⁿ⁻¹_{prim}(X, ℝ)) = ∑_{j ∈ I₀ ⊔···⊔ I_{(n−2)/2}} ( ℝ·[wⱼ] + ℝ·[√−1 wⱼ] )"

Translation: μ = 2g. Identify H_0 with ℂ^{2g} (`Fin (2*g) → ℂ`) through a basis of
H^{n−1}_prim(X,ℝ); then complex conjugation 1 ⊗ c is componentwise `star` and
P(H^{n−1}_prim(X,ℝ)) is the real subspace {x | star x = x}. Apply the ℂ-linear isomorphism φ_C to
both sides: with v j = φ_C([U_j]) for the g basis elements U_j of (2.6) (all weights i ≤ m),
Theorem 2.3 gives φ_C([y^{n−1−i} f̃_j]) = star (v j), so φ_C([w_j]) = (v j + star (v j))/2 and
φ_C([√−1 w_j]) = √−1 · φ_C([w_j]). The vectors v j together with star (v j) form a basis of H_0
(the U_j are a basis of ⊕_{i≤m} H_0^{n−1−i,i}, their conjugates of the complementary half);
this is the hypothesis `LinearIndependent`. Claim: the ℝ-span of all w j and √−1 • w j equals the
set of star-fixed vectors.
Version 2: revised after the statement audit (v1 asserted only that √−1·w_j is real).
Deviations from the paper: coordinate model of H_0; the theorem-2.3 identification of the
conjugate is built into the definition of w.
-/

namespace PaperAudit.C37

def claim : Prop :=
  ∀ (g : ℕ) (v : Fin g → (Fin (2 * g) → ℂ)),
    LinearIndependent ℂ (Sum.elim v (fun j => star (v j))) →
    let w : Fin g → (Fin (2 * g) → ℂ) := fun j => (1 / 2 : ℂ) • (v j + star (v j))
    ((Submodule.span ℝ (Set.range w ∪ Set.range (fun j => Complex.I • w j)) :
        Submodule ℝ (Fin (2 * g) → ℂ)) : Set (Fin (2 * g) → ℂ)) = {x | star x = x}

end PaperAudit.C37
