import Mathlib

/-!
Claim C13 — Theorem 2 (a), §IV, paper lines 130-131; proof App. B-C l. 385-387.

Verbatim: "Theorem 2. Let \(G\) be a finite simple graph. Then (a) There exists a function \(f\) and a joint pmf \(p_{XY}(x, y)\) s.t. the \(f\)-confusion graph over m-instances is \(G^{\boxtimes m}\). (b) There exists a function \(g\) and a joint pmf \(p_{XY}(x, y)\) s.t. the \(g\)-confusion graph over m-instances is \(G^{\lor m}\)."

Translation: X = V(G); the finite alphabet Y is `Fin n` (any finite Y is equivalent); the codomain Z is any type; 'for m-instances' read as for every m ≥ 1. The pmf must satisfy the standing Assumption 1 (l. 104).
Deviations from the paper: V(G) nonempty (a p.m.f. on an empty alphabet does not exist); alphabets are finite (`Fintype`), which the paper's 'discrete' with a p.m.f. summing to 1 is read as; m-fold products are written on `Fin m → V` rather than as iterated binary products (canonically isomorphic).
-/

namespace PaperAudit.C13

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
  ∀ (V : Type) [Fintype V] [Nonempty V] (G : SimpleGraph V),
    ∃ (n : ℕ) (Z : Type) (p : V → Fin n → ℝ) (f : V → Fin n → Z),
      IsPMF p ∧ Assumption1 p ∧ ∀ m : ℕ, 1 ≤ m → confusionM p f m = strongPow G m

end PaperAudit.C13

-- ==== FROZEN STATEMENT ABOVE (byte-identical to Claims/C13.lean): DO NOT EDIT ====

namespace PaperAudit.C13

-- Helper lemmas may go here. Finish with EXACTLY ONE of:
--   theorem proved  : claim   := by ...
--   theorem refuted : ¬ claim := by ...
-- Optional extras, reported but never a substitute for the two above:
--   theorem nonvacuous : <the hypotheses of `claim` are jointly satisfiable> := ...
--   theorem repaired   : <claim with the missing hypothesis added>          := ...

theorem confM_adj {X Y Z : Type} (p : X → Y → ℝ) (f : X → Y → Z) (m : ℕ) (x x' : Fin m → X) :
    (confusionM p f m).Adj x x' ↔ ∃ y : Fin m → Y,
      0 < ∏ i, p (x i) (y i) * p (x' i) (y i) ∧ ∃ j, f (x j) (y j) ≠ f (x' j) (y j) := by
  unfold confusionM; rw [SimpleGraph.fromRel_adj]
  constructor
  · rintro ⟨hne, ⟨y, h1, j, h2⟩ | ⟨y, h1, j, h2⟩⟩
    · exact ⟨y, h1, j, h2⟩
    · exact ⟨y, by simpa only [mul_comm] using h1, j, Ne.symm h2⟩
  · rintro ⟨y, h1, j, h2⟩
    refine ⟨fun h => h2 (by rw [h]), Or.inl ⟨y, h1, j, h2⟩⟩

theorem prod_pos_iff' {ι : Type} [Fintype ι] (q : ι → ℝ) (hq : ∀ i, 0 ≤ q i) :
    0 < ∏ i, q i ↔ ∀ i, 0 < q i := by
  constructor
  · intro h i
    by_contra hi
    have : q i = 0 := le_antisymm (not_lt.1 hi) (hq i)
    have := Finset.prod_eq_zero (Finset.mem_univ i) this
    linarith
  · intro h; exact Finset.prod_pos fun i _ => h i


theorem exists_pmf {X Y : Type} [Fintype X] [Fintype Y] [Nonempty X] (P : X → Y → Prop)
    (hP : ∀ x, ∃ y, P x y) :
    ∃ p : X → Y → ℝ, IsPMF p ∧ ∀ x y, 0 < p x y ↔ P x y := by
  classical
  let w : X → Y → ℝ := fun x y => if P x y then 1 else 0
  have hw : ∀ x y, 0 ≤ w x y := fun x y => by simp only [w]; split_ifs <;> norm_num
  have hwp : ∀ x y, 0 < w x y ↔ P x y := fun x y => by
    simp only [w]; split_ifs with h <;> simp [h]
  obtain ⟨x0⟩ := ‹Nonempty X›
  have hN : 0 < ∑ x, ∑ y, w x y := by
    apply Finset.sum_pos'
    · intro x _; exact Finset.sum_nonneg fun y _ => hw x y
    · refine ⟨x0, Finset.mem_univ _, ?_⟩
      apply Finset.sum_pos'
      · intro y _; exact hw x0 y
      · obtain ⟨y, hy⟩ := hP x0
        exact ⟨y, Finset.mem_univ _, (hwp _ _).2 hy⟩
  refine ⟨fun x y => w x y / ∑ x, ∑ y, w x y, ⟨fun x y => div_nonneg (hw x y) hN.le, ?_⟩, ?_⟩
  · simp only [← Finset.sum_div]
    exact div_self hN.ne'
  · intro x y
    rw [div_pos_iff_of_pos_right hN, hwp]

theorem confM_adj_P {X Y Z : Type} (p : X → Y → ℝ) (f : X → Y → Z) (P : X → Y → Prop)
    (hnn : ∀ x y, 0 ≤ p x y) (hpos : ∀ x y, 0 < p x y ↔ P x y) (m : ℕ) (x x' : Fin m → X) :
    (confusionM p f m).Adj x x' ↔ ∃ y : Fin m → Y,
      (∀ i, P (x i) (y i) ∧ P (x' i) (y i)) ∧ ∃ j, f (x j) (y j) ≠ f (x' j) (y j) := by
  rw [confM_adj]
  have mp : ∀ a b : ℝ, 0 ≤ a → 0 ≤ b → (0 < a * b ↔ 0 < a ∧ 0 < b) := fun a b ha hb =>
    ⟨fun h => ⟨lt_of_le_of_ne ha (by rintro rfl; simp at h),
      lt_of_le_of_ne hb (by rintro rfl; simp at h)⟩, fun h => mul_pos h.1 h.2⟩
  refine exists_congr fun y => and_congr ?_ Iff.rfl
  rw [prod_pos_iff' _ (fun i => mul_nonneg (hnn _ _) (hnn _ _))]
  refine forall_congr' fun i => ?_
  rw [mp _ _ (hnn _ _) (hnn _ _), hpos, hpos]

theorem step {V : Type} (G : SimpleGraph V) {u v a b : V} (h1 : u = a ∨ u = b)
    (h3 : v = a ∨ v = b) (h2 : a = b ∨ G.Adj a b) (hne : u ≠ v) : G.Adj u v := by
  rcases h1 with rfl | rfl <;> rcases h3 with rfl | rfl
  · exact absurd rfl hne
  · rcases h2 with h | h
    · exact absurd h hne
    · exact h
  · rcases h2 with h | h
    · exact absurd h.symm hne
    · exact h.symm
  · exact absurd rfl hne

def PC {V : Type} (G : SimpleGraph V) (x : V) (yy : V × V) : Prop :=
  (x = yy.1 ∨ x = yy.2) ∧ (yy.1 = yy.2 ∨ G.Adj yy.1 yy.2)

theorem proved : claim := by
  intro V _ _ G
  classical
  let n := Fintype.card (V × V)
  let e : V × V ≃ Fin n := Fintype.equivFin (V × V)
  obtain ⟨p, hp, hpos⟩ := exists_pmf (X := V) (Y := Fin n) (fun x i => PC G x (e.symm i))
    (fun x => ⟨e (x, x), by simp [PC]⟩)
  have main : ∀ (m : ℕ) (x x' : Fin m → V), (∀ i, x i = x' i ∨ G.Adj (x i) (x' i)) → x ≠ x' →
      (confusionM p (fun x _ => x) m).Adj x x' := by
    intro m x x' h hne
    rw [confM_adj_P p (fun x _ => x) (fun x i => PC G x (e.symm i)) hp.1 hpos]
    refine ⟨fun i => e (x i, x' i), fun i => ?_, ?_⟩
    · simp [PC, h i]
    · obtain ⟨j, hj⟩ : ∃ j, x j ≠ x' j := by
        by_contra hc
        push_neg at hc
        exact hne (funext hc)
      exact ⟨j, hj⟩
  refine ⟨n, V, p, fun x _ => x, hp, fun x => ⟨e (x, x), (hpos _ _).2 (by simp [PC])⟩,
    fun m hm => ?_⟩
  ext x x'
  constructor
  · intro hM
    rw [confM_adj_P p (fun x _ => x) (fun x i => PC G x (e.symm i)) hp.1 hpos] at hM
    obtain ⟨y, hy, j, hj⟩ := hM
    have hj' : x j ≠ x' j := hj
    have hne : x ≠ x' := fun h => hj' (by rw [h])
    unfold strongPow
    rw [SimpleGraph.fromRel_adj]
    refine ⟨hne, Or.inl fun i => ?_⟩
    by_cases e1 : x i = x' i
    · exact Or.inl e1
    · right
      obtain ⟨⟨h1, h2⟩, ⟨h3, h4⟩⟩ := hy i
      exact step G h1 h3 h2 e1
  · intro hS
    unfold strongPow at hS
    rw [SimpleGraph.fromRel_adj] at hS
    obtain ⟨hne, h | h⟩ := hS
    · exact main m x x' h hne
    · exact (main m x' x h hne.symm).symm

end PaperAudit.C13
