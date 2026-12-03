import Mathlib

/-!
Claim C11 — Thm 3.1 part 1, l. 149.

Verbatim: "Now if A is multiplicatively thick, then there exist a left ideal L such that L ⊆ A. But then, h(L) = L + t ⊆ A + t, which implies A + t is thick in (ℤ, ⊙t)."

Translation: The theorem's statement is missing from the manuscript; this is the statement of part 1 as asserted in its proof. Thick via the elementwise Def. 2.3 for the operations · and ⊙_t; A + t = image of A under x ↦ x + t. Deviations: none.
-/

namespace PaperAudit.C11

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
  ∀ (t : ℤ) (A : Set ℤ), Thick (fun a b => a * b) A → Thick (odotT t) ((fun x => x + t) '' A)

end PaperAudit.C11

-- ==== FROZEN STATEMENT ABOVE (byte-identical to Claims/C11.lean): DO NOT EDIT ====

namespace PaperAudit.C11

-- Helper lemmas may go here. Finish with EXACTLY ONE of:
--   theorem proved  : claim   := by ...
--   theorem refuted : ¬ claim := by ...
-- Optional extras, reported but never a substitute for the two above:
--   theorem nonvacuous : <the hypotheses of `claim` are jointly satisfiable> := ...
--   theorem repaired   : <claim with the missing hypothesis added>          := ...

theorem proved : claim := by
  intro t A hA F
  obtain ⟨x, hx⟩ := hA (F.image (fun f => f - t))
  refine ⟨x + t, fun f hf => ⟨(f - t) * x, hx _ (Finset.mem_image_of_mem _ hf), ?_⟩⟩
  unfold odotT odot
  simp only [Int.ediv_one]
  ring

end PaperAudit.C11
