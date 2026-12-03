import Mathlib

/-!
Claim C02 — Eq. (2), §II, paper lines 31–34.

Verbatim: "If the link budget is critical, SNR is low, that means SNR ≪ 1. In that case, the
logarithm in (1) is well approximated by a linear function. We have R ≈ SNR / ln 2"

Translation: R = log₂(1 + SNR) (eq. 1) is rendered `Real.logb 2 (1 + snr)`. "≈ for SNR ≪ 1"
is read as asymptotic equivalence as SNR → 0⁺: the ratio log₂(1+SNR) / (SNR / ln 2) tends to 1
along `𝓝[>] 0`.
Deviations from the paper: "≈" made precise as a limit of the ratio (assumptions.md I2).
-/

namespace PaperAudit.C02

def claim : Prop :=
  Filter.Tendsto (fun snr : ℝ => Real.logb 2 (1 + snr) / (snr / Real.log 2))
    (nhdsWithin 0 (Set.Ioi 0)) (nhds 1)

end PaperAudit.C02
