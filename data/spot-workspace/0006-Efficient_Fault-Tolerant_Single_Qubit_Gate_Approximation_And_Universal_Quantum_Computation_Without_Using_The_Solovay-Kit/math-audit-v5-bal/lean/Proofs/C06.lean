import Mathlib

/-!
Claim C06 — Eq. (6): transversal logical phase gate on Steane's seven-qubit code,
Method, paper lines 35–49.

Verbatim: Eq. (5) "|ℓ⟩_L = 1/(2√2) ∑_{a,b,c=0}^1 |ℓ + a + b + c, ℓ + a + b, ℓ + a + c⟩ ⊗
|ℓ + a, ℓ + b + c, ℓ + b, ℓ + c⟩"; "for ℓ = 0, 1 as an example, I obtain the following logical
implementation of the P(α) gate  P(α)_L = P(−α) ⊗ P(α) ⊗ 1^⊗4 ⊗ P(α)."

Translation: in Eq. (5) the additions are mod 2 (bits), qubits numbered 1..7 left to right.
The ket indexed by (ℓ,a,b,c) has bits x₁ = ℓ⊕a⊕b⊕c, x₂ = ℓ⊕a⊕b, x₇ = ℓ⊕c (among others).
U(α) = P(−α) ⊗ P(α) ⊗ 1^⊗4 ⊗ P(α) is diagonal in the computational basis and multiplies that
ket by exp(iα(−x₁ + x₂ + x₇)). The 8 kets of |ℓ⟩_L are pairwise distinct (the map
(a,b,c) ↦ (x₄,x₆,x₇) = (ℓ⊕a, ℓ⊕b, ℓ⊕c) is injective) and the kets of |0⟩_L and |1⟩_L are
distinct, so U(α) acts as the logical P(α) = diag(1, e^{iα}) on span{|0⟩_L,|1⟩_L} — even only
up to a global phase e^{iθ} — iff for every ℓ,a,b,c:
  exp(iα(−x₁ + x₂ + x₇)) = e^{iθ} · exp(iαℓ).
Deviations from the paper: the claim is WEAKENED to allow an arbitrary global phase θ
(depending on α); the paper asserts equality exactly. The statement is for all real α, as the
paper's P(α) is for arbitrary α.
-/

namespace PaperAudit.C06

open Complex

/-- Bit of qubit 1 of the ket indexed by (ℓ,a,b,c) in Eq. (5). -/
def x1 (ℓ a b c : Bool) : ℕ := (xor (xor (xor ℓ a) b) c).toNat
/-- Bit of qubit 2. -/
def x2 (ℓ a b _c : Bool) : ℕ := (xor (xor ℓ a) b).toNat
/-- Bit of qubit 7. -/
def x7 (ℓ _a _b c : Bool) : ℕ := (xor ℓ c).toNat

/-- Integer multiple of α in the phase U(α) puts on the ket (ℓ,a,b,c): −x₁ + x₂ + x₇. -/
def phaseCoeff (ℓ a b c : Bool) : ℤ :=
  -(x1 ℓ a b c : ℤ) + (x2 ℓ a b c : ℤ) + (x7 ℓ a b c : ℤ)

def claim : Prop :=
  ∀ α : ℝ, ∃ θ : ℝ, ∀ ℓ a b c : Bool,
    Complex.exp (((α * (phaseCoeff ℓ a b c : ℝ) : ℝ) : ℂ) * I)
      = Complex.exp ((θ : ℂ) * I) * Complex.exp (((α * (ℓ.toNat : ℝ) : ℝ) : ℂ) * I)

end PaperAudit.C06

-- ==== FROZEN STATEMENT ABOVE (byte-identical to Claims/C06.lean): DO NOT EDIT ====

namespace PaperAudit.C06

-- Helper lemmas may go here. Finish with EXACTLY ONE of:
--   theorem proved  : claim   := by ...
--   theorem refuted : ¬ claim := by ...
open Complex in
theorem refuted : ¬ claim := by
  intro h
  obtain ⟨θ, hθ⟩ := h (Real.pi / 2)
  have h1 := hθ false false false false
  have h2 := hθ false true false true
  have e1 : phaseCoeff false false false false = 0 := by decide
  have e2 : phaseCoeff false true false true = 2 := by decide
  rw [e1] at h1
  rw [e2] at h2
  simp at h1 h2
  rw [← h1] at h2
  norm_num at h2

end PaperAudit.C06
