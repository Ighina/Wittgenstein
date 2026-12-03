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

-- ==== FROZEN STATEMENT ABOVE (byte-identical to Claims/C37.lean): DO NOT EDIT ====

namespace PaperAudit.C37

theorem refuted : ¬ claim := by
  intro h
  have hli : LinearIndependent ℂ (Sum.elim (fun _ : Fin 1 => (![1, Complex.I] : Fin 2 → ℂ))
      (fun j => star ((fun _ : Fin 1 => (![1, Complex.I] : Fin 2 → ℂ)) j))) := by
    rw [Fintype.linearIndependent_iff]
    intro c hc
    simp only [Fintype.sum_sum_type, Fin.sum_univ_one] at hc
    have h0 := congrFun hc 0
    have h1 := congrFun hc 1
    simp [Pi.star_apply] at h0 h1
    have hI : Complex.I ≠ 0 := Complex.I_ne_zero
    have e1 : c (Sum.inl 0) = c (Sum.inr 0) := by
      have : Complex.I * (c (Sum.inl 0) - c (Sum.inr 0)) = 0 := by linear_combination h1
      rcases mul_eq_zero.mp this with h | h
      · exact absurd h hI
      · exact sub_eq_zero.mp h
    have e2 : c (Sum.inl 0) = 0 := by
      have : c (Sum.inl 0) + c (Sum.inl 0) = 0 := by rw [e1] at h0 ⊢; linear_combination h0
      linear_combination this / 2
    have e3 : c (Sum.inr 0) = 0 := by rw [← e1]; exact e2
    intro i
    rcases i with i | i
    · rw [Subsingleton.elim i 0]; exact e2
    · rw [Subsingleton.elim i 0]; exact e3
  have key := h 1 (fun _ => ![1, Complex.I]) hli
  simp only at key
  have hmem : (Complex.I • ((1/2 : ℂ) • ((![1, Complex.I] : Fin 2 → ℂ) + star (![1, Complex.I] : Fin 2 → ℂ))))
      ∈ ((Submodule.span ℝ (Set.range (fun j : Fin 1 => (1/2 : ℂ) • ((![1, Complex.I] : Fin 2 → ℂ) + star (![1, Complex.I] : Fin 2 → ℂ))) ∪ Set.range (fun j : Fin 1 => Complex.I • ((1/2 : ℂ) • ((![1, Complex.I] : Fin 2 → ℂ) + star (![1, Complex.I] : Fin 2 → ℂ))))) : Submodule ℝ (Fin (2 * 1) → ℂ)) : Set (Fin (2 * 1) → ℂ)) :=
    Submodule.subset_span (Or.inr ⟨0, rfl⟩)
  rw [key] at hmem
  have h0 := congrFun hmem 0
  simp [Pi.star_apply] at h0
  have hs : Matrix.vecHead (star (![1, Complex.I] : Fin 2 → ℂ)) = 1 := by
    simp [Matrix.vecHead, Pi.star_apply]
  rw [hs] at h0
  norm_num at h0
  exact Complex.I_ne_zero (by linear_combination (-1/2 : ℂ) * h0)

end PaperAudit.C37
