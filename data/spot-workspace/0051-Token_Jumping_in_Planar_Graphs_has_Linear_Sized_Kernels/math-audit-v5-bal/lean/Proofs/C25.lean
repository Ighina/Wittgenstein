import Mathlib

/-!
Claim C25 — proof of Claim 6, paper line 92.

Verbatim: "Now \( |J_s \cup J_t \cup J_m| \leq |J_s| + |J_t| + |J_m| \leq 26k + 26k + k = 53k \).
Thus, \( |V(G')| \leq |X| + |C_1| + |J_s \cup J_t \cup J_m| + |C_3| \leq 2k + 4k + 53k + 8k
= 67k. \)"

Translation: the arithmetic of line 92 with its premises, over ℕ: js = |J_s|, jt = |J_t|,
jm = |J_m|, u = |J_s ∪ J_t ∪ J_m|, x = |X|, c₁ = |C_1|, c₃ = |C_3|, with |J_s|, |J_t| ≤ 26k
(l. 87–89), |J_m| = k (l. 78), u ≤ js + jt + jm (union bound), |X| ≤ 2k (l. 11), |C_1| < 4k (l. 25),
|C_3| ≤ 8k (Claim 2). Conclusion: u ≤ 53k and x + c₁ + u + c₃ ≤ 67k.
Deviations from the paper: the vertex-accounting step |V(G')| ≤ |X| + |C_1| + |J_s ∪ J_t ∪ J_m| +
|C_3| depends on the plane-embedding-defined sets J_s, J_t, N^Int and is reviewed informally as
claim C24; only the arithmetic is formalised here.
-/

namespace PaperAudit.C25

def claim : Prop :=
  ∀ js jt jm u x c₁ c₃ k : ℕ,
    js ≤ 26 * k → jt ≤ 26 * k → jm = k → u ≤ js + jt + jm →
    x ≤ 2 * k → c₁ < 4 * k → c₃ ≤ 8 * k →
    u ≤ 53 * k ∧ x + c₁ + u + c₃ ≤ 67 * k

end PaperAudit.C25

-- ==== FROZEN STATEMENT ABOVE (byte-identical to Claims/C25.lean): DO NOT EDIT ====

namespace PaperAudit.C25

-- Helper lemmas may go here. Finish with EXACTLY ONE of:
--   theorem proved  : claim   := by ...
--   theorem refuted : ¬ claim := by ...
-- Optional extras, reported but never a substitute for the two above:
--   theorem nonvacuous : <the hypotheses of `claim` are jointly satisfiable> := ...
--   theorem repaired   : <claim with the missing hypothesis added>          := ...

theorem proved : claim := by
  intro js jt jm u x c₁ c₃ k h1 h2 h3 h4 h5 h6 h7
  constructor <;> omega

end PaperAudit.C25
