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

-- ==== FROZEN STATEMENT ABOVE (byte-identical to Claims/C18.lean): DO NOT EDIT ====

namespace PaperAudit.C18

theorem proved : claim := by
  intro G _ _ n x U _ h0 hdisj t htU htL
  by_contra ht
  have h := hdisj 0 (Submodule.zero_mem _) t htL (Ne.symm ht)
  have m1 : t ∈ (fun y => (0:G) + y) '' U := ⟨t, htU, by simp⟩
  have m2 : t ∈ (fun y => t + y) '' U := ⟨0, h0, by simp⟩
  exact Set.disjoint_left.mp h m1 m2

end PaperAudit.C18
