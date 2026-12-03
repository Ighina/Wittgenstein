import Mathlib

/-!
Claim C26 — Thm 4.2, l. 210.

Verbatim: "For every t ∈ Z, ⊙t-piecewise syndetic sets contain A.P. of arbitrary length."

Translation: PS in (ℤ,⊙_t) via Def. 2.3; A.P. a, a+d, …, a+md with d ≠ 0. Deviations: d ≠ 0 is the reading of 'A.P.' (with d = 0 the claim is trivial).
-/

namespace PaperAudit.C26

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
  ∀ (t : ℤ) (A : Set ℤ), PS (odotT t) A → ∀ m : ℕ, (∃ a d : ℤ, d ≠ 0 ∧ ∀ i : ℕ, i ≤ m → a + (i : ℤ) * d ∈ A)

end PaperAudit.C26

-- ==== FROZEN STATEMENT ABOVE (byte-identical to Claims/C26.lean): DO NOT EDIT ====

namespace PaperAudit.C26

theorem refuted : ¬ claim := by
  intro h
  obtain ⟨a, d, hd, hi⟩ := h 0 {0}
    ⟨{0}, fun F => ⟨0, fun f _ => ⟨0, by simp, by simp [odotT, odot]⟩⟩⟩ 1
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

end PaperAudit.C26
