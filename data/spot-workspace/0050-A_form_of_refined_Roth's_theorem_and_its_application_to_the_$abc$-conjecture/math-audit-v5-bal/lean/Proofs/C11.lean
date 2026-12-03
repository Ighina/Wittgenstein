import Mathlib

/-!
Claim C11 — distance bound for x ∈ E_vj, §2 (proof of Thm 2.1), paper lines 212–229.

Verbatim: "When i ≠ j, x ∈ E_vj, we have
|x − a_i|_v ≥ |a_i − a_j|_v − |x − a_j|_v ≥ δ_v (1 − 1/(2ϰ_v)) ≥ δ_v/(2ϰ_v)."
with ρ_v = min_j |A_j|_v, σ_v = max_j |A_j|_v, δ_v = min_{i<j} |a_i − a_j|_v,
E_vj = {x : |x − a_j|_v < δ_v/(2ϰ_v)}, ϰ_v = 1/2 + (q−1)σ_v/ρ_v (l. 212–223).

Translation: |·|_v is an arbitrary absolute value `abv : AbsoluteValue K ℝ` on a field K
(archimedean or not; only the triangle inequality is used). The minima/maxima are given by
their characterising properties (a bound that is attained). A_j as in l. 199.
Deviations from the paper: q ≥ 2 (implicit: δ_v is a minimum over pairs i < j, l. 213).
-/

namespace PaperAudit.C11

/-- A_j, paper l. 199. -/
def A {K : Type} [Field K] {q : ℕ} (a : Fin q → K) (j : Fin q) : K :=
  1 / ∏ i ∈ Finset.univ.erase j, (a j - a i)

def claim : Prop :=
  ∀ (K : Type) [Field K] (abv : AbsoluteValue K ℝ) (q : ℕ), 2 ≤ q →
    ∀ (a : Fin q → K), Function.Injective a →
    ∀ (δ ρ σ : ℝ),
      ((∀ i j, i ≠ j → δ ≤ abv (a i - a j)) ∧ ∃ i j, i ≠ j ∧ δ = abv (a i - a j)) →
      ((∀ j, ρ ≤ abv (A a j)) ∧ ∃ j, ρ = abv (A a j)) →
      ((∀ j, abv (A a j) ≤ σ) ∧ ∃ j, σ = abv (A a j)) →
      ∀ (i j : Fin q), i ≠ j → ∀ x : K,
        abv (x - a j) < δ / (2 * (1 / 2 + ((q : ℝ) - 1) * σ / ρ)) →
        abv (a i - a j) - abv (x - a j) ≤ abv (x - a i) ∧
        δ * (1 - 1 / (2 * (1 / 2 + ((q : ℝ) - 1) * σ / ρ))) ≤ abv (a i - a j) - abv (x - a j) ∧
        δ / (2 * (1 / 2 + ((q : ℝ) - 1) * σ / ρ)) ≤
          δ * (1 - 1 / (2 * (1 / 2 + ((q : ℝ) - 1) * σ / ρ)))

end PaperAudit.C11

-- ==== FROZEN STATEMENT ABOVE (byte-identical to Claims/C11.lean): DO NOT EDIT ====

namespace PaperAudit.C11

-- Helper lemmas may go here. Finish with EXACTLY ONE of:
--   theorem proved  : claim   := by ...
--   theorem refuted : ¬ claim := by ...
theorem proved : claim := by
  intro K _ abv q hq a ha δ ρ σ ⟨hδ1, i0, j0, hij0, hδ2⟩ ⟨hρ1, jr, hρ2⟩ ⟨hσ1, js, hσ2⟩ i j hij x hx
  have hδpos : 0 < δ := by
    rw [hδ2]
    exact abv.pos (sub_ne_zero.mpr (fun h => hij0 (ha h)))
  have hAne : A a jr ≠ 0 := by
    unfold A
    refine one_div_ne_zero (Finset.prod_ne_zero_iff.mpr ?_)
    intro i hi
    exact sub_ne_zero.mpr (fun h => (Finset.ne_of_mem_erase hi) (ha h.symm))
  have hρpos : 0 < ρ := by rw [hρ2]; exact abv.pos hAne
  have hρσ : ρ ≤ σ := by
    calc ρ = abv (A a jr) := hρ2
      _ ≤ σ := hσ1 jr
  have hq' : (2:ℝ) ≤ q := by exact_mod_cast hq
  have hk : (3:ℝ)/2 ≤ 1 / 2 + ((q : ℝ) - 1) * σ / ρ := by
    have : (1:ℝ) ≤ σ / ρ := by rw [le_div_iff₀ hρpos]; linarith
    have h2 : ((q : ℝ) - 1) * σ / ρ = ((q:ℝ) - 1) * (σ / ρ) := by ring
    rw [h2]
    nlinarith
  set k := 1 / 2 + ((q : ℝ) - 1) * σ / ρ with hkdef
  have hkpos : 0 < k := by linarith
  have ht : 1 / (2 * k) ≤ 1 / 2 := by
    rw [div_le_div_iff₀ (by linarith) (by norm_num)]; linarith
  have e : δ / (2 * k) = δ * (1 / (2 * k)) := by ring
  have hd : δ ≤ abv (a i - a j) := hδ1 i j hij
  refine ⟨?_, ?_, ?_⟩
  · have := abv.sub_le (a i) x (a j)
    rw [abv.map_sub x (a i)]
    linarith
  · rw [e] at hx
    nlinarith
  · rw [e]
    nlinarith

end PaperAudit.C11
