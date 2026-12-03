import Mathlib

/-!
Claim C20 — proof of Theorem 2.1, series lower bound, §4.1, paper lines 363–372.

Verbatim: "\geq e^{-rt} (\alpha-\varepsilon)^{-N+1} \left( e^{rt(\alpha-\varepsilon)} - \sum_{n=0}^{N-1} \frac{(rt)^n}{n!} (\alpha-\varepsilon)^n \right) \int_D \mathbb{P}_x \left(\bigcap_{k=1}^{N-1} \{S_k \in D\}\right) dx."

Translation: with β = α - ε > 0 and c₀ = ∫_D P_x(S_1..S_{N-1} ∈ D) dx ≥ 0, the second inequality
of the display: Σ_{n ≥ N} e^{-rt}(rt)^n/n! · c₀ β^{n-N+1} ≥ e^{-rt} β^{-N+1}
(e^{rtβ} - Σ_{n<N} (rt)^n/n! β^n) c₀. (The x-integral of P_x(…)·β^{n-N+1} is c₀ β^{n-N+1}.)
Summability of the left side is asserted too.
Deviations from the paper: none (β = α - ε > 0 since ε < α, l. 273).
-/

namespace PaperAudit.C20

noncomputable def term (r t β c₀ : ℝ) (N n : ℕ) : ℝ :=
  if N ≤ n then Real.exp (-(r * t)) * (r * t) ^ n / (n.factorial : ℝ) * (c₀ * β ^ (n - N + 1))
  else 0

def claim : Prop :=
  ∀ (r t β c₀ : ℝ) (N : ℕ), 0 < r → 0 < t → 0 < β → 0 ≤ c₀ →
    Summable (term r t β c₀ N) ∧
      Real.exp (-(r * t)) * β ^ (-(N : ℤ) + 1) *
          (Real.exp (r * t * β) -
            ∑ n ∈ Finset.range N, (r * t) ^ n / (n.factorial : ℝ) * β ^ n) * c₀
        ≤ ∑' n : ℕ, term r t β c₀ N n

end PaperAudit.C20

-- ==== FROZEN STATEMENT ABOVE (byte-identical to Claims/C20.lean): DO NOT EDIT ====

namespace PaperAudit.C20

-- Helper lemmas may go here. Finish with EXACTLY ONE of:
--   theorem proved  : claim   := by ...
--   theorem refuted : ¬ claim := by ...
-- Optional extras, reported but never a substitute for the two above:
--   theorem nonvacuous : <the hypotheses of `claim` are jointly satisfiable> := ...
--   theorem repaired   : <claim with the missing hypothesis added>          := ...


lemma tail_hasSum (x : ℝ) (N : ℕ) :
    HasSum (fun n : ℕ => if N ≤ n then x ^ n / (n.factorial : ℝ) else 0)
      (Real.exp x - ∑ n ∈ Finset.range N, x ^ n / (n.factorial : ℝ)) := by
  have hf : HasSum (fun n : ℕ => x ^ n / (n.factorial : ℝ)) (Real.exp x) := by
    rw [Real.exp_eq_exp_ℝ]; exact NormedSpace.expSeries_div_hasSum_exp x
  have hh : HasSum (fun n : ℕ => if N ≤ n then 0 else x ^ n / (n.factorial : ℝ))
      (∑ n ∈ Finset.range N, x ^ n / (n.factorial : ℝ)) := by
    have : HasSum (fun n : ℕ => if N ≤ n then 0 else x ^ n / (n.factorial : ℝ))
        (∑ n ∈ Finset.range N, (if N ≤ n then 0 else x ^ n / (n.factorial : ℝ))) :=
      hasSum_sum_of_ne_finset_zero (by intro n hn; simp at hn; simp [hn])
    convert this using 1
    apply Finset.sum_congr rfl
    intro n hn; simp at hn; simp [hn]
  convert hf.sub hh using 1
  funext n
  by_cases h : N ≤ n <;> simp [h]

lemma zpow_aux (β : ℝ) (hβ : 0 < β) (N n : ℕ) (h : N ≤ n) :
    β ^ (n - N + 1) = β ^ n * β ^ (-(N : ℤ) + 1) := by
  rw [← zpow_natCast, ← zpow_natCast β n, ← zpow_add₀ hβ.ne']
  congr 1; omega

theorem proved : claim := by
  intro r t β c₀ N hr ht hβ hc
  have hg := tail_hasSum (r * t * β) N
  set K : ℝ := Real.exp (-(r * t)) * β ^ (-(N : ℤ) + 1) * c₀ with hK
  have heq : term r t β c₀ N = fun n => K * (if N ≤ n then (r * t * β) ^ n / (n.factorial : ℝ) else 0) := by
    funext n
    unfold term
    by_cases h : N ≤ n
    · simp only [h, ite_true, zpow_aux β hβ N n h, hK, mul_pow]; ring
    · simp [h]
  have hs := hg.mul_left K
  rw [heq]
  refine ⟨hs.summable, ?_⟩
  rw [hs.tsum_eq, hK]
  apply le_of_eq
  have : ∑ n ∈ Finset.range N, (r * t) ^ n / (n.factorial : ℝ) * β ^ n
      = ∑ n ∈ Finset.range N, (r * t * β) ^ n / (n.factorial : ℝ) := by
    apply Finset.sum_congr rfl; intro n _; rw [mul_pow]; ring
  rw [this]; ring

end PaperAudit.C20
