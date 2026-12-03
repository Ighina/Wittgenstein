import Mathlib

/-!
Claim C49 — derivation of the defect relation (Theorem III) from Theorem 4.2, §4, l. 759,
with the defect (3) (l. 150–152) and Theorem III (l. 158–175).

Verbatim: "Theorem 4.2 derives a defect relation, i.e., Theorem III in Introduction."
Theorem III: "If f satisfies limsup_{r→R} (C r² ‖S‖_{r,inf}^{-1} + log(γ(r)‖S‖_{r,sup}))
/ T_{f,ω}(r) = 0 … then we have the defect relation Σ_{j=1}^q δ̄_f(a_j) ≤ 2 − 2g", where
δ̄_f(a) = 1 − limsup_{r→R} N̄_f(r,a)/T_{f,ω}(r).

Translation: the step is the passage from the second-main-theorem inequality to the defect
relation. Abstractly:
* `G` is the filter "r → R" (`nhdsWithin R (Iio R)` in the paper), `F ≤ G` the same filter
  restricted to the complement of the exceptional set E_δ (non-trivial because ∫_{E_δ}γ < ∞
  while ∫_0^R γ = ∞); the paper takes δ̄ as a limsup along `G`.
* `T = T_{f,ω}`, `N j = N̄_f(·, a_j)`, positive T eventually.
* Theorem 4.2 together with the growth hypothesis is packaged as
  `(q − 2 + 2g) T ≤ Σ N_j + ε T` eventually along F, with `ε → 0` along F (ε T is the
  O(·)-term; dividing it by T tends to 0 by the hypothesis of Theorem III and log T / T → 0).
* The ratios `N_j / T` are eventually in `[0, M]` along G (0 ≤ N̄, and N̄ ≤ T + O(1) by
  the First Main Theorem); this makes the limsups finite reals, as the paper's
  "0 ≤ δ̄ ≤ 1" (l. 154) presupposes.
Deviations from the paper: the packaging of O(·) as ε T; the boundedness hypothesis.
-/

namespace PaperAudit.C49

open Filter

def claim : Prop :=
  ∀ (q g : ℕ) (F G : Filter ℝ) (T ε : ℝ → ℝ) (N : Fin q → ℝ → ℝ),
    F.NeBot → F ≤ G →
    (∀ j, ∃ M : ℝ, ∀ᶠ r in G, 0 ≤ N j r / T r ∧ N j r / T r ≤ M) →
    (∀ᶠ r in F, 0 < T r) →
    Tendsto ε F (nhds 0) →
    (∀ᶠ r in F, ((q : ℝ) - 2 + 2 * g) * T r ≤ (∑ j, N j r) + ε r * T r) →
    (∑ j, (1 - limsup (fun r => N j r / T r) G)) ≤ 2 - 2 * (g : ℝ)

end PaperAudit.C49
