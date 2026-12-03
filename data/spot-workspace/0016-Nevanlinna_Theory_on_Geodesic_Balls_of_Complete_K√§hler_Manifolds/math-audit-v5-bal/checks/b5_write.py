import json, io, os
A = os.path.dirname(os.path.dirname(os.path.dirname(os.path.abspath(__file__)))) + os.sep
paper = io.open(A + "paper.md", encoding="utf8").read()
q28 = r"Since \(\overline{\mathbb{C}}\) is compact, we can choose a positive number \(C\) such that \(\int_{\overline{\mathbb{C}}} \Phi = 1\)."
assert q28 in paper


def R(cid, outcome, err, conf, ev, passes, hint, note, sev=None, cat=None, loc=None, quote=None,
      alt=None, checks=None, newc=None):
    return dict(claim_id=cid, outcome=outcome, error_detected=err, confidence=conf, severity=sev,
                category=cat, defect_location=loc, exact_quote=quote, evidence=ev,
                missing_hypothesis=None, stated_elsewhere=None, counterexample=None,
                checks=checks or [], passes=passes, alternate_readings=alt or [],
                prover_hint=hint, prover_note=note, new_claim_suggested=newc)


rev = []
rev.append(R("C28", "PROOF_DEFECT", True, 0.72,
r"""**Identity (10) itself is correct.** Pointwise check away from divisors (q=3, $a=0,1,-2$, $f=z^2+z/3+1/5$, non-flat $h$), comparing $\partial\bar\partial$-coefficients of both sides at high precision (`checks/C28_ricci_identity.py`):
```
point (0.3, 0.7) lhs 6.64356810406748 rhs 6.64356810406748
point (-0.5, 0.25) lhs 3.75676853874781 rhs 3.75676853874781
```
Divisor terms: with $f=[f_0:f_1]$, $f^*\Phi\propto |W(f_0,f_1)|^2\|f\|^{-4}\prod\|f,a_j\|^{-2}\log^{-2}\|f,a_j\|^{-2}/h$, giving $D_{f,ram}$ (Wronskian), $(q-2)f^*\omega_{FS}$, $-\sum(f-a_j)_0$, $+\mathcal R$ -- exactly (10).

**Defect in the set-up (9), on which (10) and the rest of the proof rest.** With the paper's spherical distance $\|\zeta,a\| = |a_0\zeta_1-a_1\zeta_0|/(\|a\|\|\zeta\|)\le 1$, equality holds at the antipode $a^*=-1/\bar a$. There $\log\|\zeta,a_j\|^{-2}$ vanishes to second order, so $\Phi\sim |\zeta-a_j^*|^{-4}\,\omega_{FS}$, which is **not integrable**: no $C>0$ gives $\int\Phi=1$. Numeric (`checks/C28_Phi_antipodal.py`, $a=1$, $a^*=-1$):
```
||ast,a||^2 = 1.0
eps=0.01  integral over eps<|z-a*|<0.1 = 124407.07
eps=0.001  integral over eps<|z-a*|<0.1 = 12565114.0
eps=0.0001  integral over eps<|z-a*|<0.1 = 1.2566358e+9
```
(grows like $\varepsilon^{-2}$). Consequently $f^*\Phi$ is non-integrable near every point where $f=a_j^*$ (a nonconstant $f$ on $\mathbb C$ hits all but at most 2 values), so $A_\xi=\infty$ in the Lemma 3.6 step and $\int_{\mathbb C}N_f(r,\zeta)\Phi(\zeta)\le c_0T_f(r)$ fails as written. Standard repair (Carlson-Griffiths): use $\log^2(\mu\|\zeta,a_j\|^{-2})$ with $\mu>1$; then (10) holds with $\log\log(\mu\|f,a_j\|^{-2})$ and the proof goes through. Hence minor.""",
{"restate": "(9) Phi = C omega_FS / prod ||zeta,a_j||^2 log^2 ||zeta,a_j||^{-2}, normalised to mass 1; (10) dd^c[log xi] = (q-2) f*omega_FS - sum (f-a_j)_0 + D_ram + R - 2 sum dd^c log log ||f,a_j||^{-2} as currents, with f*Phi = xi alpha.",
 "attack": "Pointwise Laplacian check of (10) passes. Integrability of Phi fails at the antipodes of a_j (where ||.,a_j|| = 1).",
 "proof_steps": "Ric(omega_FS)=2 omega_FS: OK; Wronskian -> D_ram: OK; -dd^c log h = R: OK; 'C-bar compact so choose C with int Phi = 1': WRONG (|zeta-a*|^{-4} singularity).",
 "hypothesis_ledger": "Implicitly uses ||f,a_j|| < 1 (log log finite); fails at antipodes.",
 "cross_statement": "Same Phi feeds Lemma 3.6 (k = xi must be locally integrable) and int N(r,zeta) Phi <= c0 T in the proof of Thm 3.4; both inherit the defect."},
"prove", "(10) is a direct Laplacian computation off divisors; the normalisation needs the mu>1 fix.",
sev="minor", cat="Domain/Constraint violation",
loc="proof of Theorem 3.4, definition (9) and the normalisation sentence after it",
quote=q28, checks=["checks/C28_ricci_identity.py", "checks/C28_Phi_antipodal.py"],
alt=["If the distance were normalised so that log||.||^{-2} stays bounded away from 0 (e.g. log^2(mu/||.||^2), mu>1), Phi is integrable and there is no error; with the paper's own definition ||.,.|| <= 1 with equality at antipodes."],
newc="Normalisation of the singular volume form (9): there is C>0 with int Phi = 1 (false as written: Phi is not integrable at the antipodal points of the a_j)."))

rev.append(R("C29", "NO_DEFECT_FOUND", False, 0.85,
r"""Apply $\int_{r_0}^r\frac{dt}{t}\int_{D(t)}$ to (10). Integration by parts: $\int_{r_0}^r\frac{dt}{t}\int_{D(t)}\mu=\int_{D(r)}\log\frac{r}{|\hat x|}\mu-\int_{D(r_0)}\log\frac{r_0}{|\hat x|}\mu$. With $dd^cu=\frac{1}{4\pi}\Delta u\,dV$ and $g_r=\frac1\pi\log\frac r{|\hat x|}$ this is $\frac14\int g_r\Delta u\,dV$ minus the $r_0$ term, which by Dynkin equals $\frac12\int_{C(r)}u\,d\pi^r_o$ + const. So LHS $=\frac12\int\log\xi\,d\pi$ + O(1) and $-2\sum dd^c\log\log$ gives $-\sum\int\log\log\,d\pi$: coefficients correct. Inequality: at a zero of $f-a_j$ ($a_j\in\mathbb C$) of multiplicity $m$, $D_{f,ram}$ has multiplicity $m-1$; the $a_j$ are distinct so supports are disjoint, and $D_{ram}\ge0$ elsewhere; hence $\sum_j(N_f(r,a_j)-\overline N_f(r,a_j))\le N(r,D_{f,ram})$. OK.""",
{"restate": "(1/2) int_{C(r)} log xi dpi = (q-2)T - sum N + N(r,D_ram) + T(r,R) - sum int loglog dpi + O(1) >= same with N-bar and without N_ram.",
 "attack": "Checked the 1/2 against g_r = (1/pi) log(r/|x|) and dd^c = (1/4pi) Delta dV; checked direction of N - N_ram <= N-bar.",
 "proof_steps": "integration by parts OK; Dynkin OK; N - N-bar <= N_ram OK.",
 "hypothesis_ledger": "a_j finite needed (poles separate): given. Inherits the (9) integrability issue only via finiteness of the log xi circle integrals (reported on C28).",
 "cross_statement": "Consistent with the normalisations in (5), (7), (8)."},
"prove", "Integrate (10) against the Green function; ramification bound N - N-bar <= N_ram."))

rev.append(R("C30", "NO_DEFECT_FOUND", False, 0.88,
r"""$d\pi^r_o$ is a probability measure and $\log\|f,a_j\|^{-2}\ge0$, so Jensen for concave $\log$ gives the first inequality. $\int\log\|f,a\|^{-2}d\pi=2m_f(r,a)$, so the equality holds up to $\log2$ = O(1). By FMT $m_f\le T_f-N_f+O(1)\le T_f+O(1)$ since $N_f\ge0$; $\log(T+O(1))\le\log T+O(1)$ once $T_f$ is bounded below by a positive constant (true for $r$ away from $r_0$, $f$ nonconstant).""",
{"restate": "int loglog||f,a||^{-2} dpi <= log int log||f,a||^{-2} dpi = log m + O(1) <= log T + O(1).",
 "attack": "log 2 factor is O(1); m = 0 gives log m = -inf, trivially fine.",
 "proof_steps": "Jensen OK; = log(2m) OK; FMT OK.",
 "hypothesis_ledger": "harmonic measure has mass 1: OK; T bounded below needed for the last O(1).",
 "cross_statement": "Uses Thm 3.2 as stated."},
"prove", "Jensen on a probability measure plus FMT m <= T + O(1).",
alt=["'O(1)' read as r -> R^S with r bounded away from r0."]))

rev.append(R("C23", "NO_DEFECT_FOUND", False, 0.7,
r"""The statement with counting $N$ is implied by what the proof derives with $\overline N\le N$ (via C29), so the $N$/$\overline N$ difference from Theorem I is not an inconsistency (3.4 is the weaker form). Lemma 3.6 chain: Lemma 3.5 applied to $A$ and to $rA'$ gives $(rA')'\le r^{1+\delta}\gamma^{2+\delta}A^{(1+\delta)^2}$, matching the stated exponents; Jensen $\int\log\xi\le\log\int\xi$ OK; $f^*\Phi=\xi\,dV/\pi$ so the factor $\pi$ goes into O(1); change of variables $\int_{D(r)}f^*\Phi=\int n(r,\zeta)\Phi$ and FMT give $\le c_0T_f$. Lemma 3.5 needs $h\to\infty$, which can fail when $R<\infty$ and $A_\xi$ stays bounded, but its conclusion still holds for bounded nondecreasing $h$ with $h(r_0)>0$ ($\int_E\gamma\le\int h'/h^{1+\delta}<\infty$).

Gaps (repairable, not flagged here): (i) the singular volume form (9) is non-integrable at antipodes of the $a_j$ (reported on C28; repaired by $\log^2(\mu/\|\cdot\|^2)$, $\mu>1$); as written $A_\xi=\infty$ and $\int N(r,\zeta)\Phi\le c_0T$ fails. (ii) Lemma 3.6's proof uses $\int_{D(r)}k\,dV=\int_0^rdt\int_{C(t)}k\,d\sigma$, omitting the co-area weight $1/|\nabla|L||=1/\|\mathscr S\|$; e.g. $\mathscr S=c\,dz$ on flat $\mathbb C$: $\frac{d}{dr}\mathrm{Area}(D(r))=2\pi r/|c|^2$ but $\mathrm{len}(C(r))=2\pi r/|c|$. Corrected, the bound carries $\|\mathscr S\|^2_{r,\sup}$; in Theorem 3.4 this only changes the O-constant in front of $\log\|\mathscr S\|_{r,\sup}$ (route to Lemma 3.6's own claim). (iii) The proof text is interleaved with Theorem 3.7 material ('Combining this with Theorem 3.4') -- extraction disorder, not mathematics.""",
{"restate": "S-exhausted (S,h;S), gamma > 0 locally integrable with int gamma = inf, f nonconstant meromorphic, distinct a_j in C, delta > 0: (q-2)T + T(r,R) <= sum N(r,a_j) + O(log T + log||S||_sup + log gamma + delta log r) off E_delta with int_E gamma < inf.",
 "attack": "C with gamma = 1 and disc with gamma = 1/(1-r) reduce to classical SMTs; no counterexample.",
 "proof_steps": "(9) normalisation WRONG but repairable (C28); (10) OK; Dynkin integration OK; (11) OK; Lemma 3.6 application GAP (co-area weight, absorbed in O); Jensen OK; Fubini OK given integrable Phi.",
 "hypothesis_ledger": "gamma > 0 implicit (log gamma); 'integrable' must mean locally integrable; a_j in C used in N - N_ram <= N-bar.",
 "cross_statement": "Theorem I (C38) states N-bar -- stronger, proved by the same argument; consistent."},
"unclear", "Not formalisable; true after the mu>1 fix of (9) and the co-area correction in Lemma 3.6.",
alt=["'gamma integrable on (0,R) with int = inf' is literally self-contradictory; read as locally integrable."]))

rev.append(R("C38", "NO_DEFECT_FOUND", False, 0.72,
r"""Theorem I has $\overline N$; the proof of 3.4 actually establishes the $\overline N$ form (second line of the C29 display, then (12)+(13)). Since $\overline N\le N$, Theorem I is stronger than Theorem 3.4 as stated; the label 'Theorem I (Theorem 3.4)' pairs two formulations but neither is false. Same repairable gaps as C23 (non-integrable $\Phi$ in (9), co-area weight in Lemma 3.6). The result is the standard truncated SMT for parabolic/hyperbolic exhaustions and is true.""",
{"restate": "As C23 with N-bar in place of N.", "attack": "Specialisations to C and the disc give classical truncated SMTs, which are true.",
 "proof_steps": "via C29 second line OK; rest as C23.", "hypothesis_ledger": "as C23",
 "cross_statement": "Theorem 3.4 states N (weaker); no contradiction."},
"unclear", "Same proof as Theorem 3.4 using N - N_ram <= N-bar.",
alt=["If 'Theorem I (Theorem 3.4)' is read as asserting identical statements, the N vs N-bar mismatch is a labelling inconsistency only."]))

rev.append(R("C39", "NO_DEFECT_FOUND", False, 0.9,
r"""On $\mathbb C$ with $\mathscr S=dz$ and the Euclidean metric: $\|dz\|=1$, $K\equiv0$ so $T(r,\mathscr R)=0$, $\log\gamma=0$. Changing the base radius from $r_0$ to $0$ or $1$ changes $T$ and $\overline N$ by O(1) (classical $\overline N=\int_0^r\frac{\bar n(t)-\bar n(0)}{t}dt+\bar n(0)\log r$ equals the paper's $\int_{r_0}^r\bar n(t)/t\,dt$ + const). Ahlfors-Shimizu and Nevanlinna $T$ differ by O(1). The conclusion is weaker than the classical $(q-1)T\le\sum\overline N(r,a_j)+\overline N(r,\infty)+O(\log T+\log r)$. The index typo $\sum_{i=1}^q\overline N(r,a_j)$ is cosmetic.""",
{"restate": "f nonconstant meromorphic on C, distinct a_j in C: (q-2)T <= sum N-bar(r,a_j) + O(log T + delta log r) off a finite-measure set.",
 "attack": "Implied by the classical SMT.", "proof_steps": "specialisation OK",
 "hypothesis_ledger": "gamma = 1 allowed since R = inf (Lemma 3.5 remark).", "cross_statement": "consistent with Theorem I."},
"unclear", "Classical SMT; specialisation of Theorem I with gamma = 1 and the flat metric."))

rev.append(R("C32", "NO_DEFECT_FOUND", False, 0.8,
r"""Claim: for each $C\ge0$ there is a (conformal) metric $h$ on $S$ with $-C\le K\le0$. True: the flat metric $h=|\varphi|^2$ induced by the nowhere-vanishing form $\mathscr S$ (Remark 1.1) has $K\equiv0$. Via uniformization, a noncompact $S$ is covered by $\mathbb C$ (flat metric descends) or $\mathbb D$ (curvature $-1$, rescalable to $-C$ for $C>0$); for $C=0$ and hyperbolic $S$ uniformization alone gives no flat metric, but $|\mathscr S|^2$ does (completeness is not required). The sentence is not load-bearing: Theorem 3.7 assumes the curvature bound for the given $h$.""",
{"restate": "For each C >= 0 there exists h with -C <= K <= 0.",
 "attack": "C = 0, hyperbolic S: uniformization gives K = -1 only, but |S|^2 is flat.",
 "proof_steps": "justification slightly misattributed; statement true.",
 "hypothesis_ledger": "completeness not required.", "cross_statement": "Remark 1.1 supplies the flat metric."},
"prove", "Take h = |phi|^2 from S (K = 0).",
alt=["If 'metric' meant complete metric: open Riemann surfaces still carry complete conformal flat metrics (known), so true either way."]))

rev.append(R("C52", "NO_DEFECT_FOUND", False, 0.8,
r"""Poincare disc, $K\equiv-1$, geodesic balls: $T(r,\mathscr R)=\frac12\int g_rK\,dV=-\frac12E_o[\tau_r]$ (BM generated by $\Delta/2$). The radial ODE $\frac12(u''+\coth\rho\,u')=-1$ gives $E\tau_r=4\log\cosh(r/2)\sim2r$, so $T(r,\mathscr R)\approx-r$ up to the $r_0$ constant: 'best lower bound $O(-r)$' is correct, and $-r^2\le T\le0$ holds (`checks/C52_poincare.py`):
```
1 T=-Etau/2= -0.24022901  -r^2= -1  T/r= -0.240229
10 T=-Etau/2= -8.6137964  -r^2= -100  T/r= -0.86138
50 T=-Etau/2= -48.613706  -r^2= -2500  T/r= -0.972274
```""",
{"restate": "For D with the Poincare metric, -r^2 <= T(r,R) <= 0 from [4], while the true order is -r.",
 "attack": "explicit expected-exit-time computation.", "proof_steps": "cited; computation agrees.",
 "hypothesis_ledger": "geodesic radius r.", "cross_statement": "motivational; consistent with Theorem 3.7's C r^2 form."},
"prove", "T(r,R) = -2 log cosh(r/2) + const for the hyperbolic disc.", checks=["checks/C52_poincare.py"]))

for r in rev:
    if r["exact_quote"]:
        assert r["exact_quote"] in paper
io.open(A + "math-audit-v5-bal/audit/adversary_b5.json", "w", encoding="utf8").write(
    json.dumps({"reviews": rev}, ensure_ascii=False, indent=1))
print("ok", len(rev))
