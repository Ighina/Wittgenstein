import Mathlib

/-!
Claim C15 — Proof of Theorem 2(a), App. B-C, paper lines 385-387 (construction).

Verbatim: "Let \( \mathcal{X} = V(G) \) and \( \mathcal{Y} = E(G) \). Choose any distribution \( p_{XY} \) s.t. \( p_{XY}(x, y) > 0 \) if and only if vertex \( x \) is incident with edge \( y \). Then, we set \( f(x, y) = x \). ... By Theorem 1, we have that \( G^{(m)} = G^{\boxtimes m} \) for \( m \ge 1 \)."

Translation: Y = G.edgeSet (as a subtype of Sym2 V); 'x incident with y' is `x ∈ (y : Sym2 V)`; f x y = x.
Deviations from the paper: alphabets are finite (`Fintype`), which the paper's 'discrete' with a p.m.f. summing to 1 is read as; m-fold products are written on `Fin m → V` rather than as iterated binary products (canonically isomorphic).
-/

namespace PaperAudit.C15

/-- m-fold strong product G^{⊠m} on m-sequences (l. 76). -/
def strongPow {V : Type} (G : SimpleGraph V) (m : ℕ) : SimpleGraph (Fin m → V) :=
  SimpleGraph.fromRel fun x x' => ∀ i, x i = x' i ∨ G.Adj (x i) (x' i)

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
  ∀ (V : Type) [Fintype V] [DecidableEq V] (G : SimpleGraph V) [DecidableRel G.Adj]
    (p : V → G.edgeSet → ℝ), IsPMF p → (∀ x e, 0 < p x e ↔ x ∈ (e : Sym2 V)) →
      ∀ m : ℕ, 1 ≤ m → confusionM p (fun x _ => x) m = strongPow G m

end PaperAudit.C15
