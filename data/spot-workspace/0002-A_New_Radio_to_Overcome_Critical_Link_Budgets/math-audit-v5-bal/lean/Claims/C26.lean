import Mathlib

/-!
Claim C26 — §VI.C, paper line 268 (version 2, after statement audit S3).

Verbatim: "For critical link-budget, however, a loss in data rate and a loss in beamforming gain are equivalent due to (10)."

Translation: with the exact rate R(s) = log₂(1 + s) of (9), a K-fold loss of SNR
(beamforming gain) costs at least a K-fold loss of rate, R(s)/K ≤ R(s/K), and the two
agree up to a second-order error s²/(2 ln 2), which is negligible in the critical
regime s ≪ 1 the paper assumes.
Deviations from the paper: "equivalent for SNR ≪ 1" rendered as an explicit
second-order error bound valid for all s ≥ 0; K ≥ 1 (number of users).
-/

open scoped Matrix

namespace PaperAudit.C26

def claim : Prop :=
  ∀ (K : ℕ) (s : ℝ), 1 ≤ K → 0 ≤ s →
    Real.logb 2 (1 + s) / K ≤ Real.logb 2 (1 + s / K) ∧
    Real.logb 2 (1 + s / K) - Real.logb 2 (1 + s) / K ≤ s ^ 2 / (2 * Real.log 2)

end PaperAudit.C26
