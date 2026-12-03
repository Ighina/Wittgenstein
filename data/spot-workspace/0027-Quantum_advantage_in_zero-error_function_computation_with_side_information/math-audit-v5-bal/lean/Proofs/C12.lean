import Mathlib

/-!
Claim C12 — Theorem 1 (b), §IV, paper lines 121-124; proof App. B-B l. 400-424.

Verbatim: "Theorem 1. ... Assume \(G\) is nontrivial. (a) \(G^{(m)} = G^{\boxtimes m}\) for all \(m \in \mathbb{N}_{\geq 1}\) iff all \((x, x') \notin E(G)\) is due to condition C1. (b) \(G^{(m)} = G^{\lor m}\) for all \(m \in \mathbb{N}_{\geq 1}\) iff all \((x, x') \notin E(G)\) is due to condition C2."

Translation: C2 (l. 117): some y with p(x,y)p(x',y) > 0, and f(x,y) = f(x',y) for all such y. Otherwise as C11.
Deviations from the paper: alphabets are finite (`Fintype`), which the paper's 'discrete' with a p.m.f. summing to 1 is read as; m-fold products are written on `Fin m → V` rather than as iterated binary products (canonically isomorphic).
-/

namespace PaperAudit.C12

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
    IsPMF p → Assumption1 p → confusion p f ≠ ⊥ → confusion p f ≠ ⊤ →
    ((∀ m : ℕ, 1 ≤ m → confusionM p f m = orPow (confusion p f) m) ↔
      ∀ x x' : X, x ≠ x' → ¬ (confusion p f).Adj x x' →
        (∃ y, 0 < p x y * p x' y) ∧ ∀ y, 0 < p x y * p x' y → f x y = f x' y)

end PaperAudit.C12

-- ==== FROZEN STATEMENT ABOVE (byte-identical to Claims/C12.lean): DO NOT EDIT ====

namespace PaperAudit.C12

-- Helper lemmas may go here. Finish with EXACTLY ONE of:
--   theorem proved  : claim   := by ...
--   theorem refuted : ¬ claim := by ...
-- Optional extras, reported but never a substitute for the two above:
--   theorem nonvacuous : <the hypotheses of `claim` are jointly satisfiable> := ...
--   theorem repaired   : <claim with the missing hypothesis added>          := ...

theorem conf_adj {X Y Z : Type} (p : X → Y → ℝ) (f : X → Y → Z) (a b : X) :
    (confusion p f).Adj a b ↔ a ≠ b ∧ ∃ y, 0 < p a y * p b y ∧ f a y ≠ f b y := by
  unfold confusion; rw [SimpleGraph.fromRel_adj]
  constructor
  · rintro ⟨hne, ⟨y, h1, h2⟩ | ⟨y, h1, h2⟩⟩
    · exact ⟨hne, y, h1, h2⟩
    · exact ⟨hne, y, by rwa [mul_comm], Ne.symm h2⟩
  · rintro ⟨hne, y, h1, h2⟩
    exact ⟨hne, Or.inl ⟨y, h1, h2⟩⟩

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

theorem proved : claim := by
  intro X Y Z _ _ p f hpmf hA hbot htop
  have hnn := hpmf.1
  have hnn2 : ∀ (m : ℕ) (x x' : Fin m → X) (y : Fin m → Y) i,
      0 ≤ p (x i) (y i) * p (x' i) (y i) := fun _ _ _ _ _ => mul_nonneg (hnn _ _) (hnn _ _)
  constructor
  · intro H x x' hne hnadj
    refine ⟨?_, fun y hy => ?_⟩
    · obtain ⟨a, a', hadj⟩ := SimpleGraph.ne_bot_iff_exists_adj.1 hbot
      obtain ⟨hane, y0, h0, hf0⟩ := (conf_adj p f a a').1 hadj
      have H2 := H 2 (by norm_num)
      have hO : (orPow (confusion p f) 2).Adj ![a, x] ![a', x'] := by
        unfold orPow
        rw [SimpleGraph.fromRel_adj]
        exact ⟨fun h => hane (congrFun h 0), Or.inl ⟨0, hadj⟩⟩
      rw [← H2, confM_adj] at hO
      obtain ⟨y, hy, j, hj⟩ := hO
      rw [prod_pos_iff' _ (hnn2 2 _ _ y)] at hy
      exact ⟨y 1, hy 1⟩
    · by_contra hf
      exact hnadj ((conf_adj p f x x').2 ⟨hne, y, hy, hf⟩)
  · intro H m hm
    have key : ∀ a a' : X,
        ∃ y, 0 < p a y * p a' y ∧ ((confusion p f).Adj a a' → f a y ≠ f a' y) := by
      intro a a'
      by_cases e : a = a'
      · subst e
        obtain ⟨y, hy⟩ := hA a
        exact ⟨y, mul_pos hy hy, fun h => absurd h ((confusion p f).loopless.irrefl _)⟩
      by_cases h : (confusion p f).Adj a a'
      · obtain ⟨_, y, h1, h2⟩ := (conf_adj p f a a').1 h
        exact ⟨y, h1, fun _ => h2⟩
      · obtain ⟨y, hy⟩ := (H a a' e h).1
        exact ⟨y, hy, fun h' => absurd h' h⟩
    have main : ∀ x x' : Fin m → X, (∃ i, (confusion p f).Adj (x i) (x' i)) →
        (confusionM p f m).Adj x x' := by
      rintro x x' ⟨i, hi⟩
      choose y hy1 hy2 using fun i => key (x i) (x' i)
      rw [confM_adj]
      exact ⟨y, Finset.prod_pos fun i _ => hy1 i, i, hy2 i hi⟩
    ext x x'
    constructor
    · intro hM
      rw [confM_adj] at hM
      obtain ⟨y, hy, j, hj⟩ := hM
      rw [prod_pos_iff' _ (hnn2 m x x' y)] at hy
      have hne : x ≠ x' := fun h => hj (by rw [h])
      unfold orPow
      rw [SimpleGraph.fromRel_adj]
      exact ⟨hne, Or.inl ⟨j, (conf_adj p f _ _).2 ⟨fun h => hj (by rw [h]), y j, hy j, hj⟩⟩⟩
    · intro hS
      unfold orPow at hS
      rw [SimpleGraph.fromRel_adj] at hS
      obtain ⟨hne, h | h⟩ := hS
      · exact main x x' h
      · exact (main x' x (by obtain ⟨i, hi⟩ := h; exact ⟨i, hi⟩)).symm

end PaperAudit.C12
