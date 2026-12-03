import Mathlib

/-!
Claim C06 — proof of Claim 1, paper line 23.

Verbatim: "Starting with tokens on \( I_s \), for each \( v \in I_s \) with a neighbor
\( w_v \in I_m \), move the token on \( v \) to some such \( w_v \). Now move all remaining tokens
(in an arbitrary order) to the unoccupied vertices of \( I_m \)."

Translation: token jumping as in l. 1 (each intermediate arrangement of tokens is an independent
set of size k). I_m ⊆ C_1, and by the definition of C_1 (l. 13–14) every vertex of C_1 has at most
one neighbour in X ⊇ I_s; that is hypothesis `hIm`. Conclusion: I_m is reachable from I_s.
Deviations from the paper: the only property of I_m ⊆ C_1 kept is "at most one neighbour in I_s",
which follows from the definition of C_1 (l. 13–14).
-/

namespace PaperAudit.C06

/-- One token jump in `G` with `k` tokens (paper l. 1): both arrangements are independent sets of
size `k`, and `B` arises from `A` by removing the token on some `u ∈ A` and placing it on some
vertex `v ∉ A`. -/
def TJStep {V : Type} [DecidableEq V] (G : SimpleGraph V) (k : ℕ) (A B : Finset V) : Prop :=
  G.IsIndepSet (A : Set V) ∧ A.card = k ∧ G.IsIndepSet (B : Set V) ∧ B.card = k ∧
    ∃ u ∈ A, ∃ v ∉ A, B = insert v (A.erase u)

def claim : Prop :=
  ∀ {V : Type} [DecidableEq V] (G : SimpleGraph V) [DecidableRel G.Adj] (k : ℕ)
    (Is Im : Finset V),
    G.IsIndepSet (Is : Set V) → Is.card = k →
    G.IsIndepSet (Im : Set V) → Im.card = k →
    (∀ w ∈ Im, (Is.filter (fun v => G.Adj w v)).card ≤ 1) →
    Relation.ReflTransGen (TJStep G k) Is Im

end PaperAudit.C06
