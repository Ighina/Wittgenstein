import Mathlib

/-!
Claim C11 — Theorem 1 (a), §IV, paper lines 121-123; proof App. B-B l. 400-424.

Verbatim: "Theorem 1. ... Assume \(G\) is nontrivial. (a) \(G^{(m)} = G^{\boxtimes m}\) for all \(m \in \mathbb{N}_{\geq 1}\) iff all \((x, x') \notin E(G)\) is due to condition C1. (b) \(G^{(m)} = G^{\lor m}\) for all \(m \in \mathbb{N}_{\geq 1}\) iff all \((x, x') \notin E(G)\) is due to condition C2."

Translation: nontrivial = neither edgeless (⊥) nor complete (⊤) (l. 112). The non-edges (x,x') range over distinct non-adjacent pairs (l. 114). C1 (l. 116): no y with p(x,y)p(x',y) > 0. Assumption 1 (standing) is a hypothesis.
Deviations from the paper: alphabets are finite (`Fintype`), which the paper's 'discrete' with a p.m.f. summing to 1 is read as; m-fold products are written on `Fin m → V` rather than as iterated binary products (canonically isomorphic).
-/

namespace PaperAudit.C11

/-- m-fold strong product G^{⊠m} on m-sequences (l. 76). -/
def strongPow {V : Type} (G : SimpleGraph V) (m : ℕ) : SimpleGraph (Fin m → V) :=
  SimpleGraph.fromRel fun x x' => ∀ i, x i = x' i ∨ G.Adj (x i) (x' i)

/-- f-confusion graph (Definition 1, l. 28). -/
def confusion {X Y Z : Type} (p : X → Y → ℝ) (f : X → Y → Z) : SimpleGraph X :=
  SimpleGraph.fromRel fun x x' => ∃ y, 0 < p x y * p x' y ∧ f x y ≠ f x' y

/-- f-confusion graph over m instances G^{(m)} (l. 30). -/
def confusionM {X Y Z : Type} (p : X → Y → ℝ) (f : X → Y → Z) (m : ℕ) : SimpleGraph (Fin m → X) :=
  SimpleGraph.fromRel fun x x' => ∃ y : Fin m → Y,
    0 < ∏ i, p (x i) (y i) * p (x' i) (y i) ∧ ∃ j, f (x j) (y j) ≠ f (x' j) (y j)

/-- p is a joint p.m.f. on the finite alphabets (l. 5). -/
def IsPMF {X Y : Type} [Fintype X] [Fintype Y] (p : X → Y → ℝ) : Prop :=
  (∀ x y, 0 ≤ p x y) ∧ ∑ x, ∑ y, p x y = 1

/-- Assumption 1 (l. 104). -/
def Assumption1 {X Y : Type} (p : X → Y → ℝ) : Prop := ∀ x, ∃ y, 0 < p x y

def claim : Prop :=
  ∀ (X Y Z : Type) [Fintype X] [Fintype Y] (p : X → Y → ℝ) (f : X → Y → Z),
    IsPMF p → Assumption1 p → confusion p f ≠ ⊥ → confusion p f ≠ ⊤ →
    ((∀ m : ℕ, 1 ≤ m → confusionM p f m = strongPow (confusion p f) m) ↔
      ∀ x x' : X, x ≠ x' → ¬ (confusion p f).Adj x x' → ¬ ∃ y, 0 < p x y * p x' y)

end PaperAudit.C11
