import Mathlib

/-!
Claim C13 — lower bound for |Q(x)|_v on E_vj, §2 (proof of Thm 2.1), paper lines 237–241.

Verbatim: "we deduce that |Q(x)|_v > |A_j|_v/|x − a_j|_v {1 − (q−1) (δ_v/(2q))/(δ_v(1 − 1/(2q)))}
≥ ρ_v/(2|x − a_j|_v)"

Translation (version 2, after statement audit): both links of the displayed chain, with the
paper's middle expression B = |A_j|/|x − a_j| · (1 − (q−1)(δ_v/(2q))/(δ_v(1 − 1/(2q)))):
|Q(x)|_v > B and B ≥ ρ_v/(2|x − a_j|_v), for x ∈ E_vj. Q(x) = ∑_i A_i/(x − a_i) (l. 193). |·|_v an arbitrary
absolute value on a field; ρ_v, σ_v, δ_v, ϰ_v, E_vj as in l. 212–223, minima/maxima given by
their characterising properties. Deviations from the paper: q ≥ 2 (implicit, δ_v is a min over pairs); x ≠ a_j (implicit:
the bound divides by |x − a_j|_v).
-/

namespace PaperAudit.C13

/-- A_j, paper l. 199. -/
def A {K : Type} [Field K] {q : ℕ} (a : Fin q → K) (j : Fin q) : K :=
  1 / ∏ i ∈ Finset.univ.erase j, (a j - a i)

/-- Q(x) in partial-fraction form, l. 193. -/
def Q {K : Type} [Field K] {q : ℕ} (a : Fin q → K) (x : K) : K :=
  ∑ i, A a i / (x - a i)

def claim : Prop :=
  ∀ (K : Type) [Field K] (abv : AbsoluteValue K ℝ) (q : ℕ), 2 ≤ q →
    ∀ (a : Fin q → K), Function.Injective a →
    ∀ (δ ρ σ : ℝ),
      ((∀ i j, i ≠ j → δ ≤ abv (a i - a j)) ∧ ∃ i j, i ≠ j ∧ δ = abv (a i - a j)) →
      ((∀ j, ρ ≤ abv (A a j)) ∧ ∃ j, ρ = abv (A a j)) →
      ((∀ j, abv (A a j) ≤ σ) ∧ ∃ j, σ = abv (A a j)) →
      ∀ (j : Fin q) (x : K), x ≠ a j →
        abv (x - a j) < δ / (2 * (1 / 2 + ((q : ℝ) - 1) * σ / ρ)) →
        abv (A a j) / abv (x - a j) *
            (1 - ((q : ℝ) - 1) * (δ / (2 * q)) / (δ * (1 - 1 / (2 * q)))) < abv (Q a x) ∧
        ρ / (2 * abv (x - a j)) ≤
          abv (A a j) / abv (x - a j) *
            (1 - ((q : ℝ) - 1) * (δ / (2 * q)) / (δ * (1 - 1 / (2 * q))))

end PaperAudit.C13

-- ==== FROZEN STATEMENT ABOVE (byte-identical to Claims/C13.lean): DO NOT EDIT ====

namespace PaperAudit.C13

-- Helper lemmas may go here. Finish with EXACTLY ONE of:
--   theorem proved  : claim   := by ...
--   theorem refuted : ¬ claim := by ...

lemma partial_frac {K : Type} [Field K] (q : ℕ) (hq : 1 ≤ q) (a : Fin q → K)
    (ha : Function.Injective a) (X : K) (hX : ∀ i, X ≠ a i) :
    1 / ∏ i, (X - a i) = ∑ j, A a j / (X - a j) := by
  have hne : (Finset.univ : Finset (Fin q)).Nonempty := ⟨⟨0, hq⟩, Finset.mem_univ _⟩
  have h1 := Lagrange.sum_basis (s := Finset.univ) (v := a) (ha.injOn) hne
  have h2 := congrArg (Polynomial.eval X) h1
  simp only [Polynomial.eval_finsetSum, Lagrange.basis, Lagrange.basisDivisor,
    Polynomial.eval_prod, Polynomial.eval_mul, Polynomial.eval_C, Polynomial.eval_sub,
    Polynomial.eval_X, Polynomial.eval_one] at h2
  have hP : ∏ i, (X - a i) ≠ 0 := Finset.prod_ne_zero_iff.mpr (fun i _ => sub_ne_zero.mpr (hX i))
  rw [div_eq_iff hP, eq_comm]
  rw [Finset.sum_mul]
  rw [← h2]
  refine Finset.sum_congr rfl (fun j _ => ?_)
  rw [← Finset.mul_prod_erase Finset.univ (fun i => X - a i) (Finset.mem_univ j)]
  unfold A
  have hj : X - a j ≠ 0 := sub_ne_zero.mpr (hX j)
  rw [Finset.prod_mul_distrib, Finset.prod_inv_distrib]
  field_simp

theorem proved : claim := by
  intro K _ abv q hq a ha δ ρ σ hδ hρ hσ j x hxj hx
  obtain ⟨hδle, i0, j0, hij0, hδeq⟩ := hδ
  obtain ⟨hρle, jρ, hρeq⟩ := hρ
  obtain ⟨hσle, jσ, hσeq⟩ := hσ
  have hqR : (2:ℝ) ≤ q := by exact_mod_cast hq
  have hδpos : 0 < δ := by rw [hδeq]; exact abv.pos (sub_ne_zero.mpr (ha.ne hij0))
  have hApos : ∀ k, 0 < abv (A a k) := by
    intro k; apply abv.pos; unfold A; apply one_div_ne_zero
    exact Finset.prod_ne_zero_iff.mpr
      (fun i hi => sub_ne_zero.mpr (ha.ne (Finset.ne_of_mem_erase hi).symm))
  have hρpos : 0 < ρ := by rw [hρeq]; exact hApos _
  have hρσ : ρ ≤ σ := by rw [hσeq]; exact hρle jσ
  have hspos : 0 < abv (x - a j) := abv.pos (sub_ne_zero.mpr hxj)
  have ht : (0:ℝ) < 2*q-1 := by linarith
  have hD : 2*(1/2 + ((q:ℝ)-1)*σ/ρ) ≥ 2*q-1 := by
    have h1 : σ/ρ ≥ 1 := (one_le_div hρpos).mpr hρσ
    have h2 : ((q:ℝ)-1)*σ/ρ = ((q:ℝ)-1)*(σ/ρ) := by ring
    rw [h2]; nlinarith
  have hsmall : abv (x - a j) < δ/(2*q-1) :=
    lt_of_lt_of_le hx (div_le_div_of_nonneg_left hδpos.le ht hD)
  have hdlt : ∀ i, i ≠ j → abv (x - a j) * (2*q-1) < abv (a j - a i) := by
    intro i hi
    have h1 := hδle j i (Ne.symm hi)
    have h2 := (lt_div_iff₀ ht).mp hsmall
    linarith
  have hr : ∀ i, i ≠ j → (1 - 1/(2*(q:ℝ))) * abv (x - a i) ≤ abv (a j - a i) := by
    intro i hi
    have h1 := hdlt i hi
    have h2 : abv (x - a i) ≤ abv (x - a j) + abv (a j - a i) := by
      rw [show x - a i = (x - a j) + (a j - a i) by ring]; exact abv.add_le _ _
    have h3 : 1 - 1/(2*(q:ℝ)) = (2*q-1)/(2*q) := by field_simp
    rw [h3, div_mul_eq_mul_div, div_le_iff₀ (by positivity)]
    have := mul_le_mul_of_nonneg_right h2 ht.le
    nlinarith
  have hxne : ∀ i, x ≠ a i := by
    intro i
    by_cases hi : i = j
    · subst hi; exact hxj
    · intro h
      have h1 := hdlt i hi
      rw [← h, AbsoluteValue.map_sub abv (a j) x] at h1
      nlinarith
  have hxpos : ∀ i, 0 < abv (x - a i) := fun i => abv.pos (sub_ne_zero.mpr (hxne i))
  have hQ : Q a x = 1 / ∏ i, (x - a i) :=
    (partial_frac q (by omega) a ha x hxne).symm
  have hmid : 1 - ((q : ℝ) - 1) * (δ / (2 * q)) / (δ * (1 - 1 / (2 * q))) = q/(2*q-1) := by
    have : (2*(q:ℝ)-1) ≠ 0 := ht.ne'
    have : (q:ℝ) ≠ 0 := by positivity
    have : δ ≠ 0 := hδpos.ne'
    have h3 : 1 - 1/(2*(q:ℝ)) = (2*q-1)/(2*q) := by field_simp
    have e1 : ((q : ℝ) - 1) * (δ / (2 * q)) / (δ * (1 - 1 / (2 * q))) = ((q:ℝ)-1)/(2*q-1) := by
      rw [h3]; field_simp
    rw [e1, one_sub_div ht.ne']
    congr 1; ring
  rw [hmid]
  constructor
  · set P := ∏ i ∈ Finset.univ.erase j, abv (a j - a i) with hPdef
    set R := ∏ i ∈ Finset.univ.erase j, abv (x - a i) with hRdef
    have hP : 0 < P := Finset.prod_pos (fun i hi => abv.pos
      (sub_ne_zero.mpr (ha.ne (Finset.ne_of_mem_erase hi).symm)))
    have hR : 0 < R := Finset.prod_pos (fun i _ => hxpos i)
    have hcpos : 0 < 1 - 1/(2*(q:ℝ)) := by
      have : 1/(2*(q:ℝ)) ≤ 1/4 := by
        rw [div_le_div_iff₀ (by positivity) (by norm_num)]; linarith
      linarith
    have hPR : (1 - 1/(2*(q:ℝ)))^(q-1) * R ≤ P := by
      have : ∏ i ∈ Finset.univ.erase j, ((1 - 1/(2*(q:ℝ))) * abv (x - a i)) ≤ P :=
        Finset.prod_le_prod₀ (fun i _ => by have := hxpos i; positivity)
          (fun i hi => hr i (Finset.ne_of_mem_erase hi))
      rw [Finset.prod_mul_distrib, Finset.prod_const, Finset.card_erase_of_mem
        (Finset.mem_univ j), Finset.card_univ, Fintype.card_fin] at this
      exact this
    have hbern : 1 + ((q-1:ℕ):ℝ) * (-(1/(2*(q:ℝ)))) ≤ (1 + -(1/(2*(q:ℝ))))^(q-1) :=
      one_add_mul_le_pow (by
        have : 1/(2*(q:ℝ)) ≤ 1/4 := by
          rw [div_le_div_iff₀ (by positivity) (by norm_num)]; linarith
        linarith) _
    have hcast : ((q-1:ℕ):ℝ) = (q:ℝ) - 1 := by
      rw [Nat.cast_sub (by omega)]; simp
    rw [hcast] at hbern
    have hb2 : (q:ℝ)/(2*q-1) < 1 + ((q:ℝ)-1) * (-(1/(2*(q:ℝ)))) := by
      have : 1 + ((q:ℝ)-1) * (-(1/(2*(q:ℝ)))) = (q+1)/(2*q) := by field_simp; ring
      rw [this, div_lt_div_iff₀ ht (by positivity)]
      nlinarith
    have key : (q:ℝ)/(2*q-1) * R < P := by
      have h1 : (q:ℝ)/(2*q-1) * R < (1 - 1/(2*(q:ℝ)))^(q-1) * R :=
        mul_lt_mul_of_pos_right (lt_of_lt_of_le hb2 hbern) hR
      linarith
    have hAj : abv (A a j) = 1 / P := by
      unfold A; rw [map_div₀, map_one, map_prod]
    have hQv : abv (Q a x) = 1 / (abv (x - a j) * R) := by
      rw [hQ, map_div₀, map_one, map_prod,
        ← Finset.mul_prod_erase Finset.univ (fun i => abv (x - a i)) (Finset.mem_univ j)]
    rw [hAj, hQv]
    rw [show 1 / P / abv (x - a j) * ((q:ℝ)/(2*q-1)) = ((q:ℝ)/(2*q-1)) / (P * abv (x - a j)) by
      field_simp]
    rw [div_lt_div_iff₀ (by positivity) (by positivity)]
    nlinarith [mul_lt_mul_of_pos_right key hspos]
  · have hc : (1:ℝ)/2 ≤ q/(2*q-1) := by
      rw [div_le_div_iff₀ (by norm_num) ht]; linarith
    have h1 : ρ / abv (x - a j) ≤ abv (A a j) / abv (x - a j) :=
      div_le_div_of_nonneg_right (hρle j) hspos.le
    calc ρ / (2 * abv (x - a j)) = ρ / abv (x - a j) * (1/2) := by field_simp
      _ ≤ abv (A a j) / abv (x - a j) * ((q:ℝ)/(2*q-1)) :=
        mul_le_mul h1 hc (by norm_num) (by have := hApos j; positivity)

end PaperAudit.C13
