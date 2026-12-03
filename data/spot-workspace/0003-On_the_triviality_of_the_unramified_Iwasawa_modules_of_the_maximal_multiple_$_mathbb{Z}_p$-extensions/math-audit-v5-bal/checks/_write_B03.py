import json, os
os.chdir(os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
def R(cid, conf, ev, passes, hint, note, checks=None, alt=None):
    return {"claim_id":cid,"outcome":"NO_DEFECT_FOUND","error_detected":False,"confidence":conf,
            "severity":None,"category":None,"defect_location":None,"exact_quote":None,"evidence":ev,
            "missing_hypothesis":None,"stated_elsewhere":None,"counterexample":None,"checks":checks or [],
            "passes":passes,"alternate_readings":alt or [],"prover_hint":hint,"prover_note":note,"new_claim_suggested":None}
rv=[]
rv.append(R("C15",0.93,
 "Derivation: with $K=F$ there are no ramified primes, so $\\mathcal K(G)=H_2(X(F),\\mathbb Z_p)\\cong A(F)\\wedge A(F)$ and (2.2) gives $E(F)\\otimes\\mathbb Z_p\\twoheadrightarrow A\\wedge A$ when $X(L(F))=0$. Reducing mod $p$: $\\dim_{\\mathbb F_p}(E(F)\\otimes\\mathbb Z_p)/p=r_1+r_2-1+\\nu$ (Dirichlet; torsion contributes $\\nu$) and $(A\\wedge A)/p\\cong\\wedge^2(A/p)$ has dimension $d(d-1)/2$. So $d^2-d-2r\\le0$, i.e. $d\\le(1+\\sqrt{1+8r})/2$, $r=r_1+r_2+\\nu-1\\ge0$. Script output: `C15 violations: [] count 0` over $0\\le r<400$, $0\\le d<60$; bound is tight (floor equals largest admissible $d$).",
 {"restate":"For a number field F with X(L(F))=0, d=dim A(F)/p satisfies d<=(1+sqrt(1+8(r1+r2+nu-1)))/2.",
  "attack":"Boundary r=0 (F=Q, or imaginary quadratic without mu_p): d<=1, consistent. Exhaustive check of the arithmetic implication.",
  "proof_steps":"H2(A)=A^A OK; surjectivity from (2.2) with K=F OK; rank of E(F)(x)Z_p mod p = r1+r2-1+nu OK; quadratic solve OK",
  "hypothesis_ledger":"X(L(F))=0 used for surjectivity; nu enters via torsion of units.",
  "cross_statement":"Consistent with use in Prop 2.4.1(ii) (C98)."},
 "prove","Pure arithmetic: from d(d-1)<=2r get (2d-1)^2<=1+8r, take sqrt.",["checks/C15_C98_quadratic_bound.py"]))
rv.append(R("C98",0.94,
 "$1+8(0+n/2+0-1)=4n-7$ (sympy: `4*n - 7`). For $n=2,4,6$: bound $=1,\\;2,\\;(1+\\sqrt{17})/2\\approx2.5616<3$, so $d\\le2$. $\\nu=0$ is correct: $p$ splits completely in $k$, hence is unramified, while $\\mathbb Q(\\mu_p)/\\mathbb Q$ is totally ramified at $p$, so $\\mu_p\\not\\subset k$ (implicit; noted in assumptions.md). $r_1=0$, $r_2=n/2$ since $k$ is CM (totally imaginary).",
 {"restate":"n=[k:Q] even, 2<=n<=6, r1=0,r2=n/2,nu=0: (1+sqrt(4n-7))/2<3, so integer d below it is <=2.",
  "attack":"Checked all admissible n; strict <3 holds at n=6.",
  "proof_steps":"substitution OK; evaluation OK",
  "hypothesis_ledger":"n<=6 from Prop 2.4.1(i); nu=0 from p unramified in k (not stated explicitly but follows).",
  "cross_statement":"Uses C15 with F=k; X(L(k))=0 established in C16 proof."},
 "prove","Substitute; sqrt(4n-7)<=sqrt(17)<5 for n<=6.",["checks/C15_C98_quadratic_bound.py"]))
rv.append(R("C16",0.88,
 "Step X(k~)=0 => X(L(k))=0: if $L(L(k))\\ne L(k)$ then $L(L(k))/k$ is not abelian (an abelian unramified $p$-extension of $k$ lies in $L(k)$), so $L(L(k))\\not\\subset\\widetilde k$; then $L(L(k))\\widetilde k/\\widetilde k$ is a non-trivial unramified pro-$p$ extension, whose maximal abelian quotient is non-trivial, contradicting $X(\\widetilde k)=0$. Valid. Then Cor 2.2.3 with $r_1=0$, $r_2=n/2$, $\\nu=0$, $n\\le6$ gives $d\\le2.56$, hence $d\\le2$ (C98 script).",
 {"restate":"p odd, k CM, p splits completely, Leopoldt, X(k~)=0 => dim A(k)/p <= 2.",
  "attack":"Imaginary quadratic: d<=1, consistent. No counterexample route.",
  "proof_steps":"X(L(k))=0 OK (the 'not abelian' step is brief but correct); Cor 2.2.3 application OK; numerics OK",
  "hypothesis_ledger":"split completely used for nu=0 and (i); Leopoldt used through (i).",
  "cross_statement":"Depends on (i) [k:Q]<=6 (cited [8],[14]); consistent with C98."},
 "unclear","Not formalisable (Iwasawa theory); informal argument sound.",["checks/C15_C98_quadratic_bound.py"]))
rv.append(R("C18",0.9,
 "Lemma 2.1.3 (p split, every prime above p ramifies in $k_{cyc}$) gives $\\widetilde k\\subset L(k_{cyc})$. $L(k_{cyc})\\widetilde k/\\widetilde k$ is unramified abelian, so $X(\\widetilde k)=0$ forces $L(k_{cyc})\\subset\\widetilde k$; hence $X(k_{cyc})=\\mathrm{Gal}(\\widetilde k/k_{cyc})\\cong\\mathbb Z_p^{r_2+1-1}=\\mathbb Z_p^{[k:\\mathbb Q]/2}$ (Leopoldt), with trivial $\\Gamma$-action since $\\mathrm{Gal}(\\widetilde k/k)$ is abelian.",
 {"restate":"Under STD and X(k~)=0: L(k_cyc)=k~ and X(k_cyc)=Z_p^{n/2} with trivial action.",
  "attack":"No degenerate case escapes; n/2 = r2.",
  "proof_steps":"k~ in L(k_cyc) OK; reverse inclusion OK; rank count OK",
  "hypothesis_ledger":"Leopoldt for rank r2+1; split for Lemma 2.1.3.",
  "cross_statement":"Same argument as Cor 2.3.3 proof."},
 "unclear","Informal; two inclusions of fields.",[]))
rv.append(R("C19",0.85,
 "Forward: $X(k_{cyc})\\cong\\mathbb Z_p$ surjects onto $\\mathrm{Gal}(\\widetilde k/k_{cyc})\\cong\\mathbb Z_p$ ($r_2=1$); a surjection $\\mathbb Z_p\\to\\mathbb Z_p$ is an isomorphism, so $L(k_{cyc})=\\widetilde k$. $\\mathcal K(X(k_{cyc}))$ is Prop 2.2.1 in its projective-limit form with $K=F=k_{cyc}$, $G=X(k_{cyc})$: $H_2(\\mathbb Z_p,\\mathbb Z_p)=\\wedge^2\\mathbb Z_p=0$, so $X(L(k_{cyc}))=X(\\widetilde k)=0$. Independent confirmation: the maximal unramified pro-$p$ group of $k_{cyc}$ has abelianization $\\mathbb Z_p$, hence is pro-cyclic (Burnside basis theorem), hence abelian. Converse as in C18. With $F=k$ one would get $G=\\mathrm{Gal}(\\widetilde k/k)\\cong\\mathbb Z_p^2$, $H_2\\ne0$; the notation $\\mathcal K(X(k_{cyc}))$ fixes the $K=F=k_{cyc}$ reading, which works.",
 {"restate":"k imaginary quadratic, p split: X(k~)=0 iff X(k_cyc)=Z_p.",
  "attack":"Checked the K(G) reading; Burnside argument closes it independently.",
  "proof_steps":"L(k_cyc)=k~ OK; H2=0 OK; Prop 2.2.1 infinite version GAP (limit form only sketched) but fillable; converse OK",
  "hypothesis_ledger":"split; Leopoldt automatic for imaginary quadratic.",
  "cross_statement":"Consistent with C18 and Theorem 1.1.1(I)."},
 "unclear","Informal; a pro-p group with procyclic abelianization is procyclic.",[],
 ["K(X(k_cyc)) with F=k (G=Z_p^2): H2 nonzero, argument would not apply; reading K=F=k_cyc (G=X(k_cyc)) is the intended one and works."]))
rv.append(R("C20",0.86,
 "(iv) gives $X(k_{cyc})$ finitely generated over $\\mathbb Z_p$, so $\\mu=0$. Leopoldt for $k$ implies it for $k^+$, so $\\mathrm{Gal}(\\widetilde k/k)^+$ has rank 1. With $p$ odd, $\\mathrm{Gal}(\\widetilde k/k)=\\Gamma^+\\oplus\\Gamma^-$; $H=\\mathrm{Gal}(\\widetilde k/k_{cyc})\\supseteq\\Gamma^-$ (J trivial on $\\mathrm{Gal}(k_{cyc}/k)$) and $\\Gamma/H\\cong\\mathbb Z_p$ torsion-free with $\\Gamma^+\\cong\\mathbb Z_p$ forces $H\\cap\\Gamma^+=0$, so $H=\\Gamma^-$ and J acts as $-1$. Then $X(k_{cyc}^+)\\cong X(k_{cyc})^+=0$ (restriction surjective by degree-2 disjointness, 2 invertible). Sound; the paper compresses these steps.",
 {"restate":"Under (I)-(III): mu(k_cyc/k)=0, J acts as -1 on X(k_cyc), X(k_cyc^+)=0.",
  "attack":"Checked the plus/minus rank count; nothing fails.",
  "proof_steps":"mu=0 OK; uniqueness of Z_p-ext of k^+ OK; J=-1 GAP (needs plus/minus decomposition) fillable; X(k^+_cyc)=X^+ OK (p odd)",
  "hypothesis_ledger":"Leopoldt (for k^+ via k), (iv), p odd.",
  "cross_statement":"Uses C18 (L(k_cyc)=k~)."},
 "unclear","Informal; plus/minus decomposition of Gal(k~/k) for p odd.",[]))
rv.append(R("C21",0.82,
 "(2.5) is Chevalley's ambiguous class sequence: from $0\\to P\\to I\\to Cl\\to0$ and $0\\to E\\to K^\\times\\to P\\to0$, $Cl^{G}/\\mathrm{im}(I^{G})\\cong\\ker(\\hat H^0(E)\\to\\hat H^0(K^\\times))=(E(k)\\cap N k_n^\\times)/NE(k_n)$; with non-split primes above $p$, $\\mathrm{im}(I^G)_p=i_n(A(k))D(k_n)$. $[E(k):E(k^+)]=Q\\cdot w/2$ is prime to $p$ when $\\mu_p\\not\\subset k$, so J acts trivially on the $p$-group right term. $\\varprojlim i_n(A(k))=0$: transition maps satisfy $N\\circ i_n=i_{n-1}\\circ(\\cdot p)$, killed after $\\log_p|A(k)|$ steps; the same gives $\\varprojlim D(k_n)\\cong\\varprojlim i_n(A)D(k_n)$. Inverse limits of finite groups are exact. Minor looseness: 'the norm ... maps every element to its pth power' is literally right only on the $i_n(A(k))$ part, but the needed fact (norms commute with J) holds because J normalises $\\mathrm{Gal}(k_n/k_{n-1})$ ($k_\\infty/k^+$ Galois). Not a defect.",
 {"restate":"p odd, k CM, mu_p not in k, k_inf/k Z_p-ext Galois over k^+, primes above p non-split: J acts trivially on Coker(lim D(k_n) -> X(k_inf)^Gamma).",
  "attack":"J acting on Gamma by -1 (anticyclotomic) also allowed by hypothesis; norm compatibility still holds.",
  "proof_steps":"(2.5) OK; unit index prime to p OK; J trivial on right term OK; 'norm = pth power' GAP (imprecise, conclusion true); lim i_n(A)=0 OK; limit exactness OK",
  "hypothesis_ledger":"mu_p not in k -> unit index; non-split -> Gamma trivial on D(k_n); Galois over k^+ -> J action.",
  "cross_statement":"Matches use in C22 and Cor 2.3.3."},
 "unclear","Informal Iwasawa theory; follows [25, Lemma 4.1].",[]))
rv.append(R("C22",0.85,
 "$X'(k_{cyc})\\cong\\varprojlim A(k_n)/D(k_n)=X/\\varprojlim D$ (limits of finite groups exact). For $p$ odd the minus functor $M\\mapsto M/M^+$ is exact on $\\mathbb Z_p[J]$-modules; Lemma 2.3.1 gives a cokernel with trivial J-action, so $(\\varprojlim D)^-\\cong(X^\\Gamma)^-$, hence $X'^-\\cong X^-/(X^\\Gamma)^-\\cong(X/X^\\Gamma)^-$. $k_{cyc}/k^+$ Galois with group $\\Gamma\\times\\mathrm{Gal}(k/k^+)$, so the Lemma's hypothesis holds; non-split and $\\mu_p\\not\\subset k$ are inherited from 'the assumption in Lemma 2.3.1'.",
 {"restate":"Under Lemma 2.3.1 hypotheses with k_inf=k_cyc: X'(k_cyc)^- = (X(k_cyc)/X(k_cyc)^Gamma)^-.",
  "attack":"Exactness of minus part needs 2 invertible: p odd.",
  "proof_steps":"X'=lim A/D OK; Lemma 2.3.1 -> minus iso OK; quotient OK",
  "hypothesis_ledger":"p odd for exactness; Lemma 2.3.1 hypotheses carried.",
  "cross_statement":"Consistent with C21."},
 "unclear","Informal; exactness of (-)^- for p odd.",[]))
json.dump({"reviews":rv},open("audit/adversary_B03.json","w",encoding="utf-8"),ensure_ascii=False,indent=1)
print("ok",len(rv))
