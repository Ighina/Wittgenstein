import Mathlib

/-!
Claim C54 — l. 208.

Verbatim: "every multiplicatively piecewise syndetic set contains A.P. of arbitrary length"

Translation: PS in (ℤ,·) via Def. 2.3. A.P. of length m: a, a+d, …, a+md with d ≠ 0 (non-degenerate, as in van der Waerden). Deviations: d ≠ 0 is the reading of 'A.P.'; with d = 0 allowed the claim is trivial for every nonempty set.
-/

namespace PaperAudit.C54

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
  ∀ A : Set ℤ, PS (fun a b => a * b) A → ∀ m : ℕ, (∃ a d : ℤ, d ≠ 0 ∧ ∀ i : ℕ, i ≤ m → a + (i : ℤ) * d ∈ A)

end PaperAudit.C54

-- ==== FROZEN STATEMENT ABOVE (byte-identical to Claims/C54.lean): DO NOT EDIT ====

namespace PaperAudit.C54

theorem refuted : ¬ claim := by
  intro h
  obtain ⟨a, d, hd, ha⟩ := h {0} ⟨{0}, fun G => ⟨0, fun f hf => ⟨0, by simp, by simp⟩⟩⟩ 1
  have h0 := ha 0 (by norm_num)
  have h1 := ha 1 (by norm_num)
  simp at h0 h1
  omega

end PaperAudit.C54
