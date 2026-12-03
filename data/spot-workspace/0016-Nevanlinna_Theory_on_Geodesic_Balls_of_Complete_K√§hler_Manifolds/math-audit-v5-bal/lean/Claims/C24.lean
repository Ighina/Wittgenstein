import Mathlib

/-!
Claim C24 — Lemma 3.5 (Borel growth lemma, cited from [15]), §3, paper lines 501–510.

Verbatim: "Let γ be an integrable function on (0, R) with ∫_0^R γ(r) dr = ∞. Let h be a
nondecreasing function of C¹-class on (0, R). Let lim_{r→R} h(r) = ∞ and h(r0) > 0 for some
r0 ∈ (0, R). Then for any δ > 0, h'(r) ≤ h^{1+δ}(r) γ(r) holds for all r ∈ (0, R) outside a
set E_δ with ∫_{E_δ} γ(r) dr < ∞. In particular, when R = ∞, we can take γ = 1. Then for any
δ > 0, h'(r) ≤ h^{1+δ}(r) holds for all r ∈ (0, ∞) outside a set E_δ of finite Lebesgue
measure."

Translation:
* `R : EReal` with `0 < R`, so R = ∞ is allowed (the paper applies the lemma with R = R^𝒮
  ≤ ∞); the interval (0, R) is `Ioo' R := {r : ℝ | 0 < r ∧ (r : EReal) < R}`.
* "γ integrable on (0,R) with ∫_0^R γ = ∞" cannot mean Lebesgue integrable on all of (0,R);
  it is read as: integrable on (0, ρ] for every ρ < R, and `∫⁻_{(0,R)} γ⁺ = ∞`.
* "∫_{E_δ} γ < ∞" is rendered as `∫⁻_{E} ofReal (γ r) < ⊤`, i.e. ∫_E γ⁺ < ∞ (equal to the
  paper's quantity when γ ≥ 0, which the paper does not state).
* "h nondecreasing, C¹ on (0,R)" is `MonotoneOn h I ∧ ContDiffOn ℝ 1 h I`; h' is `deriv h`
  (I is open). "lim_{r→R} h(r) = ∞" for a nondecreasing h is `¬ BddAbove (h '' I)`.
* `h r ^ (1 + δ)` is `Real.rpow`; it is only evaluated with h r > 0 off the exceptional set
  in any proof, but the statement quantifies over all r ∈ I \ E as the paper does.
* The particular case (R = ∞, γ = 1, Lebesgue measure) is the second conjunct.
Deviations from the paper: the reading of "integrable"/"∫_E γ" above.
-/

namespace PaperAudit.C24

open MeasureTheory

/-- The interval (0, R) for `R ∈ (0, ∞]`. -/
def Ioo' (R : EReal) : Set ℝ := {r : ℝ | 0 < r ∧ (r : EReal) < R}

def claim : Prop :=
  (∀ (R : EReal) (γ h : ℝ → ℝ) (r0 δ : ℝ),
    0 < R →
    (∀ ρ : ℝ, (ρ : EReal) < R → IntegrableOn γ (Set.Ioc 0 ρ)) →
    (∫⁻ r in Ioo' R, ENNReal.ofReal (γ r)) = ⊤ →
    ContDiffOn ℝ 1 h (Ioo' R) → MonotoneOn h (Ioo' R) →
    ¬ BddAbove (h '' Ioo' R) →
    r0 ∈ Ioo' R → 0 < h r0 → 0 < δ →
    ∃ E ⊆ Ioo' R, (∫⁻ r in E, ENNReal.ofReal (γ r)) < ⊤ ∧
      ∀ r ∈ Ioo' R \ E, deriv h r ≤ h r ^ (1 + δ) * γ r) ∧
  (∀ (h : ℝ → ℝ) (r0 δ : ℝ),
    ContDiffOn ℝ 1 h (Set.Ioi 0) → MonotoneOn h (Set.Ioi 0) →
    ¬ BddAbove (h '' Set.Ioi 0) →
    0 < r0 → 0 < h r0 → 0 < δ →
    ∃ E ⊆ Set.Ioi (0 : ℝ), volume E < ⊤ ∧
      ∀ r ∈ Set.Ioi (0 : ℝ) \ E, deriv h r ≤ h r ^ (1 + δ))

end PaperAudit.C24
