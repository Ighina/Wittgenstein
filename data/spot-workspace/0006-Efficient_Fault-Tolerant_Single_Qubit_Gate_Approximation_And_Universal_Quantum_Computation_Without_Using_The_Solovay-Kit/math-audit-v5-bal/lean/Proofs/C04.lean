import Mathlib

/-!
Claim C04 — solvability and non-uniqueness of Hv = w over ℝ, Method, paper line 31.

Verbatim: "Therefore, for any given w ∈ ℝ^{n−k}, the equation Hv = w has solution in ℝ^n
though it is not unique for k > 0."

Translation: H is a real (n−k) × n matrix whose rows are linearly independent over ℝ (the
conclusion of the preceding sentence, C03, which is what "Therefore" draws on). Then every
w ∈ ℝ^{n−k} has a preimage v with H v = w, and if k > 0 there are two distinct preimages.
Deviations from the paper: `k ≤ n` made explicit (H has n − k rows, l. 29–31; [n,k,d] code).
The full-row-rank premise is a hypothesis because the paper derives this sentence from it
("Therefore").
-/

namespace PaperAudit.C04

def claim : Prop :=
  ∀ (n k : ℕ), k ≤ n → ∀ (H : Matrix (Fin (n - k)) (Fin n) ℝ),
    LinearIndependent ℝ (fun i : Fin (n - k) => H i) →
    (∀ w : Fin (n - k) → ℝ, ∃ v : Fin n → ℝ, Matrix.mulVec H v = w) ∧
    (0 < k → ∀ w : Fin (n - k) → ℝ,
      ∃ v₁ v₂ : Fin n → ℝ, v₁ ≠ v₂ ∧ Matrix.mulVec H v₁ = w ∧ Matrix.mulVec H v₂ = w)

end PaperAudit.C04

-- ==== FROZEN STATEMENT ABOVE (byte-identical to Claims/C04.lean): DO NOT EDIT ====

namespace PaperAudit.C04

theorem rightInv {F : Type*} [Field F] {r n : ℕ} (H : Matrix (Fin r) (Fin n) F)
    (h : LinearIndependent F (fun i : Fin r => H i)) : ∃ B : Matrix (Fin n) (Fin r) F, H * B = 1 := by
  have hinj : Function.Injective (Matrix.vecMulLinear H) := by
    rw [← LinearMap.ker_eq_bot, LinearMap.ker_eq_bot']
    intro c hc
    have := Fintype.linearIndependent_iff.mp h c (by
      rw [← Matrix.vecMul_eq_sum]
      simpa using hc)
    funext i; exact this i
  obtain ⟨g, hg⟩ := LinearMap.exists_leftInverse_of_injective (Matrix.vecMulLinear H) (LinearMap.ker_eq_bot.mpr hinj)
  have hB : ∀ x, g x = Matrix.vecMul x (Matrix.of fun i j => g (Pi.single i 1) j) := by
    intro x
    funext j
    conv_lhs => rw [pi_eq_sum_univ x]
    simp only [map_sum, map_smul, Matrix.vecMul, dotProduct, Matrix.of_apply, Finset.sum_apply, Pi.smul_apply, smul_eq_mul]
    refine Finset.sum_congr rfl fun i _ => ?_
    have : (fun j : Fin n => if i = j then (1:F) else 0) = Pi.single i 1 := by
      ext k; simp [Pi.single_apply, eq_comm]
    rw [this]
  refine ⟨Matrix.of fun i j => g (Pi.single i 1) j, ?_⟩
  ext i j
  have := congrFun (LinearMap.congr_fun hg (Pi.single i 1)) j
  simp only [LinearMap.comp_apply, Matrix.vecMulLinear_apply, LinearMap.id_apply] at this
  rw [hB, Matrix.vecMul_vecMul] at this
  simpa [Matrix.vecMul, dotProduct, Matrix.one_apply, Pi.single_apply, eq_comm] using this

theorem proved : claim := by
  intro n k hk H hind
  obtain ⟨B, hB⟩ := rightInv H hind
  have hsol : ∀ w : Fin (n - k) → ℝ, Matrix.mulVec H (Matrix.mulVec B w) = w := by
    intro w; rw [Matrix.mulVec_mulVec, hB]; simp
  refine ⟨fun w => ⟨_, hsol w⟩, ?_⟩
  intro hk0 w
  have hrank := LinearMap.finrank_range_add_finrank_ker (Matrix.mulVecLin H)
  have hle : Module.finrank ℝ (LinearMap.range (Matrix.mulVecLin H)) ≤ n - k := by
    calc _ ≤ Module.finrank ℝ (Fin (n - k) → ℝ) := Submodule.finrank_le _
      _ = n - k := by simp
  have hker : 0 < Module.finrank ℝ (LinearMap.ker (Matrix.mulVecLin H)) := by
    simp only [Module.finrank_fin_fun] at hrank; omega
  obtain ⟨⟨v0, hv0⟩, hne'⟩ := Module.finrank_pos_iff_exists_ne_zero.mp hker
  have hne : v0 ≠ 0 := fun h => hne' (Subtype.ext h)
  refine ⟨Matrix.mulVec B w, Matrix.mulVec B w + v0, ?_, hsol w, ?_⟩
  · intro h
    apply hne
    simpa using h.symm
  · rw [Matrix.mulVec_add, hsol w]
    have : Matrix.mulVec H v0 = 0 := by simpa using (LinearMap.mem_ker.mp hv0)
    rw [this, add_zero]

end PaperAudit.C04
