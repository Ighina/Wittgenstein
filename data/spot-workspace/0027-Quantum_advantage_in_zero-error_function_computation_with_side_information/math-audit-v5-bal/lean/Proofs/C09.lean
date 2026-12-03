import Mathlib

/-!
Claim C09 — Proposition 5 (upper inclusion), §IV, paper line 108.

Verbatim: "Proposition 5. \(G^{\boxtimes m} \subseteq G^{(m)} \subseteq G^{\lor m}\) for \(m \geq 1\)."

Translation: G^{(m)} ≤ G^{∨m}. Assumption 1 (standing, l. 104) included as a hypothesis.
Deviations from the paper: alphabets are finite (`Fintype`), which the paper's 'discrete' with a p.m.f. summing to 1 is read as; m-fold products are written on `Fin m → V` rather than as iterated binary products (canonically isomorphic).
-/

namespace PaperAudit.C09

/-- m-fold OR product G^{∨m} on m-sequences (l. 86). -/
def orPow {V : Type} (G : SimpleGraph V) (m : ℕ) : SimpleGraph (Fin m → V) :=
  SimpleGraph.fromRel fun x x' => ∃ i, G.Adj (x i) (x' i)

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
    IsPMF p → Assumption1 p → ∀ m : ℕ, 1 ≤ m → confusionM p f m ≤ orPow (confusion p f) m

end PaperAudit.C09

-- ==== FROZEN STATEMENT ABOVE (byte-identical to Claims/C09.lean): DO NOT EDIT ====

namespace PaperAudit.C09


lemma key {X Y Z : Type} (p : X → Y → ℝ) (f : X → Y → Z) (hp : ∀ x y, 0 ≤ p x y) {m : ℕ}
    (x x' : Fin m → X) (y : Fin m → Y) (hpos : 0 < ∏ i, p (x i) (y i) * p (x' i) (y i)) (j : Fin m)
    (hj : f (x j) (y j) ≠ f (x' j) (y j)) : (confusion p f).Adj (x j) (x' j) := by
  have h1 : 0 < p (x j) (y j) * p (x' j) (y j) := by
    rcases (mul_nonneg (hp _ _) (hp _ _)).lt_or_eq with h | h
    · exact h
    · exfalso
      have : ∏ i, p (x i) (y i) * p (x' i) (y i) = 0 :=
        Finset.prod_eq_zero (Finset.mem_univ j) h.symm
      linarith
  simp only [confusion, SimpleGraph.fromRel_adj]
  refine ⟨fun h => hj (by rw [h]), Or.inl ⟨y j, h1, hj⟩⟩

lemma fwd {X Y Z : Type} (p : X → Y → ℝ) (f : X → Y → Z) (hp : ∀ x y, 0 ≤ p x y) {m : ℕ}
    (x x' : Fin m → X) (h : ∃ y : Fin m → Y,
    0 < ∏ i, p (x i) (y i) * p (x' i) (y i) ∧ ∃ j, f (x j) (y j) ≠ f (x' j) (y j)) :
    ∃ i, (confusion p f).Adj (x i) (x' i) := by
  obtain ⟨y, hy, j, hj⟩ := h
  exact ⟨j, key p f hp x x' y hy j hj⟩

theorem proved : claim := by
  intro X Y Z _ _ p f hpmf _ m _ x x' h
  simp only [confusionM, orPow, SimpleGraph.fromRel_adj] at h ⊢
  refine ⟨h.1, ?_⟩
  rcases h.2 with h2 | h2
  · exact Or.inl (fwd p f hpmf.1 x x' h2)
  · exact Or.inr (fwd p f hpmf.1 x' x h2)

end PaperAudit.C09
