import Mathlib

/-!
Claim C39 — Thm 4.8 (2), l. 275.

Verbatim: "2. Every ⊙_{l,k}-piecewise syndetic set contains A.P. of arbitrary length."

Translation: Under l ≠ 1, l ∣ k−1. A.P. with d ≠ 0. Deviations: l ≠ 0 made explicit (Def 2.6); d ≠ 0 is the reading of 'A.P.'.
-/

namespace PaperAudit.C39

/-- `a ⊙_{l,k} b = l a b + k(a+b) + (k²−k)/l` (Def. 2.6, l. 128). Integer division is exact
under the standing hypothesis `l ∣ k(k−1)`. -/
def odot (l k a b : ℤ) : ℤ := l * a * b + k * (a + b) + (k ^ 2 - k) / l

/-- Def. 2.3 (l. 77): `A` is thick in `(ℤ, op)` if every finite `F` has `x` with `F x ⊆ A`. -/
def Thick (op : ℤ → ℤ → ℤ) (A : Set ℤ) : Prop :=
  ∀ F : Finset ℤ, ∃ x : ℤ, ∀ f ∈ F, op f x ∈ A

/-- Def. 2.3 (l. 78): finite `F` with `ℤ = ⋃_{x∈F} x⁻¹A`, where `x⁻¹A = {y | op x y ∈ A}`. -/
def Syndetic (op : ℤ → ℤ → ℤ) (A : Set ℤ) : Prop :=
  ∃ F : Finset ℤ, ∀ y : ℤ, ∃ x ∈ F, op x y ∈ A

/-- Def. 2.3 (l. 79): finite `F` with `⋃_{x∈F} x⁻¹A` thick. -/
def PS (op : ℤ → ℤ → ℤ) (A : Set ℤ) : Prop :=
  ∃ F : Finset ℤ, Thick op {y : ℤ | ∃ x ∈ F, op x y ∈ A}

def claim : Prop :=
  ∀ (l k : ℤ), l ≠ 0 → l ≠ 1 → l ∣ k - 1 → ∀ A : Set ℤ, PS (odot l k) A → ∀ m : ℕ, (∃ a d : ℤ, d ≠ 0 ∧ ∀ i : ℕ, i ≤ m → a + (i : ℤ) * d ∈ A)

end PaperAudit.C39

-- ==== FROZEN STATEMENT ABOVE (byte-identical to Claims/C39.lean): DO NOT EDIT ====

namespace PaperAudit.C39

theorem odot_zero (y : ℤ) : odot (-1) 0 0 y = 0 := by simp [odot]

theorem not_thick (B : ℤ) (S : Set ℤ) (h : ∀ y ∈ S, |y| ≤ B) :
    ¬ Thick (fun a b => a + b) S := by
  intro hT
  obtain ⟨x, hx⟩ := hT {0, 2 * B + 1}
  have h1 := hx 0 (by simp)
  have h2 := hx (2 * B + 1) (by simp)
  have a1 : |0 + x| ≤ B := h _ h1
  have a2 : |2 * B + 1 + x| ≤ B := h _ h2
  rw [abs_le] at a1 a2
  omega

theorem not_synd (S : Set ℤ) (h : ∀ z ∈ S, z = 0) : ¬ Syndetic (fun a b => a + b) S := by
  rintro ⟨F, hF⟩
  obtain ⟨x, hx, hS⟩ := hF (∑ x ∈ F, |x| + 1)
  have h0 : x + (∑ x ∈ F, |x| + 1) = 0 := h _ hS
  have hle : |x| ≤ ∑ x ∈ F, |x| :=
    Finset.single_le_sum (f := fun x : ℤ => |x|) (fun i _ => abs_nonneg i) hx
  have := neg_abs_le x
  omega
theorem refuted : ¬ claim := by
  intro h
  obtain ⟨a, d, hd, hi⟩ := h (-1) 0 (by norm_num) (by norm_num) ⟨1, by norm_num⟩ {0}
    ⟨{0}, fun F => ⟨0, fun f _ => ⟨0, by simp, by simp [odot]⟩⟩⟩ 1
  have h0 := hi 0 (by norm_num)
  have h1 := hi 1 (by norm_num)
  simp at h0 h1
  omega
-- Helper lemmas may go here. Finish with EXACTLY ONE of:
--   theorem proved  : claim   := by ...
--   theorem refuted : ¬ claim := by ...
-- Optional extras, reported but never a substitute for the two above:
--   theorem nonvacuous : <the hypotheses of `claim` are jointly satisfiable> := ...
--   theorem repaired   : <claim with the missing hypothesis added>          := ...

end PaperAudit.C39
