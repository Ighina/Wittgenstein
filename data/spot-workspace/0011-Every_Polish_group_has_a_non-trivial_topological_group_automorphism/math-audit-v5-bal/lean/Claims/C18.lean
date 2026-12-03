import Mathlib

/-!
Claim C18 — proof of Theorem 1.1, paper line 108.

Verbatim: "Since U does not contain non-trivial linear combinations of {x_i}_{i<n}, every
t ∈ U \ {0_G} is Z_2-linearly independent from {x_i}_{i<n}."

Translation: for U ∋ 0 with property (1) of Lemma 2.3 (disjoint translates by distinct elements of
L = span{xᵢ}), every t ∈ U with t ∈ L equals 0 (equivalently, each t ≠ 0 in U lies outside L,
i.e. is independent from the xᵢ).
Deviations from the paper: only the hypotheses the step uses (0 ∈ U, property (1), independence)
are kept; topology is irrelevant to the step and dropped. `G : Type`.
-/

namespace PaperAudit.C18

def claim : Prop :=
  ∀ (G : Type) [AddCommGroup G] [Module (ZMod 2) G] (n : ℕ) (x : Fin n → G) (U : Set G),
    LinearIndependent (ZMod 2) x → (0 : G) ∈ U →
    (∀ a ∈ Submodule.span (ZMod 2) (Set.range x), ∀ b ∈ Submodule.span (ZMod 2) (Set.range x),
        a ≠ b → Disjoint ((a + ·) '' U) ((b + ·) '' U)) →
    ∀ t ∈ U, t ∈ Submodule.span (ZMod 2) (Set.range x) → t = 0

end PaperAudit.C18
