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

-- ==== FROZEN STATEMENT ABOVE (byte-identical to Claims/C20.lean): DO NOT EDIT ====

namespace PaperAudit.C20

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
  have key : ∀ b : ℤ, odotT 1 1 b = 1 := by
    intro b; simp [odotT, odot]
  obtain ⟨F, hF⟩ := h 1 1 one_ne_zero one_ne_zero Set.univ ⟨{0}, fun G => ⟨0, fun f hf => ⟨0, by simp, trivial⟩⟩⟩
  refine not_thick (∑ x ∈ F, |x| + 1) _ ?_ hF
  rintro y ⟨x, hx, b, _, hb⟩
  have h1 : x + y = 1 := by
    have : (fun a b => a + b) x y = odotT 1 1 b := hb.symm
    simpa [key] using this
  have : y = 1 - x := by omega
  subst this
  have hs : |x| ≤ ∑ x ∈ F, |x| :=
    Finset.single_le_sum (f := fun x : ℤ => |x|) (fun i _ => abs_nonneg i) hx
  calc |1 - x| ≤ |(1:ℤ)| + |x| := abs_sub _ _
    _ ≤ _ := by simp; linarith

end PaperAudit.C20
