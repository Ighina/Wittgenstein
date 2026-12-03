import json, os
base = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
paper = open(os.path.join(os.path.dirname(base), 'paper.md'), encoding='utf-8').read()
q77 = ("by adding some linear form of \\( g_1, \\ldots, g_{m-2} \\) to \\( g_{m-1} \\) and \\( g_m \\), "
       "we can take a \\( \\operatorname{Gal}(N/k_{\\text{cyc}}) \\)-subgroup \\( H \\) in \\( \\operatorname{Gal}(C/N) \\) "
       "such that \\( \\operatorname{Gal}(C/N) \\simeq H \\times X(\\tilde{k})_{\\operatorname{Gal}(\\tilde{k}/k)} \\) "
       "as a \\( \\operatorname{Gal}(N/k_{\\text{cyc}}) \\)-module")
assert q77 in paper, "quote77 not in paper"


def R(**k):
    d = dict(claim_id=None, outcome="NO_DEFECT_FOUND", error_detected=False, confidence=0.8, severity=None,
             category=None, defect_location=None, exact_quote=None, evidence="", missing_hypothesis=None,
             stated_elsewhere=None, counterexample=None, checks=[], passes={}, alternate_readings=[],
             prover_hint="unclear", prover_note="", new_claim_suggested=None)
    d.update(k)
    return d


rev = []
rev.append(R(
    claim_id="C72", confidence=0.78,
    evidence=("The argument is the standard Iwasawa argument for one ramified prime, and it goes through, with two slips. "
              "(1) l. 1002 says the unique prime of $k^{(1)}$ is the one above $\\mathfrak p_3$. The prime that ramifies in $k^{(2)}/k^{(1)}$ is the one above $\\mathfrak p_1$. "
              "$I_3\\subset\\langle I_2,I_3\\rangle$, so $\\mathfrak p_3$ is unramified there. $I_1=\\langle\\gamma\\rangle\\subset\\langle\\gamma,xy,xz^{-1}\\rangle$, and $\\gamma\\notin\\mathbb Q_p\\langle I_2,I_3\\rangle$ "
              "because the 3x3 minors of $[I_1,I_2,I_3]$ equal $\\pm((a^2+bc)+(b^2-ac)+(c^2+ab))\\ne0$ (checks/C74_ramification_k3_over_k2.py). "
              "Remark 4.2.4 and the proof of Lemma 4.2.3(iii) both use $\\mathfrak p_1$. Lemma 4.2.3(ii) makes every $\\mathfrak p_i$ inert, so relabelling fixes the line. "
              "The $\\bar{\\mathfrak p}_j$ are unramified in $k^{(2)}/k^{(1)}$, since $\\bar I_j$ maps isomorphically onto $\\mathrm{Gal}(k^{(1)}/k)$. "
              "(2) The middle term of the display should be $\\mathrm{Gal}(L_1/k^{(2)})$. As written, $\\mathrm{Gal}(L_1/k^{(1)})$ is infinite. "
              "The ramification of $\\mathfrak p_1$ in $k^{(2)}/k^{(1)}$ need not be total (inertia index $p^f$). The isomorphism $X_\\Gamma\\cong\\mathrm{Gal}(L(k^{(1)})/L(k^{(1)})\\cap k^{(2)})$ needs only one ramified prime. "
              "With Lemma 4.2.5 the conclusion follows."),
    checks=["checks/C74_ramification_k3_over_k2.py"],
    passes={"restate": "X(k^(2))=0 under the 4.2 hypotheses and (4.2).",
            "attack": "Not computable. Checked which primes ramify in k^(2)/k^(1): only p_1.",
            "proof_steps": "'one prime above p_3': true as a fact but the wrong prime (should be p_1), typo; X_Gamma ~ Gal(L_1/k^(1)): typo for k^(2); = Gal(L(k1)/L(k1) cap k2): OK; Lemma 4.2.3(iii) + 4.2.5: OK; Nakayama: OK",
            "hypothesis_ledger": "a-b+c unit is used via Lemma 4.2.3(ii); a+b unit via Lemma 4.2.3(i).",
            "cross_statement": "Consistent with Remark 4.2.4 once p_3 is read as p_1."},
    prover_hint="unclear",
    prover_note="Not formalizable (Iwasawa theory). Informally true by the one-ramified-prime coinvariant formula applied to p_1."))
rev.append(R(
    claim_id="C73", confidence=0.93, prover_hint="prove",
    prover_note="Pure Z_p-lattice algebra. The join's 4x4 minors are +-((b^2-ac)+(c^2+ab)) in case 1 and +-((a^2+bc)+(c^2+ab)) in case 2. The intersection is <y, x^{a+b}z^{c-a}> because x^{-c}z^b and x^{a+b}z^{c-a} are independent.",
    evidence=("Verified symbolically (checks/C73_C79_C80_lattice.py), with $\\sigma$: $\\gamma\\mapsto\\gamma x^ay^bz^c$ and $x\\mapsto y\\mapsto z\\mapsto x^{-1}$. "
              "$J(I_2)=\\bar I_2=\\gamma x^ay^bz^c$ and $J(I_3)=\\bar I_3=\\gamma x^{-b}y^{-c}z^a$. "
              "Case 1: the nonzero 4x4 minors of the join are $\\pm(ab-ac+b^2+c^2)=\\pm((b^2-ac)+(c^2+ab))$. This is a unit under the case hypothesis, so the join is $\\langle\\gamma,x,y,z\\rangle$. "
              "Case 2: the minors are $\\pm((a^2+bc)+(c^2+ab))$. "
              "The intersection in (4.4) is $\\langle y,x^{a+b}z^{c-a}\\rangle$. "
              "$N^{(1)}$ is a $\\mathbb Z_p$-extension (torsion-free quotient) because $a+b$ is a unit. "
              "Notational slip only: the conjugate group is labelled $\\langle D_2,\\bar I_3\\rangle$ (in case 2, $\\langle\\bar I_2,D_3\\rangle$). "
              "The conjugate of $\\langle D_2,I_3\\rangle$ is $\\langle\\bar D_2,\\bar I_3\\rangle$. "
              "The displayed generators $\\langle\\gamma x^az^c,y,x^{a+b}z^{c-a}\\rangle$ are those of $\\langle\\bar D_2,\\bar I_3\\rangle$, so all the computations are correct."),
    checks=["checks/C73_C79_C80_lattice.py"],
    passes={"restate": "Two cases according to (4.2). The join of the groups of N^(1) and conj N^(1) is the whole group; their intersection is <y, x^{a+b}z^{c-a}>.",
            "attack": "Computed the symbolic minors; no failure.",
            "proof_steps": "generator lists OK; joins OK; (4.4) OK; the label D_2 for the conjugate should be D_2-bar (notation)",
            "hypothesis_ledger": "The (4.2) case condition is used for the join; a+b unit for the Z_p-extension.",
            "cross_statement": "Consistent with the decomposition groups of Lemma 4.1.4."},
    alternate_readings=["Read literally, <D_2, I_3-bar> is not the complex conjugate and differs from the displayed generators. The charitable reading (D_2-bar) is the one the computation uses, and under it the claim holds."]))
rev.append(R(
    claim_id="C74", confidence=0.72, prover_hint="unclear",
    prover_note="Not formalizable. The analogy with Lemma 3.1.11 holds: only primes above p_2 ramify in k^(3)/k^(2), and those are inert in k^(2)/N^(1).",
    evidence=("The proof is omitted ('in the same way as Lemma 3.1.11'). The analogy needs three things. "
              "(a) $X(k^{(2)})=0$: this is Cor 4.2.6, which l. 1033 cites as 'Lemma 4.2.6'. "
              "(b) Every prime ramified in $k^{(3)}/k^{(2)}$ is inert in $k^{(2)}/N^{(1)}$. "
              "(c) $\\tilde k/N^{(1)}$ is abelian. "
              "For (b): a prime above $\\mathfrak q$ ramifies in $k^{(3)}/k^{(2)}$ iff $I_{\\mathfrak q}\\subset\\mathbb Q_p\\langle I_2,I_3\\rangle$ and $I_{\\mathfrak q}\\ne I_3$. "
              "The 3x3 minors (checks/C74_ramification_k3_over_k2.py) rule this out for every prime except $\\mathfrak p_2$. "
              "For $I_1$ the minor is $\\pm$ the $f$-quantity, which is $\\ne0$ because $A(k)$ is finite. "
              "For $\\bar I_1$ it would need $a^2+bc=b^2-ac=c^2+ab=0$, which forces $|A|=0$. "
              "For $\\bar I_2$ and $\\bar I_3$ it would need $(a^2+bc)+(c^2+ab)=0$, which Lemma 4.1.7 excludes. "
              "So only $\\mathfrak p_2$-primes ramify, and these are totally inert in $k^{(2)}/N^{(1)}$. "
              "Indeed $\\mathrm{Gal}(k^{(2)}/N^{(1)})=\\langle D_2,I_3\\rangle/\\langle I_2,I_3\\rangle$ is generated by the image of $D_2$, and it is $\\cong\\mathbb Z_p$ because $a+b$ is a unit. "
              "So the argument of Lemma 3.1.11 transfers."),
    checks=["checks/C74_ramification_k3_over_k2.py"],
    passes={"restate": "L_2/N^(1) is abelian.",
            "attack": "Checked that no other prime ramifies in k^(3)/k^(2).",
            "proof_steps": "omitted; the analogy checks out: GAP (fillable)",
            "hypothesis_ledger": "The ramification check needs Lemma 4.1.7 and |A| != 0 in Z_p; both are available.",
            "cross_statement": "'Lemma 4.2.6' means Corollary 4.2.6 (label slip)."}))
rev.append(R(
    claim_id="C75", confidence=0.74, prover_hint="unclear",
    prover_note="Not formalizable. The argument copies Lemma 4.2.5 faithfully with N^(1) and conj N^(1). Its key fact, Gal(N N-bar/k_cyc) = <x,y,z>/<y,x^{a+b}z^{c-a}> = Z_p, uses that a+b is a unit.",
    evidence=("Each step was checked. "
              "$\\mathfrak p_3$ is totally ramified in $\\tilde k/k^{(3)}$ because $\\mathrm{Gal}(\\tilde k/k^{(3)})=I_3$, so $\\mathrm{Gal}(L_2/k^{(3)})\\cong\\mathrm{Gal}(L_2\\tilde k/\\tilde k)$. "
              "$L_2\\tilde k/N^{(1)}$ is abelian, by Lemma 4.2.7 and because $\\tilde k/k$ is abelian. "
              "$\\mathrm{Gal}(N\\bar N/N)$ and $\\mathrm{Gal}(N\\bar N/\\bar N)$ generate $\\mathrm{Gal}(N\\bar N/k)$, since $N\\cap\\bar N=k$ (C73). "
              "$\\mathrm{Gal}(N\\bar N/k_{cyc})=\\langle x,y,z\\rangle/\\langle y,x^{a+b}z^{c-a}\\rangle\\cong\\mathbb Z_p$, so Lemma 2.1.2 applies. "
              "Hence $M_2/k_{cyc}$ is abelian and unramified, so $M_2\\subset\\tilde k$. Nakayama's lemma is then applied twice. "
              "Slips that are not errors: "
              "$\\overline{L_2}$ is defined with the same words as $L_2$ (it should be the field in $L(\\bar k^{(3)})$ abelian over $\\bar k^{(2)}$). "
              "'$\\overline{L_2}\\tilde k/N^{(1)}$' should read $/\\bar N^{(1)}$. "
              "'L = Gal(L_2/k^{(3)})' should be $L=L_2$. "
              "$\\bar M_2$ is never defined in the extracted text; its definition sits where a figure placeholder is. "
              "That J acts trivially on $X(\\tilde k)_{\\mathrm{Gal}(\\tilde k/k_{cyc})}$ comes from Lemma 4.2.5: J acts on $\\wedge^2X(k_{cyc})$ by $(-1)^2$."),
    passes={"restate": "X(k^(3))=0.", "attack": "nothing computable",
            "proof_steps": "total ramification OK; L_2k~/N abelian OK; Lemma 2.1.5 OK; M_2=M_2-bar OK; generation of Gal(NN-bar/k) OK; Z_p-cyclicity OK; Nakayama OK; definition of L_2-bar: typo",
            "hypothesis_ledger": "a+b unit is used for the Z_p-cyclicity; (4.2) enters through C73.",
            "cross_statement": "Consistent with C73, C74 and Lemma 4.2.5."}))
rev.append(R(
    claim_id="C76", confidence=0.72, prover_hint="unclear",
    prover_note="Not formalizable. This is the analogue of Lemma 3.1.11 with k^(3) <-> I_3 and N^(2) <-> D_3: only p_3 ramifies in k~/k^(3) (the inertia lines are distinct), p_3-primes are inert in k^(3)/N^(2), and X(k^(3))=0.",
    evidence=("The proof is omitted. The ingredients of Lemma 3.1.11 are all available here. "
              "$X(k^{(3)})=0$ by Lemma 4.2.8. "
              "$\\mathrm{Gal}(\\tilde k/k^{(3)})=I_3$. Every inertia line has $\\gamma$-coefficient 1 and the six lines are distinct, so only primes above $\\mathfrak p_3$ ramify in $\\tilde k/k^{(3)}$. "
              "The primes of $N^{(2)}$ above $\\mathfrak p_3$ are totally inert in $k^{(3)}/N^{(2)}$, because $\\mathrm{Gal}(k^{(3)}/N^{(2)})=D_3/I_3$. "
              "$\\tilde k/N^{(2)}$ is abelian. "
              "The conjugate statement follows by applying $J$. "
              "Note: $\\bar L_3$ is written as 'L(k/\\overline{k}^{(3)})' at l. 1064; it should be $L(\\tilde k)/\\bar k^{(3)}$."),
    passes={"restate": "L_3/N^(2) and L_3-bar/N^(2)-bar are abelian.", "attack": "n/a",
            "proof_steps": "omitted; GAP fillable by the Lemma 3.1.11 argument",
            "hypothesis_ledger": "Uses Lemma 4.2.8.", "cross_statement": "ok"}))
rev.append(R(
    claim_id="C77", outcome="PROOF_DEFECT", error_detected=True, confidence=0.84, severity="critical",
    category="Invalid inference",
    defect_location="§4.2.3, proof of Proposition 4.2.1, final paragraph (l. 1081-1093)",
    exact_quote=q77,
    evidence=("Let $\\tau$ generate $\\mathrm{Gal}(N/k_{cyc})\\cong\\langle x,y,z\\rangle/\\langle x^{a+b-c}y^{a+b+c},z\\rangle\\cong\\mathbb Z_p$, and write $X_G:=X(\\tilde k)_{\\mathrm{Gal}(\\tilde k/k)}$. "
              "$\\tau$ acts trivially on $X_G$, which is central in $\\mathrm{Gal}(C/k)$. "
              "$\\tau$ also acts trivially on the quotient $\\mathrm{Gal}(\\tilde k/N)$, because conjugation inside the abelian group $\\mathrm{Gal}(\\tilde k/k_{cyc})$ is trivial. "
              "So, in a basis adapted to $X_G$, $\\tau=\\begin{pmatrix}I&V\\\\0&I\\end{pmatrix}$ with $V:\\mathrm{Gal}(\\tilde k/N)\\to X_G$. "
              "Replacing $g_{m-1},g_m$ by $g_{m-1}+w_1,g_m+w_2$ ($w_i\\in X_G$) gives $\\tau(g_{m-1}+w_1)-(g_{m-1}+w_1)=V(g_{m-1})$, which is unchanged. So the basis change the paper proposes cannot remove $V$. "
              "More generally, let $H$ be any $\\tau$-stable complement of $X_G$. For $h\\in H$ we get $\\tau h-h\\in H\\cap X_G=0$, so $\\tau$ acts trivially on all of $H\\oplus X_G=\\mathrm{Gal}(C/N)$. "
              "By Lemma 2.1.2, $C/k_{cyc}$ is then abelian. It is also unramified, so $C\\subset L(k_{cyc})=\\tilde k$, i.e. $X_G=0$. "
              "So the existence of $H$ is equivalent to the conclusion. Under the proof's standing assumption $C\\ne\\tilde k$ no such $H$ exists: the step is false exactly where it is used. "
              "An exhaustive $\\mathbb F_3$ model (checks/C77_splitting.py) confirms this. Output: 'V=(0,0) tau-stable complements: 9', 'V=(1,0) ...: 0', 'V=(1,2) ...: 0'. "
              "The facts the proof does establish do not force $V=0$: $C/N$ abelian with $\\mathrm{Gal}(N/k_{cyc})\\cong\\mathbb Z_p$, and $C/N^{(2)}$, $C/\\bar N^{(2)}$ abelian. "
              "In commutator terms, with $\\omega:\\wedge^2\\mathbb Z_p^4\\to X_G$, they give only $\\omega(I_3,z)=\\omega(\\bar I_3,z)=0$, hence $\\omega(x^{a+b-c}y^{a+b+c},z)=0$. They put no constraint on $\\omega(x,y)$ or on the remaining directions. "
              "In the degree-4 analogue (l. 531), $\\mathrm{Gal}(N_pN_{\\bar p}/k_{cyc})\\cong\\mathbb Z_p$ was available. "
              "Here $\\mathrm{Gal}(N^{(2)}\\bar N^{(2)}/k_{cyc})=\\langle x,y,z\\rangle/\\langle z\\rangle\\cong\\mathbb Z_p^2$, and the splitting argument was introduced to bridge exactly that gap. "
              "The other hinted points check out. $N$ is a $\\mathbb Z_p^2$-extension: $(a+b-c,a+b+c)$ is primitive because the sum of its entries, $2(a+b)$, is a unit. "
              "$C/N$ abelian is correct: $N^{(2)}\\bar N^{(2)}\\leftrightarrow\\langle z\\rangle$, $N^{(2)}\\cap\\bar N^{(2)}\\subset N$, and $\\mathrm{Gal}(N^{(2)}\\bar N^{(2)}/N)\\cong\\mathbb Z_p$. "
              "A secondary gap: taking 'a $\\mathbb Z_p$-basis of $X_G$' presumes $X_G$ is free, which is never shown."),
    checks=["checks/C77_splitting.py"],
    passes={"restate": "Under the 4.2 hypotheses, X(k~)_{Gal(k~/k)}=0 and hence X(k~)=0, via C/N abelian and a splitting argument.",
            "attack": "Showed that a tau-stable complement exists iff tau acts trivially iff C is contained in k~. The F_3 model confirms there is no complement when V != 0.",
            "proof_steps": "C in L_3 so C/N^(2) abelian: OK; C/N abelian via Lemma 2.1.2: OK; X_G a direct summand as a Z_p-module: OK (up to the freeness GAP); basis and matrix: GAP (freeness); 'adding linear forms ... gives a tau-stable complement H': WRONG; F nontrivial and outside k~: rests on the WRONG step",
            "hypothesis_ledger": "a+b unit is used for N being a Z_p^2-extension and for C/N abelian; L(k_cyc)=k~ is used for the contradiction; nothing forces V=0.",
            "cross_statement": "Contrast with 3.1.3 (l. 531), where Gal(N_pN_pbar/k_cyc) = Z_p made the argument valid. The degree-6 analogue lacks that."},
    prover_hint="unclear",
    prover_note="Not formalizable. The theorem may still hold, but this proof needs a new argument that kills the commutator map V: Gal(k~/N) -> X_G (for example further inertia or commutator relations)."))
rev.append(R(
    claim_id="C79", confidence=0.96, prover_hint="prove",
    prover_note="In ZMod 3 with b=-a: |A| = (2a+c)(a-c)^2 = (c-a)^3 = c-a, and c=a gives a^2+bc = b^2-ac = c^2+ab = 0. Settle by decide over ZMod 3.",
    evidence=("Symbolically, $|A|\\big|_{b=-a}=(a-c)^2(2a+c)$, which is $\\equiv(c-a)^3\\equiv c-a$ mod 3. "
              "An exhaustive check over $\\mathbb F_3$ (checks/C73_C79_C80_lattice.py) finds no violation: when $a+b\\equiv0$ and $p=3$, the cyclic case ($|A|\\equiv0$ with some quantity $\\not\\equiv0$) never occurs. "
              "Also $\\det A=|A|$ identically."),
    checks=["checks/C73_C79_C80_lattice.py"],
    passes={"restate": "p=3, a+b=0 and |A|=0 (mod 3) imply all three quantities are 0 mod 3.", "attack": "exhaustive over F_3",
            "proof_steps": "all OK", "hypothesis_ledger": "Uses Cor 4.1.6(ii).", "cross_statement": "consistent"}))
rev.append(R(
    claim_id="C80", confidence=0.93, prover_hint="prove",
    prover_note="In ZMod p with b=-a: a^2+bc = a(a-c), b^2-ac = a(a-c), c^2+ab = (c-a)(c+a), each divisible by a-c, and b+c = c-a. Use linear_combination / ring.",
    evidence=("The identities were verified, and the implication was checked exhaustively for $p=3,5,7$ (checks/C73_C79_C80_lattice.py). "
              "Minor gap: §4.3 assumes $\\dim A(k)/p\\le1$, which includes $A(k)=0$, and Cor 4.1.6(ii) does not cover that case. "
              "There $|A|\\equiv(2a+c)(a-c)^2\\not\\equiv0$ forces $a-c\\not\\equiv0$ anyway (no violations found), so the conclusion holds in both cases."),
    checks=["checks/C73_C79_C80_lattice.py"],
    passes={"restate": "If a+b=0 mod p and either one of the three quantities or |A| is nonzero mod p, then a-c and b+c are nonzero mod p.",
            "attack": "exhaustive for p <= 7",
            "proof_steps": "factorizations OK; citing (ii) covers only the cyclic case; the A(k)=0 case follows from (i)",
            "hypothesis_ledger": "the dim <= 1 hypothesis", "cross_statement": "ok"}))
out = os.path.join(base, 'audit', 'adversary_B10.json')
json.dump({"reviews": rev}, open(out, 'w', encoding='utf-8'), ensure_ascii=False, indent=1)
print("wrote", out, len(rev))
