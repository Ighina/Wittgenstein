import Mathlib

/-!
Claim C28 — Claim 4.10, §4.2, paper lines 393–405.

Verbatim (l. 393): "we can partition the vertices of Bx into two disjoint vertical paths
P1x = (ux_sx, …, ux_tx) and P2x = (vx_σx, …, vx_τx) such that sx ≤ σx. We now define ≺x such
that uxi ≺x vxi for sx ≤ i ≤ max{tx, τx} and αi ≺x βj with sx ≤ i ≤ j ≤ max{tx, τx} and
α, β ∈ {ux, vx}. We assign all edges induced by Bx to queue Qb."
Verbatim (l. 395): "(≺x, Qb) is a 1-queue layout of the subgraph of G induced by Bx."

Translation: a vertex of the bag is a pair `(k, p)`: `k` its BFS layer, `p = 0` for P1
(u-path), `p = 1` for P2 (v-path). ≺x is lexicographic on (layer, path), i.e. by layer and
u before v within a layer (the reading of l. 393 consistent with "uxi ≺x vxi"). The bag
induces an *acyclic* bipod (Lemma 3.3, Theorem 3.4): its edges are the path edges between
consecutive layers of the same path and the single root edge (u_s, v_σ) of Definition 3.2 P2b
(no other edge between the paths; a vertical path has no chords since BFS edges span ≤ 1
layer). Nesting is a ≺ c ≺ d ≺ b for edges (a,b), (c,d).
Deviations from the paper: `σ ≤ s + 1` — the root edge (u_s, v_σ) is an edge of a
BFS-layered graph, so its layers differ by at most one (l. 121); `s ≤ σ` is the paper's
w.l.o.g. (l. 393).
-/

namespace PaperAudit.C28

/-- Vertex `v = (layer, path)` belongs to the bag. -/
def mem (s t σ τ : ℕ) (v : ℕ × ℕ) : Prop :=
  (v.2 = 0 ∧ s ≤ v.1 ∧ v.1 ≤ t) ∨ (v.2 = 1 ∧ σ ≤ v.1 ∧ v.1 ≤ τ)

/-- Edges of the acyclic bipod: path edges plus the root edge (u_s, v_σ). -/
def edge (s t σ τ : ℕ) (a b : ℕ × ℕ) : Prop :=
  mem s t σ τ a ∧ mem s t σ τ b ∧
    ((a.2 = b.2 ∧ (b.1 = a.1 + 1 ∨ a.1 = b.1 + 1)) ∨
      (a = (s, 0) ∧ b = (σ, 1)) ∨ (a = (σ, 1) ∧ b = (s, 0)))

/-- The order ≺x: by layer, then u-path before v-path. -/
def prec (a b : ℕ × ℕ) : Prop := a.1 < b.1 ∨ (a.1 = b.1 ∧ a.2 < b.2)

def claim : Prop :=
  ∀ s t σ τ : ℕ, s ≤ σ → σ ≤ s + 1 →
    ∀ a b c d : ℕ × ℕ, edge s t σ τ a b → edge s t σ τ c d →
      ¬ (prec a c ∧ prec c d ∧ prec d b)

end PaperAudit.C28

-- ==== FROZEN STATEMENT ABOVE (byte-identical to Claims/C28.lean): DO NOT EDIT ====

namespace PaperAudit.C28

-- Helper lemmas may go here. Finish with EXACTLY ONE of:
--   theorem proved  : claim   := by ...
--   theorem refuted : ¬ claim := by ...
-- Optional extras, reported but never a substitute for the two above:
--   theorem nonvacuous : <the hypotheses of `claim` are jointly satisfiable> := ...
--   theorem repaired   : <claim with the missing hypothesis added>          := ...

theorem proved : claim := by
  intro s t σ τ h1 h2 a b c d hab hcd ⟨p1, p2, p3⟩
  obtain ⟨a1, a2⟩ := a
  obtain ⟨b1, b2⟩ := b
  obtain ⟨c1, c2⟩ := c
  obtain ⟨d1, d2⟩ := d
  simp only [edge, mem, prec, Prod.mk.injEq] at *
  omega

end PaperAudit.C28
