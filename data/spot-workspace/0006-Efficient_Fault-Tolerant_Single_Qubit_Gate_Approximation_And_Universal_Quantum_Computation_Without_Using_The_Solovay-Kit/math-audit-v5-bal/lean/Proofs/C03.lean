import Mathlib

/-!
Claim C03 — full row rank over F_2 implies full row rank over ℝ, Method, paper line 31.

Verbatim: "Surely, H is of full row rank over F_2, the finite field of two elements; and hence it
must also be of full row rank over ℝ."

Translation: H is an r × n parity-check matrix with entries in {0,1}, stored as an integer
matrix. "Full row rank over F_2" = its rows, reduced into `ZMod 2`, are linearly independent
over `ZMod 2`; "full row rank over ℝ" = its rows, cast into ℝ, are linearly independent over ℝ.
Deviations from the paper: none (r and n arbitrary; the 0/1 entry condition is the paper's
setting, a parity-check matrix of a binary code, l. 29).
-/

namespace PaperAudit.C03

def claim : Prop :=
  ∀ (r n : ℕ) (H : Matrix (Fin r) (Fin n) ℤ),
    (∀ i j, H i j = 0 ∨ H i j = 1) →
    LinearIndependent (ZMod 2) (fun i : Fin r => fun j : Fin n => ((H i j : ℤ) : ZMod 2)) →
    LinearIndependent ℝ (fun i : Fin r => fun j : Fin n => ((H i j : ℤ) : ℝ))

end PaperAudit.C03

-- ==== FROZEN STATEMENT ABOVE (byte-identical to Claims/C03.lean): DO NOT EDIT ====

namespace PaperAudit.C03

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
  intro r n H _ hind
  obtain ⟨B, hB⟩ := rightInv (fun i : Fin r => fun j : Fin n => ((H i j : ℤ) : ZMod 2)) hind
  let B' : Matrix (Fin n) (Fin r) ℤ := B.map (fun x : ZMod 2 => (x.val : ℤ))
  have hmod : ((H * B').map (Int.castRingHom (ZMod 2))) = 1 := by
    have : (H * B').map (Int.castRingHom (ZMod 2)) = H.map (Int.castRingHom (ZMod 2)) * B := by
      rw [Matrix.map_mul]
      congr 1
      ext i j
      simp [B']
    rw [this]; exact hB
  have hdet : (H * B').det ≠ 0 := by
    intro h0
    have h3 : (Int.castRingHom (ZMod 2)) (H * B').det = 1 := by
      rw [RingHom.map_det]
      have : (Int.castRingHom (ZMod 2)).mapMatrix (H * B') = 1 := hmod
      rw [this]; simp
    rw [h0] at h3
    simp at h3
  rw [Fintype.linearIndependent_iff]
  intro c hc
  have h1 : Matrix.vecMul c (fun i j => ((H i j : ℤ) : ℝ)) = 0 := by
    exact (Matrix.vecMul_eq_sum (M := fun i j => ((H i j : ℤ) : ℝ)) c).trans hc
  have h2 : Matrix.vecMul c ((H * B').map (Int.castRingHom ℝ)) = 0 := by
    rw [Matrix.map_mul, ← Matrix.vecMul_vecMul]
    have : (H.map (Int.castRingHom ℝ)) = (fun i j => ((H i j : ℤ) : ℝ)) := rfl
    rw [this, h1]; simp
  have hd : ((H * B').map (Int.castRingHom ℝ)).det ≠ 0 := by
    rw [← RingHom.mapMatrix_apply, ← RingHom.map_det]
    simpa using hdet
  intro i
  exact congrFun (Matrix.eq_zero_of_vecMul_eq_zero hd h2) i

end PaperAudit.C03
