import Mathlib

/-!
Claim C14 — Thm 3.2, l. 157.

Verbatim: "For every t ∈ ℤ, each piecewise syndetic set in (ℤ, ⊕t) is piecewise syndetic in (ℤ, +)."

Translation: Piecewise syndetic via the elementwise Def. 2.3 (l. 79) in (ℤ, ⊕_t) and (ℤ, +); l. 79 states it is equivalent to the ultrafilter characterisation. Deviations: none.
-/

namespace PaperAudit.C14

/-- `a ⊕_t b = a + b − t` (l. 137). -/
def oplusT (t a b : ℤ) : ℤ := a + b - t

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
  ∀ (t : ℤ) (A : Set ℤ), PS (oplusT t) A → PS (fun a b => a + b) A

end PaperAudit.C14
