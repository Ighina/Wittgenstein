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

-- ==== FROZEN STATEMENT ABOVE (byte-identical to Claims/C15.lean): DO NOT EDIT ====

namespace PaperAudit.C15

def G3 : SimpleGraph (Fin 3) := SimpleGraph.fromEdgeSet {s(0,1)}

instance : DecidableRel G3.Adj := fun a b => by unfold G3; simp; infer_instance

lemma edge_eq (e : G3.edgeSet) : (e : Sym2 (Fin 3)) = s(0,1) := by
  obtain ⟨e, he⟩ := e
  have h2 : e ∈ ({s(0,1)} : Set (Sym2 (Fin 3))) ∧ ¬ e.IsDiag := by
    induction e using Sym2.ind with
    | h a b =>
      have := (SimpleGraph.mem_edgeSet _).1 he
      simpa [G3] using this
  simpa using h2.1

noncomputable def pp (x : Fin 3) (_ : G3.edgeSet) : ℝ := if x.val < 2 then 1/2 else 0

theorem refuted : ¬ claim := by
  intro h
  have hp : IsPMF pp := by
    constructor
    · intro x y; unfold pp; split_ifs <;> norm_num
    · have u : Unique G3.edgeSet :=
        { default := ⟨s(0,1), by simp [G3]⟩, uniq := fun a => Subtype.ext (edge_eq a) }
      simp [Fintype.sum_unique, pp, Fin.sum_univ_three]
      norm_num
  have hpos : ∀ x e, 0 < pp x e ↔ x ∈ (e : Sym2 (Fin 3)) := by
    intro x e
    rw [edge_eq e]
    unfold pp
    fin_cases x <;> simp
  have := congrArg (fun H => H.Adj ![0,2] ![1,2]) (h (Fin 3) G3 pp hp hpos 2 (by norm_num))
  simp only [eq_iff_iff] at this
  have h2 : (strongPow G3 2).Adj ![0,2] ![1,2] := by
    simp only [strongPow, SimpleGraph.fromRel_adj]
    refine ⟨?_, Or.inl ?_⟩
    · intro h; have := congrFun h 0; simp at this
    · intro i; fin_cases i
      · right; simp [G3]
      · left; simp
  have h3 := this.mpr h2
  simp only [confusionM, SimpleGraph.fromRel_adj] at h3
  obtain ⟨_, ⟨y, hy, _⟩ | ⟨y, hy, _⟩⟩ := h3 <;>
  · rw [Fin.prod_univ_two] at hy
    simp [pp] at hy

end PaperAudit.C15
