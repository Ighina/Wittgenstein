"""Generates audit/claims.json (raw strings keep the paper's LaTeX backslashes verbatim)."""
import json, pathlib

L, I, C, P = "lean", "informal", "citation", "python"
A1 = "stated: Assumption 1, forall x exists y p(x,y)>0 (l. 104)"
claims = []


def c(cid, label, typ, loc, sl, pl, kq, rest, assm, defs, dep, cited, strat, form, note, tgt, err):
    claims.append(dict(claim_id=cid, label=label, type=typ, location=loc, statement_lines=sl,
                       proof_lines=pl, key_quote=kq, restatement=rest, assumptions=assm,
                       definitions=defs, depends_on=dep, cited_results=cited, proof_strategy=strat,
                       formalizable=form, formalizability_note=note, verification_target=tgt,
                       error_potential=err))


c("C01", "Example (1): pentagon confusion graph", "EQUATION", "Sec. II example", [32, 38], None,
  "It can be observed that this f-confusion graph is a pentagon (see Fig. 1).",
  "X=Y={0..4}, p(x,y)=1/10 if y=x or y=x+1 mod 5 else 0, f(x,y)=[x=y]. The f-confusion graph is the 5-cycle 0-1-2-3-4-0.",
  ["stated: pmf (1) l. 34-36"], ["f-confusion graph, l. 28"], [], [], "direct check of pairs",
  "YES", "", L, ["wrong edge set"])
c("C02", "Proposition 1", "PROPOSITION", "Sec. III", [90, 90], None,
  r"Proposition 1. \(G \boxtimes H = G \lor H\).",
  "For all simple graphs G, H: the strong product G⊠H equals the OR product G∨H (as graphs on V(G)×V(H)).",
  ["stated: G,H simple graphs (l. 88)"], ["strong product l. 68-74", "OR product l. 78-84"], [], [],
  "none given (claimed known, 'proved in Appendix A')", "YES", "", L,
  ["equality instead of inclusion G⊠H ⊆ G∨H"])
c("C03", "Proposition 2", "PROPOSITION", "Sec. III", [92, 92], None,
  r"Proposition 2. \(G \boxtimes (H_1 \cup H_1) = G \boxtimes H_1 \cup G \boxtimes H_1\).",
  "Printed with H_1 twice (trivial). Intended reading: G⊠(H1∪H2) = (G⊠H1) ∪ (G⊠H2) for graphs H1,H2 on a common vertex set.",
  ["stated: simple graphs (l. 88)"], ["graph union l. 59"], [], [], "none given",
  "PARTIALLY", "Printed statement has a typo (H_1 twice); formalised as the intended H1, H2 version on a common vertex type.", L,
  ["typo H_1 for H_2"])
c("C04", "Proposition 3 (equality)", "PROPOSITION", "Sec. III / App. A", [94, 94], [376, 381],
  r"\alpha(G \lor H) = \alpha(G)\alpha(H)",
  "For finite simple graphs G,H: α(G∨H) = α(G)·α(H).", ["finite graphs"], ["α l. 59"], [], [],
  "product of independent sets; projections of an independent set of G∨H are independent", "YES", "", L, [])
c("C05", "Proposition 3 (inequality)", "PROPOSITION", "Sec. III / App. A", [94, 94], [383, 383],
  r"\alpha(G)\alpha(H) \leq \alpha(G \boxtimes H)",
  "For finite simple graphs G,H: α(G)·α(H) ≤ α(G⊠H).", ["finite graphs"], ["α l. 59"], [], [],
  "product of independent sets is independent in G⊠H", "YES", "", L, [])
c("C06", "Proposition 4 (first inequality)", "PROPOSITION", "Sec. III", [96, 96], None,
  r"\chi(G \boxtimes H) \leq \chi(G \lor H)",
  "For finite simple graphs G,H: χ(G⊠H) ≤ χ(G∨H).", ["finite graphs"], ["χ l. 59"], [], [],
  "G⊠H ⊆ G∨H", "YES", "", L, [])
c("C07", "Proposition 4 (second inequality)", "PROPOSITION", "Sec. III", [96, 96], None,
  r"\chi(G \lor H) \leq \chi(G)\chi(H)",
  "For finite simple graphs G,H: χ(G∨H) ≤ χ(G)·χ(H).", ["finite graphs"], ["χ l. 59"], [], [],
  "product colouring", "YES", "", L, [])
c("C08", "Proposition 5 (lower inclusion)", "PROPOSITION", "Sec. IV", [106, 110], None,
  r"G^{\boxtimes m} \subseteq G^{(m)}",
  "For every pmf satisfying Assumption 1 and every f, and m ≥ 1: G^{⊠m} is a spanning subgraph of G^{(m)}.",
  [A1, "stated: m ≥ 1"], ["G^(m) l. 30"], [], [], "Appendix B-A (not in this copy)", "YES", "", L,
  ["needs Assumption 1 for coordinates with x_i = x'_i"])
c("C09", "Proposition 5 (upper inclusion)", "PROPOSITION", "Sec. IV", [106, 110], None,
  r"G^{(m)} \subseteq G^{\lor m}",
  "For every pmf and f, and m ≥ 1: G^{(m)} is a spanning subgraph of G^{∨m}.",
  [A1, "stated: m ≥ 1"], ["G^(m) l. 30"], [], [], "a coordinate where f differs is an edge of G", "YES", "", L, [])
c("C10", "Trivial cases (edgeless / complete G)", "DERIVATION", "Sec. IV", [112, 112], None,
  r"If \(G\) is edge-less, i.e. \(G\) is a set of isolated vertices",
  "If G is edgeless then G^{∨m}, hence G^{(m)}, is edgeless; if G is complete then G^{⊠m}, hence G^{(m)}, is complete.",
  [A1], [], ["C08", "C09"], [], "sandwich of Prop. 5", "YES", "", I, [])
c("C11", "Theorem 1 (a)", "THEOREM", "Sec. IV / App. B-B", [121, 123], [400, 424],
  r"(a) \(G^{(m)} = G^{\boxtimes m}\) for all \(m \in \mathbb{N}_{\geq 1}\) iff all \((x, x') \notin E(G)\) is due to condition C1.",
  "Let f, p (Assumption 1), G nontrivial. Then [∀ m ≥ 1, G^{(m)} = G^{⊠m}] iff every distinct non-adjacent pair (x,x') satisfies C1 (no y with p(x,y)p(x',y) > 0).",
  [A1, "stated: G nontrivial (l. 121)"], ["C1 l. 116"], ["C08", "C09"], [],
  "⇒: an edge in one coordinate plus a C2 non-edge in another gives an edge of G^(2) not in G⊠2; ⇐: a C1 coordinate kills every y",
  "YES", "", L, ["mislabelled directions in appendix proof"])
c("C12", "Theorem 1 (b)", "THEOREM", "Sec. IV / App. B-B", [121, 124], [400, 424],
  r"(b) \(G^{(m)} = G^{\lor m}\) for all \(m \in \mathbb{N}_{\geq 1}\) iff all \((x, x') \notin E(G)\) is due to condition C2.",
  "Let f, p (Assumption 1), G nontrivial. Then [∀ m ≥ 1, G^{(m)} = G^{∨m}] iff every distinct non-adjacent pair satisfies C2 (some y with p(x,y)p(x',y)>0, and f agrees for all such y).",
  [A1, "stated: G nontrivial (l. 121)"], ["C2 l. 117"], ["C08", "C09"], [],
  "⇒: m=2 with an edge coordinate and the non-edge coordinate; ⇐: choose y_i coordinatewise",
  "YES", "", L, ["proof text proves the inclusion labelled the other way"])
c("C13", "Theorem 2 (a)", "THEOREM", "Sec. IV / App. B-C", [130, 131], [385, 387],
  r"(a) There exists a function \(f\) and a joint pmf \(p_{XY}(x, y)\) s.t. the \(f\)-confusion graph over m-instances is \(G^{\boxtimes m}\).",
  "For every finite simple graph G (nonempty vertex set) there are finite Y, Z, a pmf p on V(G)×Y (with Assumption 1) and f with G^{(m)} = G^{⊠m} for all m ≥ 1.",
  ["stated: G finite simple (l. 130)", "implicit: V(G) nonempty", A1], [], ["C11"], [],
  "construction Y=E(G), p>0 iff x incident with y, f(x,y)=x; then Theorem 1(a)", "YES",
  "Requires pmf to satisfy Assumption 1 (standing).", L, ["construction fails for isolated vertices"])
c("C14", "Theorem 2 (b)", "THEOREM", "Sec. IV / App. B-C", [130, 132], [389, 398],
  r"(b) There exists a function \(g\) and a joint pmf \(p_{XY}(x, y)\) s.t. the \(g\)-confusion graph over m-instances is \(G^{\lor m}\).",
  "For every finite simple graph G (nonempty) there are finite Y, Z, a pmf p (Assumption 1) and g with G^{(m)} = G^{∨m} for all m ≥ 1.",
  ["stated: G finite simple", "implicit: V(G) nonempty", A1], [], ["C12"], [],
  "Y = 2-subsets of V, p>0 iff x ∈ y, g = x on edges, 1 off edges; then Theorem 1(b)", "YES", "", L, [])
c("C15", "Proof of Theorem 2(a): construction", "PROOF_STEP", "App. B-C", [385, 387], None,
  r"Choose any distribution \( p_{XY} \) s.t. \( p_{XY}(x, y) > 0 \) if and only if vertex \( x \) is incident with edge \( y \).",
  "For every finite simple graph G and every pmf p on V×E(G) with p(x,e)>0 iff x ∈ e, with f(x,y)=x: the f-confusion graph over m instances equals G^{⊠m} for all m ≥ 1.",
  ["construction as stated"], [], ["C11"], [], "Theorem 1(a) after checking all non-edges are C1",
  "YES", "", L, ["Assumption 1 fails when G has isolated vertices; Theorem 1 also needs G nontrivial"])
c("C16", "Proposition 6", "PROPOSITION", "Sec. V / App. C-A", [144, 144], [430, 432],
  r"Proposition 6. If \(G \subseteq H\), then \(\xi(H) \leq \xi(G)\).",
  "For finite graphs G ≤ H on the same vertex set, ξ(H) ≤ ξ(G) (ξ = orthogonal rank, non-adjacent ⇒ orthogonal).",
  ["finite"], ["ξ l. 138"], [], [], "an orthogonal representation of G is one of H", "YES", "", L, [])
c("C17", "Proposition 7 (first inequality)", "PROPOSITION", "Sec. V / App. C-B", [146, 146], [436, 436],
  r"\xi(G \lor H)\leq \xi(G \boxtimes H)", "For finite G,H: ξ(G∨H) ≤ ξ(G⊠H).", ["finite"], ["ξ"],
  ["C16"], [], "Prop. 6 with G⊠H ⊆ G∨H", "YES", "", L, [])
c("C18", "Proposition 7 (second inequality)", "PROPOSITION", "Sec. V / App. C-B", [146, 146], [438, 445],
  r"\xi(G \boxtimes H) \leq \xi(G)\xi(H)", "For finite G,H: ξ(G⊠H) ≤ ξ(G)·ξ(H).", ["finite"], ["ξ"],
  [], [], "tensor product of orthogonal representations", "YES", "", L, [])
c("C19", "Proposition 8", "PROPOSITION", "Sec. V", [148, 148], None,
  r"Proposition 8. \(\xi(G) \leq \chi(G)\).",
  "For every finite simple graph G: ξ(G) ≤ χ(G), with ξ in the paper's convention (non-adjacent ⇒ orthogonal).",
  ["finite"], ["ξ l. 138", "χ l. 59"], [], [], "no proof in this copy (Appendix C)", "YES", "", L,
  ["convention: with non-adjacent⇒orthogonal the natural bound is ξ(G) ≤ χ(Ḡ)"])
c("C20", "Proposition 9", "PROPOSITION", "Sec. V / App. D-B", [160, 162], [522, 527],
  "**Proposition 9.** If G ⊆ H, then ϑ(G) ≥ ϑ(H).",
  "If G is a spanning subgraph of H then ϑ(G) ≥ ϑ(H).", [], ["ϑ Def. 5 l. 154"], [], [],
  "an orthogonal representation of G is one of H", "PARTIALLY",
  "Lovász number needs min over complex orthogonal representations and handles; not in Mathlib.", I, [])
c("C21", "Lemma 1", "LEMMA", "Sec. V", [164, 164], None, "**Lemma 1** (from [19]). α(G) ≤ ϑ(G)",
  "α(G) ≤ ϑ(G).", [], ["ϑ"], [], ["[19] Lovász 1979"], "cited", "NO", "ϑ not in Mathlib", C, [])
c("C22", "Lemma 2", "LEMMA", "Sec. V / App. D-C", [166, 168], None, "ϑ(G∨H) = ϑ(G⊠H) = ϑ(G)ϑ(H)",
  "ϑ(G∨H) = ϑ(G⊠H) = ϑ(G)ϑ(H).", [], ["ϑ"], [], ["[19] Lovász 1979, Lemma 2 / Thm 7"],
  "cited + Appendix D-C (not in this copy)", "NO", "ϑ not in Mathlib", C, [])
c("C23", "Lemma 3", "LEMMA", "Sec. V / App. D-D", [172, 174], None, "**Lemma 3.** ϑ(G) ≤ ξ(G)",
  "ϑ(G) ≤ ξ(G) (paper's convention for ξ).", [], ["ϑ", "ξ"], [], ["[19]"], "standard", "NO", "ϑ not in Mathlib", I, [])
c("C24", "Theorem 3", "THEOREM", "Sec. V", [176, 182], None,
  r"\alpha(G^{\boxtimes m}) \leq \vartheta(G^{\boxtimes m}) = \vartheta(G)^m = \vartheta(G^{(m)}) = \vartheta(G^{\vee m}) \leq \xi(G^{\vee m}).",
  "For an f-confusion graph G: α(G^{⊠m}) ≤ ϑ(G^{⊠m}) = ϑ(G)^m = ϑ(G^{(m)}) = ϑ(G^{∨m}) ≤ ξ(G^{∨m}).",
  [A1], ["ϑ", "ξ"], ["C08", "C09", "C20", "C21", "C22", "C23"], [], "sandwich + monotonicity + multiplicativity",
  "NO", "ϑ not in Mathlib", I, [])
c("C25", "Zero-error characterisation of the quantum protocol", "PROPOSITION", "Sec. II", [55, 55], None,
  "this protocol is zero-error if and only if for (x, x') ∈ G^{(m)} then ρ_x ⟂ ρ_{x'}",
  "The quantum protocol is zero-error iff states of every pair adjacent in G^{(m)} are orthogonal.",
  [A1], ["protocol l. 50-53"], [], [], "Section V (Lemma 4)", "NO", "quantum protocols/POVMs not in Mathlib", I, [])
c("C26", "Lemma 4", "LEMMA", "Sec. V", [184, 184], [186, 198],
  "The optimal rate is (log₂ ξ(G^{(m)}))/m",
  "For fixed m, f, p: the optimal m-block quantum rate is (1/m) log2 ξ(G^{(m)}) (the sentence recalls the complement Ḡ^{(m)}; the proof uses an orthogonal representation of Ḡ^{(m)}).",
  [A1], ["ξ l. 138", "protocol l. 50-53"], ["C25"], [],
  "orthogonal representation ⇒ protocol via projectors; protocol ⇒ representation via eigenvectors",
  "NO", "quantum protocols not in Mathlib", I, ["ξ(G^(m)) vs ξ(Ḡ^(m)) convention"])
c("C27", "Lemma 4 proof: converse direction step", "PROOF_STEP", "Sec. V", [190, 198], None,
  "must be perfectly distinguishable, i.e., ρ_x ⟂ ρ_{x'}",
  "For (x,x') ∈ E(Ḡ^{(m)}), zero error forces ρ_x ⟂ ρ_{x'}, hence the chosen eigenvectors are orthogonal and ψ is an orthogonal representation of Ḡ^{(m)}.",
  [], [], ["C26"], [], "", "NO", "quantum", I, ["edge of complement vs edge of G^(m)"])
c("C28", "Theorem 4", "THEOREM", "Sec. V", [200, 204], None,
  r"R_\text{quantum} = \inf_m \frac{\log_2 \xi(G^{(m)})}{m}",
  "R_quantum = lim = inf_m (1/m) log2 ξ(G^{(m)}), via submultiplicativity ξ(G^{(m+n)}) ≤ ξ(G^{(m)})ξ(G^{(n)}) and Fekete.",
  [A1], [], ["C26"], ["[20] Fekete"], "submultiplicativity + Fekete", "NO", "quantum rate not in Mathlib", I, [])
c("C29", "Definition 2: classical rate limit equals infimum", "DERIVATION", "Sec. II", [42, 44], None,
  r"R_{classical} = \lim_{m \to \infty} \frac{\log \chi(G^{(m)})}{m} = \inf_m \frac{\log \chi(G^{(m)})}{m}.",
  "lim (1/m) log χ(G^{(m)}) exists and equals inf_m (1/m) log χ(G^{(m)}).", [A1], [], [], ["[2]-[4]"],
  "Fekete via χ(G^{(m+n)}) ≤ χ(G^{(m)})χ(G^{(n)})", "PARTIALLY", "needs Fekete for ℕ∞-valued χ", I, [])
c("C30", "C5 as a Cayley graph", "EQUATION", "Sec. VI, proof of Claim 3", [276, 276], None,
  r"Since \( C_{5} = Cay(\mathbb{Z}_{5}, \{ x \in \mathbb{Z}_{5} : x \geq 4 \}) \)",
  "C5 = Cay(Z5, {4}) with Cayley adjacency g ≠ h, g−h ∈ S or h−g ∈ S.", [], ["Cay l. 272"], [], [], "direct",
  "YES", "", L, [])
c("C31", "C5 ∨ C5 as a Cayley graph", "EQUATION", "Sec. VI, proof of Claim 3", [276, 276], None,
  r"\( C_{5} \vee C_{5} \) can also be written as \( C_{5} \vee C_{5} = Cay(\mathbb{Z}_{5}^{\times 2}, T) \)",
  "C5∨C5 = Cay(Z5², T), T = {x : x1 ≥ 4 or x2 ≥ 4}.", [], ["Cay"], ["C30"], [], "direct", "YES", "", L, [])
c("C32", "E(C5∨C5) ⊆ E(H_5^2(4))", "PROOF_STEP", "Sec. VI, proof of Claim 3", [274, 274], None,
  r"we have \( E(C_{5} \vee C_{5}) \subseteq E(H_{5}^{2}(4)) \)",
  "Every edge of C5∨C5 is an edge of H_5^2(4) = Cay(Z5², {x : x1+x2 ≥ 4 in ℕ}).", [], ["H_ℓ^n(d) l. 262-270"],
  ["C31"], [], "T ⊆ S", "YES", "", L, [])
c("C33", "Equation (6): H_5^2(4) ⊆ C5 ∨ C5", "PROOF_STEP", "Sec. VI, proof of Claim 3", [254, 256], None,
  r"H_{5}^{2}(4) \subseteq C_{5} \vee C_{5}.",
  "H_5^2(4) is a spanning subgraph of C5∨C5 (E(H) ⊆ E(C5∨C5)).", [], ["⊆ l. 59"], ["C32"], [],
  "concluded ('Thus') from C32", "YES", "", L, ["inclusion direction reversed relative to C32"])
c("C34", "C5^{∨m} = complement of C5^{⊠m} = C5^{⊠m}", "PROOF_STEP", "Sec. VI, proof of R_quantum(g)", [302, 302], None,
  r"We have \( C_{5}^{\vee m} = \overline{C_{5}^{\boxtimes m}} = C_{5}^{\boxtimes m} \)",
  "For all m ≥ 1, C5^{∨m} ≅ complement(C5^{⊠m}) ≅ C5^{⊠m} (read up to isomorphism, as self-complementarity of C5 is invoked).",
  [], [], [], [], "self-complementarity of C5", "YES", "", L, ["C5^{⊠m} is not self-complementary for m ≥ 2"])
c("C35", "Equation (2): upper bound on ξ(C5^{∨m})", "DERIVATION", "Sec. VI", [302, 313], None,
  r"\xi(C_{5})\chi(C_{5}^{\boxtimes 2})^{(m-1)/2} & \text{if } m \text{ odd}",
  "ξ(C5^{∨m}) = ξ(C5^{⊠m}) ≤ ξ(C5^{⊠2})^{m/2} (m even), ≤ ξ(C5)χ(C5^{⊠2})^{(m−1)/2} (m odd), ≤ 3·5^{(m−1)/2}.",
  [], [], ["C18", "C19", "C34", "C36", "C38"], [], "Prop. 7, Claim 3, Claim 2, Prop. 8", "PARTIALLY",
  "needs ξ(C5), χ(C5⊠C5), Claim 3", I, ["uses Prop. 8 and C34"])
c("C36", "Chain for Claim 3", "DERIVATION", "Sec. VI", [292, 294], [228, 232],
  r"\xi(C_{5} \vee C_{5}) \leq \xi(H_{5}^{2}(4)) \leq \xi_{sym}(H_{5}^{2}(4)) = 5",
  "ξ(C5∨C5) ≤ ξ(H_5^2(4)) (by (6) and Prop. 6) ≤ ξ_sym(H_5^2(4)) (by (4)) = 5 (Briët–Zuiddam).",
  [], ["ξ_sym Def. 7 l. 230"], ["C16", "C33", "C37"], ["[21] Thm 1"], "", "PARTIALLY",
  "ξ_sym and the cited theorem are not in Mathlib", I, ["first inequality rests on (6)"])
c("C37", "Theorem 1 of [21] as quoted", "APPLICATION", "Sec. VI", [246, 246], None,
  "Theorem 1 of [21] shows that For all positive integers",
  "For all ℓ, n ≥ 1 and d ∈ [(ℓ−1)n] divisible by ℓ−1, ξ_sym(H_ℓ^n(d)) = ℓ^{n−d/(ℓ−1)}; applied with ℓ=5, n=2, d=4 giving 5.",
  [], [], [], ["[21] Briët–Zuiddam 2017, Thm 1"], "cited", "NO", "external theorem; convention of ξ in [21]", C,
  ["orthogonal-rank convention of [21] (adjacent ⇒ orthogonal) vs paper's"])
c("C38", "Claim 3: ξ(C5^{∨2}) ≤ 5", "LEMMA", "Sec. VI / App. F", [315, 317], [274, 276],
  r"\xi(C_{5}^{\vee 2}) \leq 5", "ξ(C5∨C5) ≤ 5 (paper's convention).", [], ["ξ"], ["C36"], [],
  "via H_5^2(4) and [21]", "PARTIALLY", "true value needs a 5-dim representation; [21] not in Mathlib", I, [])
c("C39", "Claim 2: ξ(C̄5) = χ(C5) = 3", "EQUATION", "Sec. VI / App. F", [325, 327], None,
  r"\xi(\overline{C_{5}}) = \chi(C_{5}) = 3", "ξ(complement of C5) = χ(C5) = 3.", [], ["ξ", "χ"], [], [],
  "App. F (not in this copy)", "YES", "lower bound ξ ≥ 3 needs ruling out C^2 representations; hard but finite", I, [])
c("C40", "Claim 1: χ(C5^{∨m}) ≥ (5/2)^m", "LEMMA", "Sec. VI / App. F-C", [319, 323], [529, 529],
  r"\chi(C_{5}^{\vee m}) \geq \left(\frac{5}{2}\right)^{m}",
  "For all m ≥ 1, χ(C5^{∨m}) ≥ (5/2)^m.", [], ["χ", "α"], ["C04"], ["[22] α(G)χ(G) ≥ |V|"],
  "α(C5^{∨m}) = 2^m by Prop. 3, then χ ≥ |V|/α", "YES", "", I, [])
c("C41", "Equation (3)", "INEQUALITY", "Sec. VI", [250, 252], [236, 236],
  r"\xi(C_{5}^{\boxtimes m}) \geq \vartheta(C_{5}^{\boxtimes m}) = \vartheta(C_{5})^{m} = 5^{m/2}.",
  "ξ(C5^{⊠m}) ≥ ϑ(C5^{⊠m}) = ϑ(C5)^m = 5^{m/2}.", [], ["ϑ"], ["C23", "C24"], ["[19] ϑ(C5)=√5"], "", "NO", "ϑ", I, [])
c("C42", "Sandwich for ξ(C5^{∨m})", "INEQUALITY", "Sec. VI", [284, 286], None,
  r"5^{m/2} \leq \xi(C_{5}^{\vee m}) \leq 3\cdot 5^{(m-1)/2}.",
  "For m ≥ 1: 5^{m/2} ≤ ξ(C5^{∨m}) ≤ 3·5^{(m−1)/2}.", [], ["ξ"], ["C35", "C41"], [], "combine (2) and (3)",
  "NO", "ϑ-based lower bound", I, [])
c("C43", "R_classical(g) ≥ log2(5/2)", "DERIVATION", "Sec. VI", [242, 242], None,
  r"R_{classical}(g) = \inf_{m} \frac{1}{m} \log_{2} \chi(C_{5}^{\vee m}) \geq \log_{2}\frac{5}{2}",
  "R_classical(g) = inf_m (1/m) log2 χ(C5^{∨m}) ≥ log2(5/2).", [], [], ["C12", "C29", "C40"], [], "Claim 1", "PARTIALLY", "rate", I, [])
c("C44", "Proposition 11 (quantum advantage for g)", "THEOREM", "Sec. VI", [266, 268], [226, 248],
  r"R_{quantum}(g) = \frac{1}{2}\log_{2} 5 < \log_{2} \frac{5}{2} \leq R_{classical}(g)",
  "For the function g of Table II: R_quantum(g) = ½ log2 5 < log2(5/2) ≤ R_classical(g).", [], [],
  ["C28", "C42", "C43"], [], "", "NO", "rates not in Mathlib; Table II is an image", I, [])
c("C45", "Proposition 10 (no advantage for f)", "THEOREM", "Sec. VI", [288, 290], None,
  r"R_{quantum}(f) = R_{classical}(f) = \frac{1}{2}\log_{2}5",
  "For the function f of Table I (G^{(m)} = C5^{⊠m}): R_quantum(f) = R_classical(f) = ½ log2 5.", [], [],
  ["C11", "C28", "C29"], [], "not visible in this copy", "NO", "rates; Table I is an image", I, [])
c("C46", "Theorem 5 (eigenvalue characterisation of ϑ_C)", "THEOREM", "App. D-A", [457, 459], [461, 486],
  "Then ϑ_C(G) is minimum of the largest eigenvalue of any Hermitian matrix",
  "ϑ_C(G) = min λ_max(A) over Hermitian A with a_ij = 1 for i=j or i,j non-adjacent.", [], ["ϑ_C"], [], ["[19] Thm 3"],
  "Lovász's proof with conjugate transposes", "NO", "ϑ", I, [])
c("C47", "Theorem 5 proof: matrix A built from an optimal representation", "PROOF_STEP", "App. D-A", [461, 469], None,
  "a_{ij} = 1 - ⟨u_i, u_j⟩ / (⟨c, u_i⟩⟨c, u_j⟩), i ≠ j",
  "With a_ij = 1 − ⟨u_i,u_j⟩/(⟨c,u_i⟩⟨c,u_j⟩), A is Hermitian, −a_ij = (c − u_i/⟨c,u_i⟩)†(c − u_j/⟨c,u_j⟩), and ϑ_C I − A is PSD.",
  [], [], ["C46"], [], "", "YES", "finite-dimensional linear algebra; checkable numerically", P, ["missing complex conjugate"])
c("C48", "Lemma 5", "LEMMA", "App. D-A", [488, 492], [494, 504], "ϑ_C(G) ≥ max_B Tr BJ.",
  "ϑ_C(G) ≥ max Tr(BJ) over Hermitian PSD B with b_ij = 0 on edges and Tr B = 1.", [], [], ["C46"], [],
  "Tr BJ = Tr AB; Tr(ϑI − A)B ≥ 0", "NO", "ϑ", I, [])
c("C49", "ϑ_C = ϑ_R", "PROPOSITION", "Sec. V / App. D-A", [150, 152], [449, 518],
  "but these two definitions are actually the same",
  "The Lovász number defined with complex orthogonal representations equals the real one.", [], [],
  ["C46", "C48"], ["[19] Thm 4"], "ϑ_R ≥ ϑ_C trivially; ϑ_C ≥ max Tr BJ ≥ ϑ_R", "NO", "ϑ", I, [])
c("C50", "Tables I-III confusion graphs", "MATHEMATICAL_MODEL", "Sec. III", [98, 100], None,
  "While we checked manually that",
  "For the tabulated f, g, h: G_f = G_g = G_h = C5, G_f^{(m)} = C5^{⊠m}, G_g^{(m)} = C5^{∨m}, and G_h^{(m)} is strictly between.",
  [], [], ["C11", "C12"], [], "manual check + Theorem 1", "NO", "Tables I-III are only images (base64) in this copy", I, [])
c("C51", "Tables I-III: reasons for non-adjacency", "MATHEMATICAL_MODEL", "Sec. IV", [119, 119], None,
  "A manual check shows that all non-adjacent",
  "All non-adjacencies in Table I are C1, in Table II C2, Table III mixes both.", [], [], [], [], "manual",
  "NO", "tables not readable", I, [])
c("C52", "Korner–Orlitsky separation", "APPLICATION", "Introduction", [9, 9], None,
  "there exists a setting where the one-shot rate ≥ log_2 χ and the asymptotic rate ≤ 2 + ε",
  "For any χ, ε > 0 there is a source-coding instance with one-shot rate ≥ log2 χ and asymptotic rate ≤ 2+ε.",
  [], [], [], ["[8], [10], [11]"], "cited", "NO", "literature", C, [])

c("C53", "Theorem 5 proof: off-diagonal identity for a_ij", "PROOF_STEP", "App. D-A", [461, 465], None,
  "-a_{ij} = (c - u_i/⟨c, u_i⟩)†(c - u_j/⟨c, u_j⟩),",
  "With a_ij := 1 − ⟨u_i,u_j⟩/(⟨c,u_i⟩⟨c,u_j⟩) (i ≠ j) for an orthogonal representation u and unit handle c, −a_ij = (c − u_i/⟨c,u_i⟩)†(c − u_j/⟨c,u_j⟩).",
  [], ["⟨v,u⟩ = v†u l. 152"], ["C46"], [], "direct expansion", "YES", "split out of C47 (statement audit S5)", L, ["missing complex conjugate"])

out = {"claims": claims,
       "coverage_notes": ["Section VI of this copy is scrambled (lines 224-327 are out of order); claims were assigned by content.",
                          "Appendix B-A (Prop. 5 proof), Appendix D-C/D-D, and Appendix F (Claims 1-3) are partly missing; only the fragments present are cited.",
                          "Propositions 10 and 11 are referred to by their displayed statements (lines 267, 289); their labels do not appear next to them.",
                          "Coverage items at lines 110, 126, 134, 278, 282, 323 are 'Proof. See Appendix X' stubs; the appendix fragments present are attached to the claims (C04/C05 376-383, C11/C12 400-424, C13 385-387, C14 389-398, C16-C18 430-445, C20 522-527, C40 529). Lines 302-322 and 400-431 / 436-456 are mixed fragments of several proofs, assigned by content (C34, C35, C11, C12, C17, C18)."]}
p = pathlib.Path(__file__).resolve().parent.parent / "audit" / "claims.json"
p.write_text(json.dumps(out, ensure_ascii=False, indent=1), encoding="utf-8")
print(len(claims), "claims ->", p)
