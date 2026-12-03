import Mathlib

/-!
Claim C36 — Thm 4.8 (1), l. 269-271.

Verbatim: "If A is piecewise syndetic/syndetic in (ℤ,+), then n ⊙_{l,k} A is piecewise syndetic/syndetic in (ℤ,+)."

Translation: Piecewise syndetic half. Deviations: l ≠ 0 made explicit (Def 2.6, l. 119).
-/

namespace PaperAudit.C36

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
  ∀ (l k n : ℤ), l ≠ 0 → l ≠ 1 → l ∣ k - 1 → ∀ A : Set ℤ,
    PS (fun a b => a + b) A → PS (fun a b => a + b) ((fun x => odot l k n x) '' A)

end PaperAudit.C36
