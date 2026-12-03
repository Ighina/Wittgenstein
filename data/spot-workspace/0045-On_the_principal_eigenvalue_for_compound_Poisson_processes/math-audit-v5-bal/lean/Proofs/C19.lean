import Mathlib

/-!
Claim C19 — proof of Theorem 2.1, limsup bound, §4.1, paper lines 299–308.

Verbatim: "\limsup_{t \to \infty} \frac{\log Q_D^X(t)}{t} \leq -r(1 - \alpha) + r \varepsilon."

Translation: Q = Q_D^X is an arbitrary positive function satisfying the bound just derived
(l. 295): Q(t) ≤ |D| (Σ_{n<N} e^{-rt}(rt)^n/n! + β^{-N+1} e^{rt(β-1)}), β = α + ε > 0, V = |D| > 0.
Note -r(1-α) + rε = -r(1-β). "limsup f ≤ L" is rendered as: for every δ > 0, eventually
f(t) ≤ L + δ (Mathlib's real `Filter.limsup` is a junk value when f is unbounded below).
Deviations from the paper: `0 < Q t` (Q_D^X(t) > 0 for open nonempty D, implicit in taking log).
-/

namespace PaperAudit.C19

open Filter

def claim : Prop :=
  ∀ (Q : ℝ → ℝ) (r β V : ℝ) (N : ℕ), 0 < r → 0 < β → 0 < V →
    (∀ t > 0, 0 < Q t) →
    (∀ t > 0, Q t ≤ V * ((∑ n ∈ Finset.range N,
        Real.exp (-(r * t)) * (r * t) ^ n / (n.factorial : ℝ)) +
        β ^ (-(N : ℤ) + 1) * Real.exp (r * t * (β - 1)))) →
    ∀ δ > 0, ∀ᶠ t in atTop, Real.log (Q t) / t ≤ -r * (1 - β) + δ

end PaperAudit.C19

-- ==== FROZEN STATEMENT ABOVE (byte-identical to Claims/C19.lean): DO NOT EDIT ====

namespace PaperAudit.C19

open Filter

-- Helper lemmas may go here. Finish with EXACTLY ONE of:
--   theorem proved  : claim   := by ...
--   theorem refuted : ¬ claim := by ...
-- Optional extras, reported but never a substitute for the two above:
--   theorem nonvacuous : <the hypotheses of `claim` are jointly satisfiable> := ...
--   theorem repaired   : <claim with the missing hypothesis added>          := ...


lemma term_tendsto (r β δ : ℝ) (hr : 0 < r) (hβ : 0 < β) (hδ : 0 < δ) (n : ℕ) :
    Tendsto (fun t : ℝ => Real.exp (-(r * t)) * (r * t) ^ n / (n.factorial : ℝ) *
      Real.exp (-(r * (β - 1) + δ) * t)) atTop (nhds 0) := by
  set b : ℝ := r * β + δ with hb
  have hbpos : 0 < b := by positivity
  have h1 : Tendsto (fun t : ℝ => (b * t) ^ n * Real.exp (-(b * t))) atTop (nhds 0) :=
    (Real.tendsto_pow_mul_exp_neg_atTop_nhds_zero n).comp (tendsto_id.const_mul_atTop hbpos)
  have h2 := h1.const_mul (r ^ n / (n.factorial : ℝ) / b ^ n)
  rw [mul_zero] at h2
  refine h2.congr (fun t => ?_)
  have e : Real.exp (-(r * t)) * Real.exp (-(r * (β - 1) + δ) * t) = Real.exp (-(b * t)) := by
    rw [← Real.exp_add]; congr 1; rw [hb]; ring
  have : Real.exp (-(r * t)) * (r * t) ^ n / (n.factorial : ℝ) *
      Real.exp (-(r * (β - 1) + δ) * t) =
      (r * t) ^ n / (n.factorial : ℝ) * (Real.exp (-(r * t)) * Real.exp (-(r * (β - 1) + δ) * t)) := by
    ring
  rw [this, e]
  have hbn : b ^ n ≠ 0 := by positivity
  field_simp
  rw [mul_pow]; ring

theorem proved : claim := by
  intro Q r β V N hr hβ hV hQ hbound δ hδ
  set c : ℝ := r * (β - 1) with hc
  set B : ℝ := β ^ (-(N : ℤ) + 1) with hB
  have hBpos : 0 < B := by positivity
  have hS : Tendsto (fun t : ℝ => V * ((∑ n ∈ Finset.range N,
        Real.exp (-(r * t)) * (r * t) ^ n / (n.factorial : ℝ)) * Real.exp (-(c + δ) * t)) +
        V * B * Real.exp (-δ * t)) atTop (nhds 0) := by
    have h1 : Tendsto (fun t : ℝ => (∑ n ∈ Finset.range N,
        Real.exp (-(r * t)) * (r * t) ^ n / (n.factorial : ℝ)) * Real.exp (-(c + δ) * t))
        atTop (nhds 0) := by
      simp_rw [Finset.sum_mul]
      have := tendsto_finsetSum (Finset.range N) (fun n _ => term_tendsto r β δ hr hβ hδ n)
      simpa using this
    have h2 : Tendsto (fun t : ℝ => Real.exp (-δ * t)) atTop (nhds 0) := by
      apply Real.tendsto_exp_atBot.comp
      have : Tendsto (fun t : ℝ => δ * t) atTop atTop := tendsto_id.const_mul_atTop hδ
      exact tendsto_id.const_mul_atTop_of_neg (neg_neg_of_pos hδ)
    have := (h1.const_mul V).add (h2.const_mul (V * B))
    simpa using this
  have hev : ∀ᶠ t in atTop, V * ((∑ n ∈ Finset.range N,
        Real.exp (-(r * t)) * (r * t) ^ n / (n.factorial : ℝ)) * Real.exp (-(c + δ) * t)) +
        V * B * Real.exp (-δ * t) ≤ 1 :=
    hS.eventually (ge_mem_nhds (by norm_num))
  filter_upwards [hev, eventually_gt_atTop 0] with t ht htpos
  have hQt := hQ t htpos
  have hb := hbound t htpos
  have hexp : Real.exp ((c + δ) * t) * Real.exp (-(c + δ) * t) = 1 := by
    rw [← Real.exp_add]; ring_nf; simp
  have hexp2 : Real.exp ((c + δ) * t) * Real.exp (-δ * t) = Real.exp (c * t) := by
    rw [← Real.exp_add]; congr 1; ring
  have hpos : 0 < Real.exp ((c + δ) * t) := Real.exp_pos _
  have hQle : Q t ≤ Real.exp ((c + δ) * t) := by
    refine hb.trans ?_
    have : V * ((∑ n ∈ Finset.range N,
        Real.exp (-(r * t)) * (r * t) ^ n / (n.factorial : ℝ)) + B * Real.exp (r * t * (β - 1)))
        = Real.exp ((c + δ) * t) * (V * ((∑ n ∈ Finset.range N,
        Real.exp (-(r * t)) * (r * t) ^ n / (n.factorial : ℝ)) * Real.exp (-(c + δ) * t)) +
        V * B * Real.exp (-δ * t)) := by
      have e3 : Real.exp (r * t * (β - 1)) = Real.exp (c * t) := by rw [hc]; ring_nf
      rw [e3, ← hexp2]
      have : ∀ S : ℝ, V * (S + B * (Real.exp ((c + δ) * t) * Real.exp (-δ * t))) =
          Real.exp ((c + δ) * t) * (V * (S * Real.exp (-(c + δ) * t)) + V * B * Real.exp (-δ * t)) := by
        intro S
        have : Real.exp ((c + δ) * t) * (V * (S * Real.exp (-(c + δ) * t))) = V * S := by
          calc _ = V * S * (Real.exp ((c + δ) * t) * Real.exp (-(c + δ) * t)) := by ring
            _ = V * S := by rw [hexp]; ring
        linear_combination (-1 : ℝ) * this
      exact this _
    rw [this]
    nlinarith
  have hlog : Real.log (Q t) ≤ (c + δ) * t := by
    rw [Real.log_le_iff_le_exp (hQ t htpos)]; exact hQle
  rw [div_le_iff₀ htpos]
  have : -r * (1 - β) = c := by rw [hc]; ring
  rw [this]; linarith

end PaperAudit.C19
