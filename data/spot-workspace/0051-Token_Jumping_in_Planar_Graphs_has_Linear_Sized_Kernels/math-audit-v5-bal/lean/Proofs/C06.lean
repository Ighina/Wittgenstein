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

-- ==== FROZEN STATEMENT ABOVE (byte-identical to Claims/C06.lean): DO NOT EDIT ====

namespace PaperAudit.C06

-- Helper lemmas may go here. Finish with EXACTLY ONE of:
--   theorem proved  : claim   := by ...
--   theorem refuted : ¬ claim := by ...
-- Optional extras, reported but never a substitute for the two above:
--   theorem nonvacuous : <the hypotheses of `claim` are jointly satisfiable> := ...
--   theorem repaired   : <claim with the missing hypothesis added>          := ...

theorem main_aux {V : Type} [DecidableEq V] (G : SimpleGraph V) [DecidableRel G.Adj] (k : ℕ)
    (Im : Finset V) (hIm : G.IsIndepSet (Im : Set V)) (hIc : Im.card = k) :
    ∀ n : ℕ, ∀ A : Finset V, (A \ Im).card = n → G.IsIndepSet (A : Set V) → A.card = k →
      (∀ w ∈ Im, (A.filter (fun v => G.Adj w v)).card ≤ 1) →
      Relation.ReflTransGen (TJStep G k) A Im := by
  intro n
  induction n using Nat.strong_induction_on with
  | _ n ih =>
  intro A hn hA hAc hcnt
  rcases (A \ Im).eq_empty_or_nonempty with he | ⟨v0, hv0⟩
  · have hsub : A ⊆ Im := Finset.sdiff_eq_empty_iff_subset.1 he
    have : A = Im := Finset.eq_of_subset_of_card_le hsub (by omega)
    subst this
    exact Relation.ReflTransGen.refl
  · obtain ⟨hv0A, hv0I⟩ := Finset.mem_sdiff.1 hv0
    obtain ⟨v, w, hvA, hvIm, hwIm, hwA, hwu⟩ :
        ∃ v w, v ∈ A ∧ v ∉ Im ∧ w ∈ Im ∧ w ∉ A ∧ ∀ u ∈ A, G.Adj w u → u = v := by
      by_cases h : ∃ v ∈ A, v ∉ Im ∧ ∃ w ∈ Im, G.Adj w v
      · obtain ⟨v, hvA, hvI, w, hwI, hadj⟩ := h
        refine ⟨v, w, hvA, hvI, hwI, fun hwA => hA hwA hvA hadj.ne hadj, ?_⟩
        intro u hu hadju
        exact Finset.card_le_one.1 (hcnt w hwI) u (Finset.mem_filter.2 ⟨hu, hadju⟩) v
          (Finset.mem_filter.2 ⟨hvA, hadj⟩)
      · have hex : ∃ w ∈ Im, w ∉ A := by
          by_contra hc
          have hsub : Im ⊆ A := fun x hx => by
            by_contra hxA
            exact hc ⟨x, hx, hxA⟩
          have h2 : Im = A := Finset.eq_of_subset_of_card_le hsub (by omega)
          apply hv0I
          rw [h2]
          exact hv0A
        obtain ⟨w, hw, hwA⟩ := hex
        refine ⟨v0, w, hv0A, hv0I, hw, hwA, ?_⟩
        intro u hu hadju
        exfalso
        by_cases huI : u ∈ Im
        · exact hIm hw huI hadju.ne hadju
        · exact h ⟨u, hu, huI, w, hw, hadju⟩
    have hwne : w ≠ v := by
      rintro rfl
      exact hvIm hwIm
    have mem : ∀ x, x ∈ insert w (A.erase v) ↔ x = w ∨ (x ≠ v ∧ x ∈ A) := by
      intro x
      simp [Finset.mem_insert, Finset.mem_erase]
    have hA' : G.IsIndepSet ((insert w (A.erase v) : Finset V) : Set V) := by
      intro a ha b hb hab hadj
      have ha' := (mem a).1 ha
      have hb' := (mem b).1 hb
      rcases ha' with rfl | ⟨hav, haA⟩ <;> rcases hb' with rfl | ⟨hbv, hbA⟩
      · exact hab rfl
      · exact hbv (hwu b hbA hadj)
      · exact hav (hwu a haA hadj.symm)
      · exact hA haA hbA hab hadj
    have hcard : (insert w (A.erase v)).card = k := by
      rw [Finset.card_insert_of_notMem (fun h => hwA (Finset.mem_of_mem_erase h)),
        Finset.card_erase_of_mem hvA]
      have := Finset.card_pos.2 ⟨v, hvA⟩
      omega
    have hstep : TJStep G k A (insert w (A.erase v)) :=
      ⟨hA, hAc, hA', hcard, v, hvA, w, hwA, rfl⟩
    have hcnt' : ∀ w' ∈ Im, ((insert w (A.erase v)).filter (fun x => G.Adj w' x)).card ≤ 1 := by
      intro w' hw'
      refine le_trans (Finset.card_le_card ?_) (hcnt w' hw')
      intro x hx
      obtain ⟨hx1, hx2⟩ := Finset.mem_filter.1 hx
      rcases (mem x).1 hx1 with rfl | ⟨_, hxA⟩
      · exact absurd hx2 (hIm hw' hwIm hx2.ne)
      · exact Finset.mem_filter.2 ⟨hxA, hx2⟩
    have hlt : ((insert w (A.erase v)) \ Im).card < n := by
      rw [← hn]
      apply Finset.card_lt_card
      refine ⟨?_, ?_⟩
      · intro x hx
        obtain ⟨hx1, hx2⟩ := Finset.mem_sdiff.1 hx
        rcases (mem x).1 hx1 with rfl | ⟨_, hxA⟩
        · exact absurd hwIm hx2
        · exact Finset.mem_sdiff.2 ⟨hxA, hx2⟩
      · intro h
        have hv : v ∈ (insert w (A.erase v)) \ Im := h (Finset.mem_sdiff.2 ⟨hvA, hvIm⟩)
        rcases (mem v).1 (Finset.mem_sdiff.1 hv).1 with h1 | ⟨h1, _⟩
        · exact hwne h1.symm
        · exact h1 rfl
    exact Relation.ReflTransGen.head hstep (ih _ hlt _ rfl hA' hcard hcnt')

theorem proved : claim := by
  intro V _ G _ k Is Im hIs hIsc hIm hImc hcnt
  exact main_aux G k Im hIm hImc _ Is rfl hIs hIsc hcnt

end PaperAudit.C06
