import Mathlib

/-!
Claim C23 — l. 189-191.

Verbatim: "C = s^{-1}A ... Then A = s ⊙t C = t(t+1) - ts + {(s-t)·y : y ∈ C}"

Translation: C = s⁻¹A = {y | s ⊙_t y ∈ A}; the step asserts A = s ⊙_t C (image). Context hypotheses of the proof (A syndetic, C central) are not included: the asserted equality is a set identity the proof uses without them. Deviations: none.
-/

namespace PaperAudit.C23

/-- `a ⊙_{l,k} b = l a b + k(a+b) + (k²−k)/l` (Def. 2.6, l. 128). Integer division is exact
under the standing hypothesis `l ∣ k(k−1)`. -/
def odot (l k a b : ℤ) : ℤ := l * a * b + k * (a + b) + (k ^ 2 - k) / l

/-- `a ⊙_t b = a ⊙_{1,−t} b` (l. 137). -/
def odotT (t a b : ℤ) : ℤ := odot 1 (-t) a b

def claim : Prop :=
  ∀ (t s : ℤ) (A : Set ℤ), (fun y => odotT t s y) '' {y : ℤ | odotT t s y ∈ A} = A

end PaperAudit.C23

-- ==== FROZEN STATEMENT ABOVE (byte-identical to Claims/C23.lean): DO NOT EDIT ====

namespace PaperAudit.C23

theorem refuted : ¬ claim := by
  intro h
  have := h 0 2 Set.univ
  have h1 : (1:ℤ) ∈ (Set.univ : Set ℤ) := trivial
  rw [← this] at h1
  obtain ⟨y, _, hy⟩ := h1
  simp [odotT, odot] at hy
  omega

end PaperAudit.C23
