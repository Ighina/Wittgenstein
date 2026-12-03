import Mathlib

/-!
Claim C09 — Lemma 2 (second part), paper line 90.

Verbatim: "Furthermore, if at least one of the \( K_n \)'s has non-empty interior, then
\( H \) is open."

Translation: as C08; H = `AddSubgroup.closure (⋃ n, K n)`.
Deviations from the paper: none (σ-compactness of the K_n kept as in the lemma's setting).
-/

namespace PaperAudit.C09

def claim : Prop :=
  ∀ (G : Type) [AddCommGroup G] [TopologicalSpace G] [IsTopologicalAddGroup G]
    [LocallyCompactSpace G] [T2Space G] (K : ℕ → Set G),
    (∀ n, IsSigmaCompact (K n)) → (∃ n, (interior (K n)).Nonempty) →
      IsOpen ((AddSubgroup.closure (⋃ n, K n) : AddSubgroup G) : Set G)

end PaperAudit.C09
