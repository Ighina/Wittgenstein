import Mathlib

/-!
Claim C20 — l. 169-171.

Verbatim: "Choose n ∈ ℤ* such that n⁻¹A ∈ q, hence B = n⁻¹A is an additive piecewise syndetic set. But then A = n ⊙t B ... is again an additive piecewise syndetic set."

Translation: The step: for t ≠ 0 (the proof assumes t ≠ 0, l. 169) and n ∈ ℤ* = ℤ \ {0}, the image n ⊙_t B of an additively piecewise syndetic B is additively piecewise syndetic. PS via Def. 2.3 for +. Deviations: none.
-/

namespace PaperAudit.C20

/-- `a ⊙_{l,k} b = l a b + k(a+b) + (k²−k)/l` (Def. 2.6, l. 128). Integer division is exact
under the standing hypothesis `l ∣ k(k−1)`. -/
def odot (l k a b : ℤ) : ℤ := l * a * b + k * (a + b) + (k ^ 2 - k) / l

/-- `a ⊙_t b = a ⊙_{1,−t} b` (l. 137). -/
def odotT (t a b : ℤ) : ℤ := odot 1 (-t) a b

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
  ∀ (t n : ℤ), t ≠ 0 → n ≠ 0 → ∀ B : Set ℤ, PS (fun a b => a + b) B →
    PS (fun a b => a + b) ((fun x => odotT t n x) '' B)

end PaperAudit.C20
