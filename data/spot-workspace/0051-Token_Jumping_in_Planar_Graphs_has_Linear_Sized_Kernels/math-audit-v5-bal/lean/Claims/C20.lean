import Mathlib

/-!
Claim C20 — Claim 5, paper line 74.

Verbatim: "Claim 5. In every linear forest, every independent set of size \( k \) can be
reconfigured to every other (in at most \( 2k \) steps)."

Translation: a linear forest ("disjoint union of paths", l. 72) is a finite acyclic simple graph of
maximum degree ≤ 2. Reconfiguration is token jumping (l. 1): each step moves one token and every
intermediate arrangement is an independent set of size k. "In at most 2k steps": a sequence
f 0 = A, …, f n = B of token jumps with n ≤ 2k.
Deviations from the paper: none.
-/

namespace PaperAudit.C20

/-- One token jump in `G` with `k` tokens (paper l. 1): both arrangements are independent sets of
size `k`, and `B` arises from `A` by removing the token on some `u ∈ A` and placing it on some
vertex `v ∉ A`. -/
def TJStep {V : Type} [DecidableEq V] (G : SimpleGraph V) (k : ℕ) (A B : Finset V) : Prop :=
  G.IsIndepSet (A : Set V) ∧ A.card = k ∧ G.IsIndepSet (B : Set V) ∧ B.card = k ∧
    ∃ u ∈ A, ∃ v ∉ A, B = insert v (A.erase u)

def claim : Prop :=
  ∀ {V : Type} [Fintype V] [DecidableEq V] (H : SimpleGraph V) [DecidableRel H.Adj],
    H.IsAcyclic → (∀ v, H.degree v ≤ 2) →
    ∀ (k : ℕ) (A B : Finset V),
      H.IsIndepSet (A : Set V) → A.card = k → H.IsIndepSet (B : Set V) → B.card = k →
      ∃ (n : ℕ) (f : ℕ → Finset V), n ≤ 2 * k ∧ f 0 = A ∧ f n = B ∧
        ∀ i < n, TJStep H k (f i) (f (i + 1))

end PaperAudit.C20
