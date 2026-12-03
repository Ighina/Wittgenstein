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

-- ==== FROZEN STATEMENT ABOVE (byte-identical to Claims/C20.lean): DO NOT EDIT ====

namespace PaperAudit.C20


open SimpleGraph in
lemma leaf_exists {W : Type} [Finite W] [Nonempty W] (G : SimpleGraph W) (hG : G.IsAcyclic) :
    ∃ v, ∀ a b, G.Adj v a → G.Adj v b → a = b := by
  haveI := Fintype.ofFinite W
  by_contra hcon
  push_neg at hcon
  have key : ∀ n : ℕ, ∃ (u v : W) (p : G.Walk u v), p.IsPath ∧ p.length = n := by
    intro n
    induction n with
    | zero =>
      obtain ⟨x⟩ := ‹Nonempty W›
      exact ⟨x, x, Walk.nil, Walk.IsPath.nil, rfl⟩
    | succ n ih =>
      obtain ⟨u, v, p, hp, hl⟩ := ih
      obtain ⟨a, b, hua, hub, hab⟩ := hcon u
      have : ∃ w, G.Adj u w ∧ w ≠ p.snd := by
        by_cases h : a = p.snd
        · exact ⟨b, hub, fun hb => hab (h.trans hb.symm)⟩
        · exact ⟨a, hua, h⟩
      obtain ⟨w, huw, hws⟩ := this
      have hw : w ∉ p.support := fun hm => hws (hG.eq_snd_of_adj_start hp huw hm)
      exact ⟨w, v, Walk.cons huw.symm p, hp.cons hw, by simp [hl]⟩
  obtain ⟨u, v, p, hp, hl⟩ := key (Fintype.card W)
  have := hp.length_lt
  omega

lemma leaf_finset {V : Type} [Fintype V] (H : SimpleGraph V) (hH : H.IsAcyclic) (S : Finset V)
    (hS : S.Nonempty) :
    ∃ v ∈ S, ∀ a ∈ S, ∀ b ∈ S, H.Adj v a → H.Adj v b → a = b := by
  obtain ⟨x, hx⟩ := hS
  haveI : Nonempty (S : Set V) := ⟨⟨x, hx⟩⟩
  haveI : Finite (S : Set V) := inferInstance
  obtain ⟨⟨v, hv⟩, h⟩ := leaf_exists (H.induce (S : Set V)) (hH.induce _)
  refine ⟨v, hv, fun a ha b hb hva hvb => ?_⟩
  have := h ⟨a, ha⟩ ⟨b, hb⟩ (by simpa using hva) (by simpa using hvb)
  exact congrArg Subtype.val this

section aux
variable {V : Type} [DecidableEq V]

lemma indep_sub {H : SimpleGraph V} {X Y : Finset V} (h : X ⊆ Y) (hY : H.IsIndepSet (Y : Set V)) :
    H.IsIndepSet (X : Set V) := Set.Pairwise.mono (Finset.coe_subset.mpr h) hY

lemma indep_insert {H : SimpleGraph V} {X : Finset V} {u : V} (hX : H.IsIndepSet (X : Set V))
    (hu : ∀ x ∈ X, ¬ H.Adj u x) : H.IsIndepSet ((insert u X : Finset V) : Set V) := by
  have : ((insert u X : Finset V) : Set V) = insert u (X : Set V) := by simp
  rw [this]
  unfold SimpleGraph.IsIndepSet at *
  rw [Set.pairwise_insert]
  exact ⟨hX, fun b hb _ => ⟨hu b hb, fun h => hu b hb h.symm⟩⟩

lemma TJStep.symm' {H : SimpleGraph V} {k : ℕ} {A B : Finset V} (h : TJStep H k A B) :
    TJStep H k B A := by
  obtain ⟨hA, hAk, hB, hBk, u, hu, v, hv, rfl⟩ := h
  refine ⟨hB, hBk, hA, hAk, v, Finset.mem_insert_self _ _, u, ?_, ?_⟩
  · intro hmem
    rw [Finset.mem_insert, Finset.mem_erase] at hmem
    rcases hmem with h | ⟨h, _⟩
    · exact hv (by rw [← h]; exact hu)
    · exact h rfl
  · ext x
    simp only [Finset.mem_insert, Finset.mem_erase]
    constructor
    · intro hx
      by_cases h : x = u
      · left; exact h
      · right
        refine ⟨?_, Or.inr ⟨h, hx⟩⟩
        rintro rfl
        exact hv hx
    · rintro (rfl | ⟨hne, rfl | ⟨_, hx⟩⟩)
      · exact hu
      · exact absurd rfl hne
      · exact hx

def Reach (H : SimpleGraph V) (k : ℕ) (S A B : Finset V) (n : ℕ) : Prop :=
  ∃ f : ℕ → Finset V, f 0 = A ∧ f n = B ∧ (∀ i < n, TJStep H k (f i) (f (i + 1))) ∧
    ∀ i ≤ n, f i ⊆ S

lemma Reach.cons {H : SimpleGraph V} {k : ℕ} {S A A' B : Finset V} {n : ℕ}
    (hs : TJStep H k A A') (hA : A ⊆ S) (hr : Reach H k S A' B n) : Reach H k S A B (n + 1) := by
  obtain ⟨f, h0, hn, hstep, hsub⟩ := hr
  refine ⟨fun i => if i = 0 then A else f (i - 1), by simp, by simpa using hn, ?_, ?_⟩
  · intro i hi
    rcases i with _ | i
    · simpa [h0] using hs
    · simpa using hstep i (by omega)
  · intro i hi
    rcases i with _ | i
    · simpa using hA
    · simpa using hsub i (by omega)

lemma Reach.snoc {H : SimpleGraph V} {k : ℕ} {S A B' B : Finset V} {n : ℕ}
    (hr : Reach H k S A B' n) (hs : TJStep H k B' B) (hB : B ⊆ S) : Reach H k S A B (n + 1) := by
  obtain ⟨f, h0, hn, hstep, hsub⟩ := hr
  refine ⟨fun i => if i ≤ n then f i else B, by simpa using h0, by simp, ?_, ?_⟩
  · intro i hi
    by_cases h : i < n
    · have h1 : i + 1 ≤ n := by omega
      simp only [if_pos h.le, if_pos h1]
      exact hstep i h
    · obtain rfl : i = n := by omega
      simpa [hn] using hs
  · intro i hi
    by_cases h : i ≤ n
    · simpa [h] using hsub i h
    · simpa [h] using hB

lemma Reach.mono {H : SimpleGraph V} {k : ℕ} {S S' A B : Finset V} {n : ℕ}
    (hr : Reach H k S A B n) (h : S ⊆ S') : Reach H k S' A B n := by
  obtain ⟨f, h0, hn, hstep, hsub⟩ := hr
  exact ⟨f, h0, hn, hstep, fun i hi => (hsub i hi).trans h⟩

lemma TJStep.lift' {H : SimpleGraph V} {k : ℕ} {S' X Y : Finset V} {u : V}
    (hu : ∀ x ∈ S', x ≠ u ∧ ¬ H.Adj u x) (hX : X ⊆ S') (hY : Y ⊆ S')
    (h : TJStep H k X Y) : TJStep H (k + 1) (insert u X) (insert u Y) := by
  obtain ⟨hXi, hXk, hYi, hYk, x, hx, y, hy, rfl⟩ := h
  have huX : u ∉ X := fun h => (hu u (hX h)).1 rfl
  have hyS : y ∈ S' := hY (Finset.mem_insert_self _ _)
  have hxu : x ≠ u := fun h => huX (h ▸ hx)
  have hyu : y ≠ u := (hu y hyS).1
  have hYu : u ∉ insert y (X.erase x) := by
    intro hm
    rw [Finset.mem_insert, Finset.mem_erase] at hm
    rcases hm with h | ⟨_, h⟩
    · exact hyu h.symm
    · exact huX h
  refine ⟨indep_insert hXi (fun z hz => (hu z (hX hz)).2), ?_,
    indep_insert hYi (fun z hz => (hu z (hY hz)).2), ?_, x, Finset.mem_insert_of_mem hx, y, ?_, ?_⟩
  · rw [Finset.card_insert_of_notMem huX, hXk]
  · rw [Finset.card_insert_of_notMem hYu, hYk]
  · simp only [Finset.mem_insert, not_or]
    exact ⟨hyu, hy⟩
  · ext z
    simp only [Finset.mem_insert, Finset.mem_erase]
    constructor
    · rintro (rfl | rfl | h)
      · exact Or.inr ⟨hxu.symm, Or.inl rfl⟩
      · exact Or.inl rfl
      · exact Or.inr ⟨h.1, Or.inr h.2⟩
    · rintro (rfl | ⟨hne, rfl | h⟩)
      · exact Or.inr (Or.inl rfl)
      · exact Or.inl rfl
      · exact Or.inr (Or.inr ⟨hne, h⟩)

lemma Reach.lift {H : SimpleGraph V} {k : ℕ} {S S' X Y : Finset V} {u : V} {n : ℕ}
    (hS' : S' ⊆ S) (huS : u ∈ S) (hu : ∀ x ∈ S', x ≠ u ∧ ¬ H.Adj u x)
    (hr : Reach H k S' X Y n) : Reach H (k + 1) S (insert u X) (insert u Y) n := by
  obtain ⟨f, h0, hn, hstep, hsub⟩ := hr
  refine ⟨fun i => insert u (f i), by simp [h0], by simp [hn], ?_, ?_⟩
  · intro i hi
    exact TJStep.lift' hu (hsub i hi.le) (hsub (i + 1) hi) (hstep i hi)
  · intro i hi
    intro z hz
    rw [Finset.mem_insert] at hz
    rcases hz with rfl | hz
    · exact huS
    · exact hS' (hsub i hi hz)

lemma jump {H : SimpleGraph V} {S B : Finset V} {k' : ℕ} {v : V} (hvS : v ∈ S) (hBS : B ⊆ S)
    (hB : H.IsIndepSet (B : Set V)) (hcard : B.card = k' + 1) (hv : v ∉ B)
    (hnb : ∀ a ∈ B, ∀ b ∈ B, H.Adj v a → H.Adj v b → a = b) :
    ∃ B', TJStep H (k' + 1) B B' ∧ v ∈ B' ∧ B' ⊆ S := by
  have hne : B.Nonempty := Finset.card_pos.mp (by omega)
  obtain ⟨b, hb, hb'⟩ : ∃ b ∈ B, ∀ y ∈ B, H.Adj v y → y = b := by
    by_cases hex : ∃ b ∈ B, H.Adj v b
    · obtain ⟨b, hb, hvb⟩ := hex
      exact ⟨b, hb, fun y hy hvy => hnb y hy b hb hvy hvb⟩
    · obtain ⟨b, hb⟩ := hne
      exact ⟨b, hb, fun y hy hvy => absurd ⟨y, hy, hvy⟩ hex⟩
  have hvn : v ∉ B.erase b := fun h => hv (Finset.mem_of_mem_erase h)
  have hindep : H.IsIndepSet ((insert v (B.erase b) : Finset V) : Set V) :=
    indep_insert (indep_sub (Finset.erase_subset _ _) hB)
      (fun y hy hadj => Finset.ne_of_mem_erase hy (hb' y (Finset.mem_of_mem_erase hy) hadj))
  have hc : (insert v (B.erase b)).card = k' + 1 := by
    rw [Finset.card_insert_of_notMem hvn, Finset.card_erase_of_mem hb, hcard]; omega
  refine ⟨insert v (B.erase b), ⟨hB, hcard, hindep, hc, b, hb, v, hv, rfl⟩,
    Finset.mem_insert_self _ _, ?_⟩
  intro z hz
  rw [Finset.mem_insert] at hz
  rcases hz with rfl | hz
  · exact hvS
  · exact hBS (Finset.mem_of_mem_erase hz)

lemma main {V : Type} [Fintype V] [DecidableEq V] (H : SimpleGraph V) (hac : H.IsAcyclic) :
    ∀ (S : Finset V) (k : ℕ) (A B : Finset V), A ⊆ S → B ⊆ S → H.IsIndepSet (A : Set V) →
      A.card = k → H.IsIndepSet (B : Set V) → B.card = k → ∃ m ≤ k, Reach H k S A B m := by
  intro S
  induction S using Finset.strongInduction with
  | H S ih =>
  intro k A B hAS hBS hAi hAk hBi hBk
  rcases Nat.eq_zero_or_pos k with rfl | hk
  · have hA : A = ∅ := Finset.card_eq_zero.mp hAk
    have hB : B = ∅ := Finset.card_eq_zero.mp hBk
    subst hA; subst hB
    exact ⟨0, le_rfl, fun _ => ∅, rfl, rfl, fun i hi => absurd hi (Nat.not_lt_zero _),
      fun _ _ => Finset.empty_subset _⟩
  obtain ⟨k', rfl⟩ : ∃ k', k = k' + 1 := ⟨k - 1, by omega⟩
  have hSne : S.Nonempty := by
    obtain ⟨a, ha⟩ := Finset.card_pos.mp (show 0 < A.card by omega)
    exact ⟨a, hAS ha⟩
  obtain ⟨v, hvS, hleaf⟩ := leaf_finset H hac S hSne
  have core : ∀ A' B' : Finset V, A' ⊆ S → B' ⊆ S → H.IsIndepSet (A' : Set V) →
      A'.card = k' + 1 → H.IsIndepSet (B' : Set V) → B'.card = k' + 1 → v ∈ A' → v ∈ B' →
      ∃ m ≤ k', Reach H (k' + 1) S A' B' m := by
    intro A' B' hA'S hB'S hA'i hA'k hB'i hB'k hvA hvB
    classical
    set S' := S.filter (fun x => x ≠ v ∧ ¬ H.Adj v x) with hS'
    have hS'S : S' ⊆ S := Finset.filter_subset _ _
    have hS'lt : S' ⊂ S := by
      refine Finset.ssubset_iff_of_subset hS'S |>.mpr ⟨v, hvS, ?_⟩
      simp [hS']
    have hu : ∀ x ∈ S', x ≠ v ∧ ¬ H.Adj v x := fun x hx => (Finset.mem_filter.mp hx).2
    have sub : ∀ X : Finset V, X ⊆ S → H.IsIndepSet (X : Set V) → v ∈ X → X.erase v ⊆ S' := by
      intro X hXS hXi hvX x hx
      have hxv : x ≠ v := Finset.ne_of_mem_erase hx
      have hxX : x ∈ X := Finset.mem_of_mem_erase hx
      refine Finset.mem_filter.mpr ⟨hXS hxX, hxv, ?_⟩
      exact hXi (Finset.mem_coe.mpr hvX) (Finset.mem_coe.mpr hxX) hxv.symm
    obtain ⟨m, hm, hr⟩ := ih S' hS'lt k' (A'.erase v) (B'.erase v) (sub A' hA'S hA'i hvA)
      (sub B' hB'S hB'i hvB) (indep_sub (Finset.erase_subset _ _) hA'i)
      (by rw [Finset.card_erase_of_mem hvA, hA'k]; rfl)
      (indep_sub (Finset.erase_subset _ _) hB'i)
      (by rw [Finset.card_erase_of_mem hvB, hB'k]; rfl)
    have := Reach.lift hS'S hvS hu hr
    rw [Finset.insert_erase hvA, Finset.insert_erase hvB] at this
    exact ⟨m, hm, this⟩
  by_cases hA : v ∈ A <;> by_cases hB : v ∈ B
  · obtain ⟨m, hm, hr⟩ := core A B hAS hBS hAi hAk hBi hBk hA hB
    exact ⟨m, by omega, hr⟩
  · obtain ⟨B', hs, hvB', hB'S⟩ := jump hvS hBS hBi hBk hB
      (fun a ha b hb => hleaf a (hBS ha) b (hBS hb))
    obtain ⟨m, hm, hr⟩ := core A B' hAS hB'S hAi hAk hs.2.2.1 hs.2.2.2.1 hA hvB'
    exact ⟨m + 1, by omega, hr.snoc hs.symm' hBS⟩
  · obtain ⟨A', hs, hvA', hA'S⟩ := jump hvS hAS hAi hAk hA
      (fun a ha b hb => hleaf a (hAS ha) b (hAS hb))
    obtain ⟨m, hm, hr⟩ := core A' B hA'S hBS hs.2.2.1 hs.2.2.2.1 hBi hBk hvA' hB
    exact ⟨m + 1, by omega, Reach.cons hs hAS hr⟩
  · have := ih (S.erase v) (Finset.erase_ssubset hvS) (k' + 1) A B
      (fun x hx => Finset.mem_erase.mpr ⟨fun h => hA (h ▸ hx), hAS hx⟩)
      (fun x hx => Finset.mem_erase.mpr ⟨fun h => hB (h ▸ hx), hBS hx⟩) hAi hAk hBi hBk
    obtain ⟨m, hm, hr⟩ := this
    exact ⟨m, hm, hr.mono (Finset.erase_subset _ _)⟩

end aux

theorem proved : claim := by
  intro V _ _ H _ hac _ k A B hAi hAk hBi hBk
  obtain ⟨m, hm, f, h0, hn, hs, _⟩ := main H hac Finset.univ k A B (Finset.subset_univ _)
    (Finset.subset_univ _) hAi hAk hBi hBk
  exact ⟨m, f, by omega, h0, hn, hs⟩

end PaperAudit.C20
