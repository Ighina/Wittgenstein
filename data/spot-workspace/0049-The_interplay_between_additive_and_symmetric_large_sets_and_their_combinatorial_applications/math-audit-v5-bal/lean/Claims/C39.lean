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
