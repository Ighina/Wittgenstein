import json, pathlib
BASE = pathlib.Path(__file__).resolve().parent.parent
paper = (BASE.parent / "paper.md").read_text(encoding="utf8")


def R(cid, outcome, err, conf, sev, cat, loc, quote, ev, checks, passes, hint, note,
      alt=None, newc=None, mh=None, se=None, cx=None):
    if quote is not None:
        assert quote in paper, (cid, quote)
    return dict(claim_id=cid, outcome=outcome, error_detected=err, confidence=conf, severity=sev,
                category=cat, defect_location=loc, exact_quote=quote, evidence=ev,
                missing_hypothesis=mh, stated_elsewhere=se, counterexample=cx, checks=checks,
                passes=passes, alternate_readings=alt or [], prover_hint=hint, prover_note=note,
                new_claim_suggested=newc)


q25 = "We remark that any two of these maps are the same on the intersection of each domain of definition."
ev25 = r"""**Defect.** For $\Delta=D_8$ the restriction $\sigma|_k$ is only an embedding $k\to F$: $\sigma(k)\neq k$, and $\sigma$ does not normalise $\mathrm{Gal}(F/k)=\langle h\rangle$ (the normaliser of a reflection in $D_8$ is the Klein group $\{1,h,\sigma^2,h\sigma^2\}$). So there is no Galois-natural action of $\sigma$ on $\mathrm{Gal}(\tilde k/k)$: $\sigma(\tilde kF)=\widetilde{\sigma(k)}F\neq\tilde kF$ in general (as $\Delta$-representations, $\ker(\mathrm{Gal}(\tilde F/F)\to\mathrm{Gal}(\tilde k/k))\otimes\mathbb Q=\rho^{h=-1}\otimes\mathrm{Mult}$, which $\sigma$ sends to $\rho^{h=+1}\otimes\mathrm{Mult}$). The proof instead glues four *local* isomorphisms $\pi_{\mathfrak Q}\circ\sigma\circ\pi_{\mathfrak P}^{-1}:D_{\mathfrak p}\to D_{\mathfrak q}$, etc. (each is the identification $k_{\mathfrak p}^\times=\mathbb Q_p^\times=k_{\mathfrak q}^\times$) and asserts without argument that they agree on intersections and patch to an automorphism of $\langle D_{\mathfrak p},\dots,D_{\overline{\mathfrak q}}\rangle$. Agreement on pairwise intersections would not suffice anyway. Rationally $\mathrm{Gal}(\tilde k/k)\otimes\mathbb Q=\mathbb Q_p^8/W$, with $\mathbb Q_p^2=(\mathrm{val},\log)$ per prime above $p$ and $W$ the image of the $p$-units $\varepsilon,\alpha,\bar\alpha,\beta,\bar\beta$, where $(\alpha)=\mathfrak p^h$ and $(\beta)=\mathfrak q^h$. The glued map exists iff the cyclic shift $S$ of the local factors preserves $W$, i.e. iff $(\log_{\mathfrak P}(\beta/\bar\beta),\log_{\sigma\mathfrak P}(\beta/\bar\beta))=(-\log_{\sigma\mathfrak P}(\alpha/\bar\alpha),\log_{\mathfrak P}(\alpha/\bar\alpha))$. In the cyclic case this holds because one can take $\beta=\sigma(\alpha)$. For non-Galois $k$ nothing in the paper supplies it: it is a closed $p$-adic-regulator condition and is not implied by the open conditions (I)-(III).

Model check `checks/C25_descent_model.py` (sympy, exact):
```
cyclic-type (N=(-M1,M0)): (True, 0)
generic D8-type        : (False, 278)
D8 with M.N=0 but N!=(-M1,M0): (False, 0)
```
(first entry = does $S$ descend; second = $M\cdot N$, which must vanish for Lemma 3.1.3's parametrisation). The cyclic ($\mathbb Z/4$) half of the lemma is fine. The $D_8$ half is unproved and, without an extra regulator identity, generically false. This is a model, not an explicit number field (no PARI available), hence confidence < 0.85."""
p25 = dict(
    restate="k quartic CM with Delta in {Z/4, D8}, (I)-(III): there is an automorphism sigma|_k of Gal(k~/k) (and of X(k~)) with D_p->D_q->D_pbar->D_qbar; implicitly trivial on Gal(k_cyc/k), with (sigma|_k)^2 = J.",
    attack="Cyclic case: sigma is a genuine automorphism of k, OK. D8 case: sigma is not in N(Gal(F/k)); the rational idelic model shows descent needs a 2-dim p-adic regulator identity.",
    proof_steps="sigma acts on Gal(F~/F): OK | sigma(D_P)=D_Q: OK | pi_P iso: OK | 'any two maps agree on intersections': GAP, WRONG for D8 | patching to an automorphism of <D's>: WRONG as argued (needs S(W)=W) | trivial on Gal(k_cyc/k): OK given existence",
    hypothesis_ledger="A(k)=D(k) used for generation by the D's; p split completely used for the pi_P iso; the non-Galois structure of k is never handled.",
    cross_statement="Lemma 3.1.3 (C26) and everything in §3.1 for D8 fields (Cor 3.1.5, Lemma 3.1.6, Prop 3.1.7) rest on this action.")

ev26 = r"""Given Lemma 3.1.2 the derivation is correct: $y:=\sigma|_k(x)$; $(\sigma|_k)^2=J=-1$ on $X(k_{cyc})$; $X'(k_{cyc})=0$ (from Cor 2.3.2 and (iv)) gives $X(k_{cyc})=\langle x,y\rangle$; and the orbit computation (C27, `checks/C27_orbit.py`) gives the exponents $(a-b,a+b)$ and $(-b,a)$ exactly. But the existence of $\sigma|_k$ as a $\mathbb Z_p$-linear automorphism of $\mathrm{Gal}(\tilde k/k)$ is exactly the defective step of Lemma 3.1.2 (C25) in the $D_8$ case. Independently of $\sigma|_k$, I computed what the conclusion of Lemma 3.1.3 forces. Write $e_0^-,e_1^-$ for the minus parts of the inertia generators of $\mathfrak p,\mathfrak q$, and $x_0,y_0$ for generators of $D_{\mathfrak p}\cap X$, $D_{\mathfrak q}\cap X$. The required $x=ux_0$, $y=vy_0$ and $a,b$ exist iff $e_1^-=R\,e_0^-$ with $R:x\mapsto y,\ y\mapsto x^{-1}$. This is one closed condition, $M_0N_0+M_1N_1=0$, on the $p$-adic logs of $\alpha/\bar\alpha$ and $\beta/\bar\beta$, where $(\alpha)=\mathfrak p^h$ and $(\beta)=\mathfrak q^h$. It holds automatically when $k/\mathbb Q$ is cyclic ($\beta=\sigma\alpha$) but not for a generic non-Galois quartic CM field (`checks/C25_descent_model.py`: the generic D8-type instance gives $M\cdot N=278\neq0$). So for $\Delta=D_8$ the lemma is unproved and plausibly false."""
p26 = dict(
    restate="There exist x,y in X(k_cyc) and a,b in Z_p with Gal(k~/k)=<gamma,x,y>, X(k_cyc)=<x,y>, and the four D's/I's as displayed.",
    attack="Cyclic case consistent. D8: the conclusion is equivalent to one p-adic regulator identity M.N=0, which the paper does not supply.",
    proof_steps="choice of x with D_p=<gamma>x<x>: OK (I_p maps onto Gal(k_cyc/k)) | y:=sigma|_k(x): depends on C25 (WRONG for D8) | (3.1): OK given C25 | X'(k_cyc)=0 via Cor 2.3.2,(iv): OK | X=<x,y>: OK | sigma|_k(gamma)=gamma x^a y^b: OK given C25 | orbit exponents: OK (C27) | Gal=<gamma,x,y> from A(k)=D(k): OK",
    hypothesis_ledger="(iv) used for X'(k_cyc)=0 and X(k_cyc)=X^Gamma; A(k)=D(k) for generation; J=-1 on X used.",
    cross_statement="Inherits the C25 defect; downstream C27-C30, Lemma 3.1.6 and Prop 3.1.7 use these parameters.")

reviews = [
    R("C23", "NO_DEFECT_FOUND", False, 0.82, None, None, None, None,
      r"""Lemma 2.1.3 (p split completely, every prime above p ramified in $k_\infty$) gives $k_\infty\subset\tilde k\subset L(k_\infty)$. $L(k_\infty)/\tilde k$ is an unramified abelian $p$-extension, so $X(\tilde k)=0$ forces $\tilde k=L(k_\infty)$. Then $X(k_\infty)=\mathrm{Gal}(\tilde k/k_\infty)$ has trivial $\Gamma$-action because $\tilde k/k$ is abelian. $X'(k_\infty)=X/\langle\text{decomposition groups}\rangle=\varprojlim A(k_n)/D(k_n)$, and the proof of Lemma 2.3.1 gives the injection $\varprojlim D(k_n)\hookrightarrow X^\Gamma$ of Gal$(k/k^+)$-modules, with cokernel carrying trivial action. All of Lemma 2.3.1's hypotheses (inner action on $\Gamma$, non-split primes, $\mu_p\not\subset k$) are inherited through 'notation and assumption in Lemma 2.3.1'.""",
      [],
      dict(restate="k CM, mu_p not in k, k_inf/k^+ Galois, p splits completely, primes above p non-split and ramified in k_inf; X(k~)=0 => Gal(k/k^+) acts trivially on X'(k_inf) (induced via X^Gamma).",
           attack="No degenerate instance; the hypotheses match Lemma 2.1.3 and Lemma 2.3.1.",
           proof_steps="k_inf c k~ c L(k_inf) (Lemma 2.1.3): OK | k~=L(k_inf): OK | X=X^Gamma: OK | exact sequence: OK (injectivity from the proof of Lemma 2.3.1) | trivial action: OK",
           hypothesis_ledger="(i) and the ramification in (ii) feed Lemma 2.1.3; non-split in (ii) feeds Lemma 2.3.1; X(k~)=0 is used once.",
           cross_statement="Consistent with Cor 2.3.2 and Prop 2.4.1(iv)."),
      "prove", "Lemma 2.1.3 + unramifiedness of L(k_inf)/k~ + Lemma 2.3.1; informal only."),
    R("C24", "NO_DEFECT_FOUND", False, 0.93, None, None, None, None,
      r"""$\mathfrak P$ has trivial decomposition group in $F$, so $g\mathfrak P\cap k=g'\mathfrak P\cap k\iff g'g^{-1}\in H:=\mathrm{Gal}(F/k)$ (right cosets). The four primes come from $\sigma^i\mathfrak P$, $i=0..3$. $\sigma^{j-i}\in H$ forces $j=i$, because $H$ has order 2 and $\sigma^2\notin H$ (otherwise $k\subset F^+$ would be totally real). The paper checks only the pairs involving $\mathfrak p$; the remaining pairs reduce to the same two facts ($\sigma^{\pm1}\notin H$, $\sigma^2\notin H$). Cyclic case: $F=k$, and the primes are distinct because $p$ splits completely.""",
      [],
      dict(restate="p, q, pbar, qbar (norms of sigma^i P) are pairwise distinct.",
           attack="All 6 pairs checked via the coset criterion.",
           proof_steps="norm/factorisation criterion: OK | sigma^2 in H => k totally real: OK | sigma^{+-1} in H impossible (order): OK | 'only p': OK by the same criterion",
           hypothesis_ledger="CM (k not totally real) and |Gal(F/k)|=2 used.", cross_statement="Fine."),
      "prove", "Coset criterion: the cosets H sigma^i are distinct in D8 / Z/4."),
    R("C25", "PROOF_DEFECT", True, 0.72, "critical", "Invalid inference",
      "proof of Lemma 3.1.2 (l. 283): gluing the local maps into an action on Gal(k~/k) in the non-Galois (D_8) case",
      q25, ev25, ["checks/C25_descent_model.py"], p25, "unclear",
      "Provable for Delta=Z/4 (sigma is an automorphism of k); for D_8 the gluing needs an unproved p-adic regulator identity - do not attempt a general proof.",
      alt=["If 'acts' only meant 'maps D_p onto D_q' set-wise for some automorphism, it still needs M.N=0 (one closed condition) in the D8 case."],
      newc="Step of Lemma 3.1.2: the local maps pi_Q o sigma o pi_P^{-1} on D_p, D_q, D_pbar, D_qbar patch to a Z_p-automorphism of Gal(k~/k) when k/Q is non-Galois (D_8)."),
    R("C26", "PROOF_DEFECT", True, 0.68, "critical", "Cross-statement inconsistency",
      "proof of Lemma 3.1.3 (l. 299): use of sigma|_k from Lemma 3.1.2 for non-Galois k",
      "Take \\(\\sigma|_k\\) as in Lemma 3.1.2.", ev26,
      ["checks/C25_descent_model.py", "checks/C27_orbit.py"], p26, "unclear",
      "Cyclic case provable from a genuine automorphism; the D_8 case reduces to the regulator identity M0*N0+M1*N1=0, which is not available."),
    R("C27", "NO_DEFECT_FOUND", False, 0.97, None, None, None, None,
      "Exact sympy iteration (`checks/C27_orbit.py`) with $s(\\gamma)=\\gamma+ax+by$, $s(x)=y$, $s(y)=-x$:\n```\n1 [1, a, b]\n2 [1, a - b, a + b]\n3 [1, -b, a]\n4 [1, 0, 0]\nS^2 on x,y: [0, -1, 0] [0, 0, -1]\n```\nThis matches the displayed exponents; $s^4=\\mathrm{id}$ and $s^2=-1$ on $X$, as required.",
      ["checks/C27_orbit.py"],
      dict(restate="s^2(gamma)=gamma x^{a-b}y^{a+b}, s^3(gamma)=gamma x^{-b}y^a.", attack="Symbolic, all a,b.",
           proof_steps="linear iteration: OK", hypothesis_ledger="Z_p-linearity of s.",
           cross_statement="Whether s exists at all is C25's issue."),
      "prove", "Matrix power; ext + ring on Fin 3 vectors."),
    R("C28", "NO_DEFECT_FOUND", False, 0.6, None, None, None, None,
      r"""Assume Lemma 3.1.3. If $a=0$, then $D_{\mathfrak q}=\langle\gamma y^b,y\rangle=\langle\gamma,y\rangle\supset I_{\mathfrak p},I_{\mathfrak q}$ with quotient $\cong\mathbb Z_p$ (generated by $x$). So its fixed field is a $\mathbb Z_p$-extension unramified outside $\{\bar{\mathfrak p},\bar{\mathfrak q}\}$ in which $\mathfrak q$ splits completely. If $b=0$, 'in the same way' works with $D_{\bar{\mathfrak q}}=\langle\gamma y^a,y^{-1}\rangle=\langle\gamma,y\rangle\supset I_{\mathfrak p},I_{\bar{\mathfrak q}}$ (unramified outside $\{\mathfrak q,\bar{\mathfrak p}\}$, $\bar{\mathfrak q}$ split). This refutes the hint. If $a+b=0$, then $D_{\bar{\mathfrak p}}=\langle\gamma x^{2a},x^{-1}\rangle=\langle\gamma,x\rangle=D_{\mathfrak p}$, as stated. The contradiction rests on [7, Lemma 3], which is not in the manuscript. A rank count (p-units with one split condition give rank 2, against 2 local log coordinates) makes it plausible under a Leopoldt-type genericity assumption. The D_8 caveat of C25/C26 carries over.""",
      [],
      dict(restate="a, b and a+b are nonzero in Z_p.",
           attack="Each degenerate case gives a Z_p-extension that is split at a p-adic prime and unramified at a 'CM-type' half; the subgroup equalities were checked.",
           proof_steps="a=0 subgroup computation: OK | b=0 'same way': OK via D_qbar | a+b=0: OK | appeal to [7, Lemma 3]: GAP (external)",
           hypothesis_ledger="Lemma 3.1.3 parametrisation; [7].", cross_statement="Depends on C26 (D_8 caveat)."),
      "unclear", "Rests on external [7, Lemma 3]; not formalisable here."),
    R("C29", "NO_DEFECT_FOUND", False, 0.9, None, None, None, None,
      "$L(k)\\subset L(k_{cyc})=\\tilde k$ by (iv), so $A(k)\\cong\\mathrm{Gal}(\\tilde k/k)/\\langle I\\rangle$. The $I_{\\bar{\\mathfrak p}}$ row $(0,a-b,a+b)$ is the sum of the other two rows, so omitting it is harmless. $\\det=a^2+b^2\\neq0$ in $\\mathbb Z_p$ because $A(k)$ is finite. Exhaustive check of the rank trichotomy (`checks/C29_rank.py`, p = 3..17, all residues): `Cor 3.1.5 trichotomy failures: 0`. 'Cyclic' is read as non-trivial cyclic (rank 2).",
      ["checks/C29_rank.py"],
      dict(restate="A(k)=coker of diag(1,[[a,b],[-b,a]]); trichotomy by rank mod p.",
           attack="All residues mod small p; for p=3 mod 4 the cyclic case is empty, which is consistent.",
           proof_steps="A(k)=Gal/<I's>: OK | presentation matrix: OK | rank<->dim: OK",
           hypothesis_ledger="(iv), and A(k)=D(k) via Lemma 3.1.3.",
           cross_statement="The parameters inherit C26's D_8 caveat."),
      "prove", "Finite linear algebra over ZMod p: rank of [[a,b],[-b,a]] vs a^2+b^2.",
      alt=["Reading 'cyclic' as including the trivial group would break the exclusivity of (i)/(ii); the non-trivial reading is intended."]),
    R("C30", "NO_DEFECT_FOUND", False, 0.97, None, None, None, None,
      "If $a,b\\not\\equiv0$, $a^2+b^2\\equiv0$ and $b\\equiv-a$, then $2a^2\\equiv0$, so $a\\equiv0$ for odd $p$, a contradiction. Exhaustive check (`checks/C30_check.py`): no witnesses for p up to 41. The claim fails only for p=2 (a=b=1), which A1 excludes. $a\\equiv b\\equiv0\\Rightarrow a+b\\equiv0$ is trivial.",
      ["checks/C30_check.py"],
      dict(restate="p odd, a,b in F_p nonzero, a^2+b^2=0 => a+b != 0; a=b=0 => a+b=0.",
           attack="The p=2 counterexample is excluded by the standing assumption.", proof_steps="2a^2=0 => a=0: OK",
           hypothesis_ledger="p odd is used.", cross_statement="Fine."),
      "prove", "In ZMod p with p an odd prime: b=-a gives 2a^2=0, and 2 is a unit."),
]
out = BASE / "audit" / "adversary_B04.json"
out.write_text(json.dumps({"reviews": reviews}, ensure_ascii=False, indent=1), encoding="utf8")
print("ok", out)
