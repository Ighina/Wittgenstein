import Mathlib

/-!
Claim C01 — Eq. (1), §III.A, paper lines 36–43.

Verbatim: "The N × N space-time transmit matrix T_b^BF has rank one.  (T_b^BF = φ x_b, φ ∈ ℂ^{N×1}, x_b ∈ ℂ^{1×N})"

Translation: φ x_b is `Matrix.vecMulVec φ x` (outer product).
Deviations from the paper: `φ ≠ 0`, `x ≠ 0` are implicit in the paper (otherwise the rank is 0).
-/

open scoped Matrix

namespace PaperAudit.C01


def claim : Prop :=
  ∀ (N : ℕ) (φ x : Fin N → ℂ), φ ≠ 0 → x ≠ 0 → (Matrix.vecMulVec φ x).rank = 1

end PaperAudit.C01

-- ==== FROZEN STATEMENT ABOVE (byte-identical to Claims/C01.lean): DO NOT EDIT ====

namespace PaperAudit.C01

-- Helper lemmas may go here. Finish with EXACTLY ONE of:
--   theorem proved  : claim   := by ...
--   theorem refuted : ¬ claim := by ...
-- Optional extras, reported but never a substitute for the two above:
--   theorem nonvacuous : <the hypotheses of `claim` are jointly satisfiable> := ...
--   theorem repaired   : <claim with the missing hypothesis added>          := ...


theorem proved : claim := by
  intro N φ x hφ hx
  apply le_antisymm (Matrix.rank_vecMulVec_le φ x)
  obtain ⟨i, hi⟩ := Function.ne_iff.mp hφ
  obtain ⟨j, hj⟩ := Function.ne_iff.mp hx
  by_contra hlt
  push_neg at hlt
  have h0 : (Matrix.vecMulVec φ x).rank = 0 := by omega
  rw [Matrix.rank, Submodule.finrank_eq_zero] at h0
  have hm : (Matrix.vecMulVec φ x).mulVecLin (Pi.single j 1) ∈
      LinearMap.range (Matrix.vecMulVec φ x).mulVecLin := LinearMap.mem_range_self _ _
  rw [h0] at hm
  have hm' : (Matrix.vecMulVec φ x).mulVec (Pi.single j 1) = 0 := by simpa using hm
  have := congr_fun hm' i
  simp [Matrix.mulVec, Matrix.vecMulVec, dotProduct, Pi.single_apply] at this
  tauto

end PaperAudit.C01
