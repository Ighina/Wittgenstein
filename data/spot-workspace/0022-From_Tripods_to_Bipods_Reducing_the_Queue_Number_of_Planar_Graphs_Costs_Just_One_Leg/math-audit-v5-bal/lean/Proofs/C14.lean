import Mathlib

/-!
Claim C14 — Lemma 3.7 (Dujmović, Joret, Micek, Morin, Ueckerdt, Wood), §3.3, paper line 251.

Verbatim: "Let G = (V_G, E_G) be a graph such that there exists an H-partition (H, B) of G
with layered width ℓ with respect to a BFS-layering L = (L_0, L_1, …) and H = (V_H, E_H).
Then, G is a subgraph of K_ℓ ⊠ P ⊠ H for a path P."

Translation:
* H-partition (l. 111): a map `bag : V → W` (each vertex in exactly one bag B_x); every edge
  is intra-bag or joins bags adjacent in H.
* BFS-layering (l. 121): L_i = {v | G.dist r v = i} for a specified root r.
* layered width ℓ (l. 121): |B_x ∩ L_i| ≤ ℓ for all x, i (`Nat.card` of the subtype).
* strong product (l. 99): `strongProd G H` — distinct pairs whose coordinates are each equal
  or adjacent (the three cases of l. 99); built with `SimpleGraph.fromRel`.
* K_ℓ = complete graph `⊤` on `Fin ℓ`; P = `SimpleGraph.pathGraph n` for some n;
  K_ℓ ⊠ P ⊠ H is `(K_ℓ ⊠ P) ⊠ H` as in the proof (l. 257–259).
* "G is a subgraph of X" = there is an injective map V → V(X) sending edges to edges.
Deviations from the paper: `G.Connected` — a BFS-layering partitions V_G only if every vertex
is at finite distance from r (implicit in l. 121); `V` finite.
-/

namespace PaperAudit.C14

/-- Strong product of simple graphs (paper l. 99). -/
def strongProd {α β : Type} (G : SimpleGraph α) (H : SimpleGraph β) : SimpleGraph (α × β) :=
  SimpleGraph.fromRel (fun p q => (p.1 = q.1 ∨ G.Adj p.1 q.1) ∧ (p.2 = q.2 ∨ H.Adj p.2 q.2))

def claim : Prop :=
  ∀ (V W : Type) [Fintype V] (G : SimpleGraph V) (H : SimpleGraph W)
    (bag : V → W) (r : V) (ℓ : ℕ),
    G.Connected →
    (∀ u v, G.Adj u v → bag u = bag v ∨ H.Adj (bag u) (bag v)) →
    (∀ (x : W) (i : ℕ), Nat.card {v : V // bag v = x ∧ G.dist r v = i} ≤ ℓ) →
    ∃ (n : ℕ) (f : V → (Fin ℓ × Fin n) × W), Function.Injective f ∧
      ∀ u v, G.Adj u v →
        (strongProd (strongProd (⊤ : SimpleGraph (Fin ℓ)) (SimpleGraph.pathGraph n)) H).Adj
          (f u) (f v)

end PaperAudit.C14

-- ==== FROZEN STATEMENT ABOVE (byte-identical to Claims/C14.lean): DO NOT EDIT ====

namespace PaperAudit.C14

-- Helper lemmas none.
theorem proved : claim := by
--   theorem proved : claim := by
  intro V W _ G H bag r ℓ hconn hbag hcard
  classical
  have hemb : ∀ (x : W) (i : ℕ), Nonempty ({v : V // bag v = x ∧ G.dist r v = i} ↪ Fin ℓ) := by
    intro x i
    apply Function.Embedding.nonempty_of_card_le
    have := hcard x i
    rw [Nat.card_eq_fintype_card] at this
    simpa using this
  let emb' := fun x i => Classical.choice (hemb x i)
  let n : ℕ := Finset.univ.sup (fun v => G.dist r v) + 1
  have hn : ∀ v, G.dist r v < n := fun v =>
    Nat.lt_succ_of_le (Finset.le_sup (f := fun v => G.dist r v) (Finset.mem_univ v))
  let k : V → Fin ℓ := fun v => emb' (bag v) (G.dist r v) ⟨v, rfl, rfl⟩
  have hk : ∀ u v, bag u = bag v → G.dist r u = G.dist r v → k u = k v → u = v := by
    intro u v h3 h2 h1
    have tr : ∀ x i (hx : bag u = x) (hi : G.dist r u = i),
        emb' x i ⟨u, hx, hi⟩ = k u := by
      intro x i hx hi
      subst hx hi
      rfl
    have := (emb' (bag v) (G.dist r v)).injective
      (a₁ := ⟨u, h3, h2⟩) (a₂ := ⟨v, rfl, rfl⟩)
      (by rw [tr (bag v) (G.dist r v) h3 h2]; exact h1)
    exact congrArg Subtype.val this
  let f : V → (Fin ℓ × Fin n) × W := fun v => ((k v, ⟨G.dist r v, hn v⟩), bag v)
  have hinj : Function.Injective f := by
    intro u v h
    simp only [f, Prod.mk.injEq, Fin.mk.injEq] at h
    obtain ⟨⟨h1, h2⟩, h3⟩ := h
    exact hk u v h3 h2 h1
  refine ⟨n, f, hinj, ?_⟩
  intro u v huv
  have hne : f u ≠ f v := fun h => G.ne_of_adj huv (hinj h)
  have hd : G.dist r u ≤ G.dist r v + 1 ∧ G.dist r v ≤ G.dist r u + 1 := by
    have e : G.dist u v = 1 := SimpleGraph.dist_eq_one_iff_adj.mpr huv
    have t1 := hconn.dist_triangle (u := r) (v := u) (w := v)
    have t2 := hconn.dist_triangle (u := r) (v := v) (w := u)
    rw [SimpleGraph.dist_comm (u := v) (v := u)] at t2
    omega
  unfold strongProd
  rw [SimpleGraph.fromRel_adj]
  refine ⟨hne, Or.inl ⟨?_, hbag u v huv⟩⟩
  by_cases hq : (k u, (⟨G.dist r u, hn u⟩ : Fin n)) = (k v, ⟨G.dist r v, hn v⟩)
  · exact Or.inl hq
  · right
    rw [SimpleGraph.fromRel_adj]
    refine ⟨hq, Or.inl ⟨?_, ?_⟩⟩
    · by_cases h : k u = k v
      · exact Or.inl h
      · exact Or.inr (by simpa using h)
    · by_cases h : G.dist r u = G.dist r v
      · exact Or.inl (Fin.ext h)
      · right
        rw [SimpleGraph.pathGraph_adj]
        show G.dist r u + 1 = G.dist r v ∨ G.dist r v + 1 = G.dist r u
        omega

end PaperAudit.C14
