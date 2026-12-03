import Mathlib

/-!
Claim C32 — proof of Proposition 4.7, exponential series, §4.3, paper line 506.

Verbatim: "= \sum_{n=0}^\infty |D|\left( \frac{|D|}{|A|} \right)^n \cdot e^{-rt} \frac{(rt)^n}{n!} = |D| \exp\left( -rt \left( 1 - \frac{|D|}{|A|} \right) \right)."

Translation: vD = |D| > 0, vA = |A| > 0, r > 0, t > 0; the series identity as `HasSum`.
Deviations from the paper: none (the paper's context |A| ≥ 2^d|D| is not needed and is omitted,
which only strengthens the statement).
-/

namespace PaperAudit.C32

def claim : Prop :=
  ∀ (r t vD vA : ℝ), 0 < r → 0 < t → 0 < vD → 0 < vA →
    HasSum (fun n : ℕ => vD * (vD / vA) ^ n * (Real.exp (-(r * t)) * (r * t) ^ n /
        (n.factorial : ℝ)))
      (vD * Real.exp (-(r * t) * (1 - vD / vA)))

end PaperAudit.C32

-- ==== FROZEN STATEMENT ABOVE (byte-identical to Claims/C32.lean): DO NOT EDIT ====

namespace PaperAudit.C32

theorem proved : claim := by
  intro r t vD vA hr ht hvD hvA
  have h := (NormedSpace.expSeries_div_hasSum_exp (r * t * (vD / vA))).mul_left (vD * Real.exp (-(r * t)))
  rw [← Real.exp_eq_exp_ℝ] at h
  convert h using 1
  · funext n
    rw [mul_pow (r * t) (vD / vA) n]
    ring
  · rw [mul_assoc, ← Real.exp_add]
    congr 2
    ring

end PaperAudit.C32
