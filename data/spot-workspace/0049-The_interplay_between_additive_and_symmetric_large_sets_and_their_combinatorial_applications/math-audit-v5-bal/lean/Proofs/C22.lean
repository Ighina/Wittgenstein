import Mathlib

/-!
Claim C22 — Thm 3.5, l. 187.

Verbatim: "Let t ∈ Z, and A be a syndetic set in (Z, ⊙t). Then A is additively piecewise syndetic."

Translation: Syndetic in (ℤ,⊙_t) and PS in (ℤ,+) via Def. 2.3. Deviations: none.
-/

namespace PaperAudit.C22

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
  ∀ (t : ℤ) (A : Set ℤ), Syndetic (odotT t) A → PS (fun a b => a + b) A

end PaperAudit.C22

-- ==== FROZEN STATEMENT ABOVE (byte-identical to Claims/C22.lean): DO NOT EDIT ====

namespace PaperAudit.C22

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

theorem refuted : ¬ claim := by
  intro h
  obtain ⟨F, hF⟩ := h 0 {0} ⟨{0}, fun y => ⟨0, by simp, by simp [odotT, odot]⟩⟩
  refine not_thick (∑ x ∈ F, |x|) _ ?_ hF
  rintro y ⟨x, hx, hxy⟩
  have h0 : x + y = 0 := hxy
  have : y = -x := by omega
  subst this
  rw [abs_neg]
  exact Finset.single_le_sum (f := fun x : ℤ => |x|) (fun i _ => abs_nonneg i) hx

end PaperAudit.C22
