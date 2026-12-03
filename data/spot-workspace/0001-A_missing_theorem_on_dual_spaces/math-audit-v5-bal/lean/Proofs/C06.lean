import Mathlib

/-!
Claim C06 — ℓ₁ complex structure map, §1 Introduction, paper line 35.

Verbatim: "by this criterion (real) ℓ₁ has isomorphic complex structure using
J(α) = (−α₂, α₁, −α₄, α₃, ···)."

Translation: sequences are `ℕ → ℝ`, 0-based, so the paper's α₁, α₂, … are `α 0, α 1, …`.
`J α` at an even index `2k` is `-α (2k+1)` and at an odd index `2k+1` is `α (2k)`.
An element of real ℓ₁ is a sequence with `Summable (fun n => |α n|)`, with norm `∑' n, |α n|`.
The criterion of l. 35 needs J to be a bounded isomorphism of ℓ₁ with J² = −I. The statement
asserts: J maps ℓ₁ into ℓ₁, preserves the ℓ₁ norm (hence is bounded; with J² = −I it is then an
isomorphism, inverse −J), and J ∘ J = −id. Real linearity of J is evident from its definition.
Version 2: revised after the statement audit (v1 asserted only J ∘ J = −id).
Deviations from the paper: none beyond the encoding of ℓ₁ as absolutely summable sequences.
-/

namespace PaperAudit.C06

/-- The paper's map `J(α) = (−α₂, α₁, −α₄, α₃, …)`, 0-based. -/
def J (α : ℕ → ℝ) : ℕ → ℝ := fun n => if n % 2 = 0 then -α (n + 1) else α (n - 1)

def claim : Prop :=
  (∀ α : ℕ → ℝ, J (J α) = -α) ∧
  (∀ α : ℕ → ℝ, Summable (fun n => |α n|) →
      Summable (fun n => |J α n|) ∧ ∑' n, |J α n| = ∑' n, |α n|)

end PaperAudit.C06

-- ==== FROZEN STATEMENT ABOVE (byte-identical to Claims/C06.lean): DO NOT EDIT ====

namespace PaperAudit.C06

-- Helper lemmas may go here. Finish with EXACTLY ONE of:
--   theorem proved  : claim   := by ...
--   theorem refuted : ¬ claim := by ...
-- Optional extras, reported but never a substitute for the two above:
--   theorem nonvacuous : <the hypotheses of `claim` are jointly satisfiable> := ...
--   theorem repaired   : <claim with the missing hypothesis added>          := ...

def sig (n : ℕ) : ℕ := if n % 2 = 0 then n + 1 else n - 1

lemma sig_invol : Function.Involutive sig := by
  intro n
  unfold sig
  by_cases h : n % 2 = 0
  · have h2 : ¬ (n + 1) % 2 = 0 := by omega
    simp only [h, if_true, h2, if_false]; omega
  · have h2 : (n - 1) % 2 = 0 := by omega
    simp only [h, if_false, h2, if_true]; omega

lemma J_abs (α : ℕ → ℝ) (n : ℕ) : |J α n| = |α (sig n)| := by
  unfold J sig
  split_ifs <;> simp

theorem proved : claim := by
  refine ⟨?_, ?_⟩
  · intro α
    funext n
    by_cases h : n % 2 = 0
    · have h2 : ¬ (n + 1) % 2 = 0 := by omega
      simp [J, h, h2]
    · have h2 : (n - 1) % 2 = 0 := by omega
      simp [J, h, h2]
      congr 1; omega
  · intro α hα
    have e : (fun n => |J α n|) = (fun n => |α n|) ∘ (sig_invol.toPerm sig) := by
      funext n; simp [J_abs, Function.Involutive.coe_toPerm]
    rw [e]
    refine ⟨(Equiv.summable_iff _).2 hα, ?_⟩
    exact Equiv.tsum_eq (sig_invol.toPerm sig) (fun n => |α n|)

end PaperAudit.C06
