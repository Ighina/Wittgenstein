"""Writes the Lean statement files Claims/<ID>.lean for the lean-target claims."""
import pathlib

OUT = pathlib.Path(r"C:\Users\Iacopo\Documents\Github\Wittgenstein\MATH_VERIFICATION\Paper\Paper\Audit\P0027OrchestrateMathV5Bal\Claims")
OUT.mkdir(parents=True, exist_ok=True)

D = {}
D["strong"] = """/-- Strong product (Definition 3, l. 68-74): distinct pairs, each coordinate equal or adjacent. -/
def strongProd {V W : Type} (G : SimpleGraph V) (H : SimpleGraph W) : SimpleGraph (V × W) :=
  SimpleGraph.fromRel fun a b => (a.1 = b.1 ∨ G.Adj a.1 b.1) ∧ (a.2 = b.2 ∨ H.Adj a.2 b.2)
"""
D["or"] = """/-- OR product (l. 78-84): distinct pairs adjacent in some coordinate. -/
def orProd {V W : Type} (G : SimpleGraph V) (H : SimpleGraph W) : SimpleGraph (V × W) :=
  SimpleGraph.fromRel fun a b => G.Adj a.1 b.1 ∨ H.Adj a.2 b.2
"""
D["strongPow"] = """/-- m-fold strong product G^{⊠m} on m-sequences (l. 76). -/
def strongPow {V : Type} (G : SimpleGraph V) (m : ℕ) : SimpleGraph (Fin m → V) :=
  SimpleGraph.fromRel fun x x' => ∀ i, x i = x' i ∨ G.Adj (x i) (x' i)
"""
D["orPow"] = """/-- m-fold OR product G^{∨m} on m-sequences (l. 86). -/
def orPow {V : Type} (G : SimpleGraph V) (m : ℕ) : SimpleGraph (Fin m → V) :=
  SimpleGraph.fromRel fun x x' => ∃ i, G.Adj (x i) (x' i)
"""
D["conf"] = """/-- f-confusion graph (Definition 1, l. 28). -/
def confusion {X Y Z : Type} (p : X → Y → ℝ) (f : X → Y → Z) : SimpleGraph X :=
  SimpleGraph.fromRel fun x x' => ∃ y, 0 < p x y * p x' y ∧ f x y ≠ f x' y
"""
D["confM"] = """/-- f-confusion graph over m instances G^{(m)} (l. 30). -/
def confusionM {X Y Z : Type} (p : X → Y → ℝ) (f : X → Y → Z) (m : ℕ) : SimpleGraph (Fin m → X) :=
  SimpleGraph.fromRel fun x x' => ∃ y : Fin m → Y,
    0 < ∏ i, p (x i) (y i) * p (x' i) (y i) ∧ ∃ j, f (x j) (y j) ≠ f (x' j) (y j)
"""
D["pmf"] = """/-- p is a joint p.m.f. on the finite alphabets (l. 5). -/
def IsPMF {X Y : Type} [Fintype X] [Fintype Y] (p : X → Y → ℝ) : Prop :=
  (∀ x y, 0 ≤ p x y) ∧ ∑ x, ∑ y, p x y = 1

/-- Assumption 1 (l. 104). -/
def Assumption1 {X Y : Type} (p : X → Y → ℝ) : Prop := ∀ x, ∃ y, 0 < p x y
"""
D["xi"] = """/-- Orthogonal rank ξ (Definition 4, l. 138): least d ≥ 1 admitting unit vectors in ℂ^d with
NON-adjacent distinct vertices orthogonal (the paper's convention, footnote 3). -/
noncomputable def orthRank {V : Type} (G : SimpleGraph V) : ℕ :=
  sInf {d : ℕ | 1 ≤ d ∧ ∃ φ : V → EuclideanSpace ℂ (Fin d),
    (∀ v, ‖φ v‖ = 1) ∧ ∀ u v, u ≠ v → ¬ G.Adj u v → inner ℂ (φ u) (φ v) = 0}
"""
D["cay"] = """/-- Cayley graph (Definition 6, l. 272, 299), additive: g ≠ h adjacent iff g - h ∈ S or h - g ∈ S. -/
def cay {Γ : Type} [AddGroup Γ] (S : Set Γ) : SimpleGraph Γ :=
  SimpleGraph.fromRel fun g h => g - h ∈ S
"""
D["c5"] = """/-- The pentagon C₅. -/
abbrev C5 : SimpleGraph (Fin 5) := SimpleGraph.cycleGraph 5
"""

FINITE_DEV = "alphabets are finite (`Fintype`), which the paper's 'discrete' with a p.m.f. summing to 1 is read as"
PROD_DEV = "m-fold products are written on `Fin m → V` rather than as iterated binary products (canonically isomorphic)"


def w(cid, head, verbatim, translation, deviations, defs, body):
    txt = f"""import Mathlib

/-!
Claim {cid} — {head}

Verbatim: "{verbatim}"

Translation: {translation}
Deviations from the paper: {deviations}
-/

namespace PaperAudit.{cid}

{"".join(D[k] + chr(10) for k in defs)}def claim : Prop :=
{body}

end PaperAudit.{cid}
"""
    (OUT / f"{cid}.lean").write_text(txt, encoding="utf-8")


w("C01", "Example (1), §II, paper lines 32-38.",
  "X and Y take values in {0,...,4} ... p_{XY}(x,y) = 1/10 if y = x or y = (x+1) mod 5, 0 otherwise. Suppose that Bob wishes to determine whether X = Y or X ≠ Y. ... It can be observed that this f-confusion graph is a pentagon (see Fig. 1).",
  "X = Y = Fin 5 (addition mod 5); f x y = decide (x = y); the pentagon is Mathlib's `cycleGraph 5` (i ~ j iff they differ by ±1 mod 5).",
  "none", ["conf"],
  """  confusion (fun (x y : Fin 5) => if y = x ∨ y = x + 1 then (1 / 10 : ℝ) else 0)
      (fun (x y : Fin 5) => decide (x = y)) = SimpleGraph.cycleGraph 5""")

w("C02", "Proposition 1, §III, paper line 90.", r"Proposition 1. \(G \boxtimes H = G \lor H\).",
  "Strong and OR products per Definition 3 (l. 68-84), as graphs on V × W; equality of SimpleGraphs.",
  "none", ["strong", "or"],
  "  ∀ (V W : Type) (G : SimpleGraph V) (H : SimpleGraph W), strongProd G H = orProd G H")

w("C03", "Proposition 2, §III, paper line 92.",
  r"Proposition 2. \(G \boxtimes (H_1 \cup H_1) = G \boxtimes H_1 \cup G \boxtimes H_1\).",
  "Graph union on a common vertex type is `⊔`.",
  "the printed statement repeats H_1 (a typo making it trivial); formalised as the intended distributive law with H_1, H_2 on a common vertex type W.",
  ["strong"],
  """  ∀ (V W : Type) (G : SimpleGraph V) (H₁ H₂ : SimpleGraph W),
    strongProd G (H₁ ⊔ H₂) = strongProd G H₁ ⊔ strongProd G H₂""")

w("C04", "Proposition 3 (equality), §III, paper line 94; proof App. A l. 376-381.",
  r"Proposition 3. \(\alpha(G \lor H) = \alpha(G)\alpha(H) \leq \alpha(G \boxtimes H)\).",
  "α is Mathlib's `indepNum`; this file is the equality α(G∨H) = α(G)α(H).",
  "graphs taken finite (`Fintype` vertex types), as throughout the paper (l. 142).", ["or"],
  """  ∀ (V W : Type) [Fintype V] [Fintype W] (G : SimpleGraph V) (H : SimpleGraph W),
    (orProd G H).indepNum = G.indepNum * H.indepNum""")

w("C05", "Proposition 3 (inequality), §III, paper line 94; proof App. A l. 383.",
  r"Proposition 3. \(\alpha(G \lor H) = \alpha(G)\alpha(H) \leq \alpha(G \boxtimes H)\).",
  "α is `indepNum`; this file is α(G)α(H) ≤ α(G⊠H).",
  "graphs taken finite.", ["strong"],
  """  ∀ (V W : Type) [Fintype V] [Fintype W] (G : SimpleGraph V) (H : SimpleGraph W),
    G.indepNum * H.indepNum ≤ (strongProd G H).indepNum""")

w("C06", "Proposition 4 (first inequality), §III, paper line 96.",
  r"Proposition 4. \(\chi(G \boxtimes H) \leq \chi(G \lor H) \leq \chi(G)\chi(H)\).",
  "χ is Mathlib's `chromaticNumber : ℕ∞`; this file is χ(G⊠H) ≤ χ(G∨H).", "graphs taken finite.",
  ["strong", "or"],
  """  ∀ (V W : Type) [Fintype V] [Fintype W] (G : SimpleGraph V) (H : SimpleGraph W),
    (strongProd G H).chromaticNumber ≤ (orProd G H).chromaticNumber""")

w("C07", "Proposition 4 (second inequality), §III, paper line 96.",
  r"Proposition 4. \(\chi(G \boxtimes H) \leq \chi(G \lor H) \leq \chi(G)\chi(H)\).",
  "χ is `chromaticNumber : ℕ∞`; this file is χ(G∨H) ≤ χ(G)χ(H).", "graphs taken finite.", ["or"],
  """  ∀ (V W : Type) [Fintype V] [Fintype W] (G : SimpleGraph V) (H : SimpleGraph W),
    (orProd G H).chromaticNumber ≤ G.chromaticNumber * H.chromaticNumber""")

PROP5 = r"Proposition 5. \(G^{\boxtimes m} \subseteq G^{(m)} \subseteq G^{\lor m}\) for \(m \geq 1\)."
w("C08", "Proposition 5 (lower inclusion), §IV, paper line 108.", PROP5,
  "⊆ (spanning subgraph) is `≤`; G = confusion p f, G^{(m)} = confusionM p f m. Assumption 1 (l. 104, standing) is a hypothesis.",
  f"{FINITE_DEV}; {PROD_DEV}.", ["strongPow", "conf", "confM", "pmf"],
  """  ∀ (X Y Z : Type) [Fintype X] [Fintype Y] (p : X → Y → ℝ) (f : X → Y → Z),
    IsPMF p → Assumption1 p → ∀ m : ℕ, 1 ≤ m → strongPow (confusion p f) m ≤ confusionM p f m""")

w("C09", "Proposition 5 (upper inclusion), §IV, paper line 108.", PROP5,
  "G^{(m)} ≤ G^{∨m}. Assumption 1 (standing, l. 104) included as a hypothesis.",
  f"{FINITE_DEV}; {PROD_DEV}.", ["orPow", "conf", "confM", "pmf"],
  """  ∀ (X Y Z : Type) [Fintype X] [Fintype Y] (p : X → Y → ℝ) (f : X → Y → Z),
    IsPMF p → Assumption1 p → ∀ m : ℕ, 1 ≤ m → confusionM p f m ≤ orPow (confusion p f) m""")

THM1 = r"Theorem 1. ... Assume \(G\) is nontrivial. (a) \(G^{(m)} = G^{\boxtimes m}\) for all \(m \in \mathbb{N}_{\geq 1}\) iff all \((x, x') \notin E(G)\) is due to condition C1. (b) \(G^{(m)} = G^{\lor m}\) for all \(m \in \mathbb{N}_{\geq 1}\) iff all \((x, x') \notin E(G)\) is due to condition C2."
w("C11", "Theorem 1 (a), §IV, paper lines 121-123; proof App. B-B l. 400-424.", THM1,
  "nontrivial = neither edgeless (⊥) nor complete (⊤) (l. 112). The non-edges (x,x') range over distinct non-adjacent pairs (l. 114). C1 (l. 116): no y with p(x,y)p(x',y) > 0. Assumption 1 (standing) is a hypothesis.",
  f"{FINITE_DEV}; {PROD_DEV}.", ["strongPow", "conf", "confM", "pmf"],
  """  ∀ (X Y Z : Type) [Fintype X] [Fintype Y] (p : X → Y → ℝ) (f : X → Y → Z),
    IsPMF p → Assumption1 p → confusion p f ≠ ⊥ → confusion p f ≠ ⊤ →
    ((∀ m : ℕ, 1 ≤ m → confusionM p f m = strongPow (confusion p f) m) ↔
      ∀ x x' : X, x ≠ x' → ¬ (confusion p f).Adj x x' → ¬ ∃ y, 0 < p x y * p x' y)""")

w("C12", "Theorem 1 (b), §IV, paper lines 121-124; proof App. B-B l. 400-424.", THM1,
  "C2 (l. 117): some y with p(x,y)p(x',y) > 0, and f(x,y) = f(x',y) for all such y. Otherwise as C11.",
  f"{FINITE_DEV}; {PROD_DEV}.", ["orPow", "conf", "confM", "pmf"],
  """  ∀ (X Y Z : Type) [Fintype X] [Fintype Y] (p : X → Y → ℝ) (f : X → Y → Z),
    IsPMF p → Assumption1 p → confusion p f ≠ ⊥ → confusion p f ≠ ⊤ →
    ((∀ m : ℕ, 1 ≤ m → confusionM p f m = orPow (confusion p f) m) ↔
      ∀ x x' : X, x ≠ x' → ¬ (confusion p f).Adj x x' →
        (∃ y, 0 < p x y * p x' y) ∧ ∀ y, 0 < p x y * p x' y → f x y = f x' y)""")

THM2 = r"Theorem 2. Let \(G\) be a finite simple graph. Then (a) There exists a function \(f\) and a joint pmf \(p_{XY}(x, y)\) s.t. the \(f\)-confusion graph over m-instances is \(G^{\boxtimes m}\). (b) There exists a function \(g\) and a joint pmf \(p_{XY}(x, y)\) s.t. the \(g\)-confusion graph over m-instances is \(G^{\lor m}\)."
w("C13", "Theorem 2 (a), §IV, paper lines 130-131; proof App. B-C l. 385-387.", THM2,
  "X = V(G); the finite alphabet Y is `Fin n` (any finite Y is equivalent); the codomain Z is any type; 'for m-instances' read as for every m ≥ 1. The pmf must satisfy the standing Assumption 1 (l. 104).",
  f"V(G) nonempty (a p.m.f. on an empty alphabet does not exist); {FINITE_DEV}; {PROD_DEV}.",
  ["strongPow", "confM", "pmf"],
  """  ∀ (V : Type) [Fintype V] [Nonempty V] (G : SimpleGraph V),
    ∃ (n : ℕ) (Z : Type) (p : V → Fin n → ℝ) (f : V → Fin n → Z),
      IsPMF p ∧ Assumption1 p ∧ ∀ m : ℕ, 1 ≤ m → confusionM p f m = strongPow G m""")

w("C14", "Theorem 2 (b), §IV, paper lines 130-132; proof App. B-C l. 389-398.", THM2,
  "As C13 with the OR power.",
  f"V(G) nonempty; {FINITE_DEV}; {PROD_DEV}.", ["orPow", "confM", "pmf"],
  """  ∀ (V : Type) [Fintype V] [Nonempty V] (G : SimpleGraph V),
    ∃ (n : ℕ) (Z : Type) (p : V → Fin n → ℝ) (g : V → Fin n → Z),
      IsPMF p ∧ Assumption1 p ∧ ∀ m : ℕ, 1 ≤ m → confusionM p g m = orPow G m""")

w("C15", "Proof of Theorem 2(a), App. B-C, paper lines 385-387 (construction).",
  r"Let \( \mathcal{X} = V(G) \) and \( \mathcal{Y} = E(G) \). Choose any distribution \( p_{XY} \) s.t. \( p_{XY}(x, y) > 0 \) if and only if vertex \( x \) is incident with edge \( y \). Then, we set \( f(x, y) = x \). ... By Theorem 1, we have that \( G^{(m)} = G^{\boxtimes m} \) for \( m \ge 1 \).",
  "Y = G.edgeSet (as a subtype of Sym2 V); 'x incident with y' is `x ∈ (y : Sym2 V)`; f x y = x.",
  f"{FINITE_DEV}; {PROD_DEV}.", ["strongPow", "confM", "pmf"],
  """  ∀ (V : Type) [Fintype V] [DecidableEq V] (G : SimpleGraph V) [DecidableRel G.Adj]
    (p : V → G.edgeSet → ℝ), IsPMF p → (∀ x e, 0 < p x e ↔ x ∈ (e : Sym2 V)) →
      ∀ m : ℕ, 1 ≤ m → confusionM p (fun x _ => x) m = strongPow G m""")

w("C16", "Proposition 6, §V, paper line 144; proof App. C-A l. 430-432.",
  r"Proposition 6. If \(G \subseteq H\), then \(\xi(H) \leq \xi(G)\).",
  "ξ = `orthRank` (paper convention: non-adjacent ⇒ orthogonal); ⊆ is `≤`.", "graphs taken finite.", ["xi"],
  "  ∀ (V : Type) [Fintype V] (G H : SimpleGraph V), G ≤ H → orthRank H ≤ orthRank G")

PROP7 = r"Proposition 7. \(\xi(G \lor H)\leq \xi(G \boxtimes H) \leq \xi(G)\xi(H)\)."
w("C17", "Proposition 7 (first inequality), §V, paper line 146; proof App. C-B l. 436.", PROP7,
  "ξ = `orthRank`.", "graphs taken finite.", ["strong", "or", "xi"],
  """  ∀ (V W : Type) [Fintype V] [Fintype W] (G : SimpleGraph V) (H : SimpleGraph W),
    orthRank (orProd G H) ≤ orthRank (strongProd G H)""")

w("C18", "Proposition 7 (second inequality), §V, paper line 146; proof App. C-B l. 438-445.", PROP7,
  "ξ = `orthRank`.", "graphs taken finite.", ["strong", "xi"],
  """  ∀ (V W : Type) [Fintype V] [Fintype W] (G : SimpleGraph V) (H : SimpleGraph W),
    orthRank (strongProd G H) ≤ orthRank G * orthRank H""")

w("C19", "Proposition 8, §V, paper line 148.", r"Proposition 8. \(\xi(G) \leq \chi(G)\).",
  "ξ = `orthRank` (Definition 4: non-adjacent vertices get orthogonal vectors), cast to ℕ∞; χ = `chromaticNumber`.",
  "graphs taken finite (l. 142).", ["xi"],
  "  ∀ (V : Type) [Fintype V] (G : SimpleGraph V), (orthRank G : ℕ∞) ≤ G.chromaticNumber")

w("C30", "§VI proof of Claim 3, paper line 276.",
  r"Since \( C_{5} = Cay(\mathbb{Z}_{5}, \{ x \in \mathbb{Z}_{5} : x \geq 4 \}) \)",
  "ℤ₅ = Fin 5 with addition mod 5; 'x ≥ 4' compares the representative in {0,…,4} (l. 234, 270); C₅ = `cycleGraph 5`.",
  "none", ["cay"],
  "  SimpleGraph.cycleGraph 5 = cay {x : Fin 5 | 4 ≤ x.val}")

w("C31", "§VI proof of Claim 3, paper line 276.",
  r"\( C_{5} \vee C_{5} \) can also be written as \( C_{5} \vee C_{5} = Cay(\mathbb{Z}_{5}^{\times 2}, T) \) where \( T = \{ x \in \mathbb{Z}_{5}^{\times 2} : x_{1} \geq 4 \text{ or } x_{2} \geq 4 \} \).",
  "ℤ₅^{×2} = Fin 5 × Fin 5.", "none", ["or", "cay", "c5"],
  "  orProd C5 C5 = cay {x : Fin 5 × Fin 5 | 4 ≤ x.1.val ∨ 4 ≤ x.2.val}")

w("C32", "§VI proof of Claim 3, paper line 274.",
  r"notice that \( H_{5}^{2}(4) = Cay(\mathbb{Z}_{5}^{\times 2}, S) \) where \( S = \{ x \in \mathbb{Z}_{5}^{\times 2} : x_{1} + x_{2} \geq 4 \} \). Since \( x_{1} \geq 4 \) or \( x_{2} \geq 4 \) implies \( x_{1} + x_{2} \geq 4 \), we have \( E(C_{5} \vee C_{5}) \subseteq E(H_{5}^{2}(4)) \).",
  "Sum taken in ℕ (l. 270). E(A) ⊆ E(B) on the same vertex set is `A ≤ B`.", "none", ["or", "cay", "c5"],
  "  orProd C5 C5 ≤ cay {x : Fin 5 × Fin 5 | 4 ≤ x.1.val + x.2.val}")

w("C33", "§VI, equation (6), paper lines 254-256 (concluded at l. 274).",
  r"Note \( V(C_{5} \vee C_{5}) = V(H_{5}^{2}(4)) = \mathbb{Z}_{5}^{\times 2} \). Thus, we conclude that ... H_{5}^{2}(4) \subseteq C_{5} \vee C_{5}. (6)",
  "⊆ = spanning subgraph (l. 59) = `≤`; H_5^2(4) as in C32.", "none", ["or", "cay", "c5"],
  "  cay {x : Fin 5 × Fin 5 | 4 ≤ x.1.val + x.2.val} ≤ orProd C5 C5")

w("C34", "§VI proof of R_quantum(g), paper line 302.",
  r"We have \( C_{5}^{\vee m} = \overline{C_{5}^{\boxtimes m}} = C_{5}^{\boxtimes m} \), and in particular \( C_{5}^{\vee 2} = C_{5}^{\boxtimes 2} \).",
  "'=' read as graph isomorphism (`≃g`), since the step rests on C₅ being self-complementary (l. 224); literal equality would already fail at m = 1.",
  f"{PROD_DEV}; m ≥ 1.", ["strongPow", "orPow", "c5"],
  """  ∀ m : ℕ, 1 ≤ m →
    Nonempty (orPow C5 m ≃g (strongPow C5 m)ᶜ) ∧ Nonempty ((strongPow C5 m)ᶜ ≃g strongPow C5 m)""")

print("written", sorted(p.name for p in OUT.glob("*.lean")))
