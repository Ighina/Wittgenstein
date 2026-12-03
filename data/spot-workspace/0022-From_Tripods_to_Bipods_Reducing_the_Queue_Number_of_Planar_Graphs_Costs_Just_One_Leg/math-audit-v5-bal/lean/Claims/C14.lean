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
