import json, io, os
here = os.path.dirname(os.path.abspath(__file__))
audit = os.path.dirname(here)
paper = io.open(os.path.join(os.path.dirname(audit), 'paper.md'), encoding='utf8').read()
CK = "checks/C43_pro_p_vs_open_GL2.py"
ck_out = "l=2: 16 = l^4 True; l=3: 81 = l^4 True; l=5: 625 = l^4 True (|ker(GL2(Z/l^2)->GL2(Z/l))|)"
prop_ev = ("$G=\\mathrm{Gal}(K_\\infty/K)$ with $K_\\infty=K(E[\\ell^\\infty])$ is an open subgroup of $GL_2(\\mathbb Z_\\ell)$ (l. 303, l. 47). "
 "An open subgroup contains $U_n=1+\\ell^n M_2(\\mathbb Z_\\ell)$, which has a finite quotient of order $\\ell^4$ (script: " + ck_out + "); "
 "closed subgroups and finite quotients of a pro-$p$ group are $p$-groups, so for $p\\ne\\ell$ $G$ is never pro-$p$. "
 "Independently, $K_{cyc}\\subset K_\\infty$ (l. 658), so $G$ surjects onto $\\mathrm{Gal}(K_{cyc}/K)\\cong\\mathbb Z_\\ell$, not pro-$p$. "
 "Hence the hypothesis 'G is pro-p' is unsatisfiable and the statement as printed is vacuous; the intended hypothesis is "
 "evidently pro-$\\ell$ (CSS03b Prop 2.13 is stated for G pro-p with p the coefficient prime, here $\\ell$; the Nakayama step "
 "'S(E/K_inf)^dual f.g. over Lambda(H)' from f.g. coinvariants needs Lambda(H) local, i.e. H pro-$\\ell$). The paper elsewhere "
 "systematically writes p for $\\ell$ (ord_p, M[p^inf] in Cor 2.17 and the Part II strategy paragraph), so this is a p/$\\ell$ slip, "
 "but as printed the Part II main theorem asserts nothing. With pro-$\\ell$ the theorem is a restricted special case "
 "(pro-$\\ell$ forces $q\\equiv1 \\bmod \\ell$ and an $\\ell$-group image on $E[\\ell]$), not the general $GL_2(\\mathbb Z_\\ell)$ statement the abstract advertises.")
reviews = [
 {"claim_id":"C43","outcome":"PROOF_DEFECT","error_detected":True,"confidence":0.7,"severity":"minor",
  "category":"Cross-statement inconsistency","defect_location":"Proposition 6.2 statement (l. 688) vs l. 303 and proof l. 690-695",
  "exact_quote":"a pro-\\( p \\) group. Then,",
  "evidence":prop_ev,"missing_hypothesis":"G = Gal(K_inf/K) pro-l (and torsion-free, needed for Howson's mu via Omega(G)-ranks); printed as pro-p",
  "stated_elsewhere":None,"counterexample":"Every admissible (E, K): G open in GL_2(Z_l) is never pro-p (finite quotient of order l^4; surjection onto Z_l).",
  "checks":[CK],
  "passes":{"restate":"E/K non-isotrivial, G pro-p => mu_G(S(E/K_inf)^dual) = mu_Gamma(S(E/K_cyc)^dual).",
   "attack":"Hypothesis pro-p is incompatible with G open in GL_2(Z_l), p != l; statement vacuous.",
   "proof_steps":"Pal14 Thm4.4 control (finite ker, cofin.gen. coker): OK (cited). Wit20: S(E/K_cyc)^dual f.g. Z_l: OK. Nakayama => f.g. over Lambda(H): GAP, needs H pro-l (never pro-p). CSS03b Prop2.13 analogue: needs G pro-l, no l-torsion: GAP.",
   "hypothesis_ledger":"'pro-p' never used (cannot be); what is used is pro-l. Non-isotrivial used for Pal14/Wit20.",
   "cross_statement":"Contradicts l. 303 (G open in GL_2(Z_l)) and l. 658 (K_cyc subset K_inf)."},
  "alternate_readings":["literal pro-p: vacuously true, says nothing","pro-l: meaningful, plausibly true by CSS03b Prop 2.13 analogue"],
  "prover_hint":"unclear","prover_note":"Literal statement is vacuous (hypothesis never satisfiable); the formalisable core is that an open subgroup of GL2(Z_l) is not pro-p.",
  "new_claim_suggested":None},
 {"claim_id":"C44","outcome":"PROOF_DEFECT","error_detected":True,"confidence":0.7,"severity":"minor",
  "category":"Cross-statement inconsistency","defect_location":"Theorem 6.3 statement (l. 700)",
  "exact_quote":"is pro-\\( p \\)",
  "evidence":prop_ev+" Given pro-l, the deduction mu_Gamma(S(E/K_cyc)^dual)=0 from f.g. over Z_l (GJS22 / Wit20) is OK, and the theorem follows from Prop 6.2.",
  "missing_hypothesis":"G pro-l (printed pro-p)","stated_elsewhere":None,
  "counterexample":"Same as C43: no trivialising extension has pro-p Galois group.","checks":[CK],
  "passes":{"restate":"K_cyc, K_inf = K(E[l^inf]) with G pro-p, E non-isotrivial => mu_G = mu_Gamma = 0.",
   "attack":"Hypothesis unsatisfiable.","proof_steps":"f.g. over Z_l => mu_Gamma=0: OK. Prop 6.2 => equality: inherits C43.",
   "hypothesis_ledger":"pro-p unusable; non-isotrivial used.","cross_statement":"Contradicts l. 303, l. 47 (open in GL_2(Z_l)); abstract claims general GL_2(Z_l)-extension."},
  "alternate_readings":["literal pro-p: vacuous","pro-l: true modulo C43"],
  "prover_hint":"unclear","prover_note":"Vacuous as printed; substantive content not formalisable in Mathlib.","new_claim_suggested":None},
 {"claim_id":"C06","outcome":"PROOF_DEFECT","error_detected":True,"confidence":0.68,"severity":"minor",
  "category":"Cross-statement inconsistency","defect_location":"Theorem 1.5 statement (l. 49)",
  "exact_quote":"such that G = Gal(K∞/K) is pro-p",
  "evidence":"Restatement of Theorem 6.3; same defect. Two lines earlier (l. 47) the paper itself says 'The Galois group of K∞ over K is an open subgroup of GL₂(Z_ℓ)', which is never pro-p for p != l. "+prop_ev,
  "missing_hypothesis":"G pro-l (printed pro-p)","stated_elsewhere":None,"counterexample":"Same as C43.","checks":[CK],
  "passes":{"restate":"Same as C44.","attack":"Hypothesis contradicts l. 47 directly.","proof_steps":"No proof; refers to Thm 6.3.","hypothesis_ledger":"As C44.","cross_statement":"Consistent with Thm 6.3 (same slip), inconsistent with l. 47."},
  "alternate_readings":["literal pro-p: vacuous","pro-l: meaningful"],
  "prover_hint":"unclear","prover_note":"Duplicate of C44.","new_claim_suggested":None},
 {"claim_id":"C42","outcome":"NO_DEFECT_FOUND","error_detected":False,"confidence":0.65,"severity":None,"category":None,
  "defect_location":None,"exact_quote":None,
  "evidence":"H-cohomology of $0\\to S\\to H^1(G_S(K_\\infty),E[\\ell^\\infty])\\to\\prod J_v\\to0$: $H^1(H,S)=\\mathrm{coker}(H^1{}^H\\to J^H)=0$ by (12); $H^{i+1}(H,S)\\cong H^i(H,J)=0$ for $i\\ge1$ once $H^i(H,H^1)=0$ and $H^i(H,J_v)=0$. Structure matches CSS03a Lemmas 2.3-2.5. Gaps: surjectivity of $\\lambda(K_\\infty)$ and of the invariant sequence (12) are only cited 'by similar arguments'; $H^i(H,H^1(G_S(K_\\infty),E[\\ell^\\infty]))=0$ needs $H^2(G_S(K_\\infty),E[\\ell^\\infty])=0$ (BV14 Prop 4.5, used in App. A) and finite $cd_\\ell(H)$ ($\\ell\\ge5$ => no $\\ell$-torsion in $GL_2(\\mathbb Z_\\ell)$); 'F_inf' is a typo for K_inf. No concrete failure found.",
  "missing_hypothesis":None,"stated_elsewhere":"l >= 5 at l. 658","counterexample":None,"checks":[],
  "passes":{"restate":"H = Gal(K_inf/K_cyc); H^i(H,S(E/K_inf))=0 for i>=1.","attack":"No degenerate instance; l>=5 ensures cd_l H finite.",
   "proof_steps":"surjectivity (Pal14): cited OK; (12): GAP (cited analogy); H^i(H,H^1)=0: GAP, needs H^2(G_S(K_inf),E[l^inf])=0; H^i(H,J_v)=0 via Sec07: OK; long exact sequence: OK.",
   "hypothesis_ledger":"non-isotrivial (Pal14 openness); l>=5 implicit for cd.","cross_statement":"Uses no pro-l hypothesis; consistent."},
  "alternate_readings":[],"prover_hint":"unclear","prover_note":"Galois cohomology not in Mathlib; only the abstract long-exact-sequence step is formalisable.","new_claim_suggested":None},
 {"claim_id":"C45","outcome":"PROOF_DEFECT","error_detected":True,"confidence":0.7,"severity":"minor",
  "category":"Invalid inference","defect_location":"proof of Theorem A.1, l. 744 (finiteness claim) as used in Case 2 (l. 773-800); also l. 748, 751, 758",
  "exact_quote":"Now, we claim that for i = 2, 3, ker(g_i) and coker(g_i) are finite, which shows that ker(g₁) and coker(g₁) are finite.",
  "evidence":("The proof rests on ker(g_1), coker(g_1) finite (l. 742: 'suppose ker(g1) and coker(g1) are both finite'), deduced from finiteness of ker/coker of g_2, g_3. "
   "For $\\mathcal K=K_\\infty$ this fails: (a) $K_\\infty=K(E[\\ell^\\infty])$ so $E_i[\\ell^\\infty](K_\\infty)=E_i[\\ell^\\infty]\\cong(\\mathbb Q_\\ell/\\mathbb Z_\\ell)^2$ is infinite, contrary to l. 758 'E₁[ℓ^∞](K_∞) and E₂[ℓ^∞](K_∞) and A are all finite', so 'calculations similar to Case 1' (l. 800) do not transfer; "
   "ker(g_2) is then all of $H^1(G_S(K_\\infty),A)$ (the map $E_1[\\ell^\\infty]\\to E_2[\\ell^\\infty]$ is onto), which contains S-unit Kummer classes ($\\mu_\\ell\\subset K_\\infty$) of unbounded rank, hence is infinite. "
   "(b) For v in S ramified in $K_\\infty$ the decomposition group has dimension <= 2 inside the 4-dimensional $G_\\infty$, so infinitely many w lie above v, and the paper's own formula $\\ker(g_{3,v})=\\prod_{w|v}H^1(K_{\\infty,w},A)$ (l. 776) is an infinite product, with nonzero factors at potentially-good bad primes ($H^1=\\mathrm{Hom}(\\mathbb Z_\\ell(1),A)\\cong A$). The paper itself treats it as an induced module via Shapiro (l. 779), contradicting the finiteness claim. "
   "So finiteness of ker g_1 / coker g_1 is not established in Case 2, and Cor 2.17 is applied without it. Further slips: l. 748 gives coker(g_2) = H^1 (should be $H^2(G_S(K_{cyc}),A)$, using $H^2(K_{cyc},E_1[\\ell^\\infty])=0$, not $E_2$); l. 773 gives ker(g_2) = H^0(G_S(K),A), impossible for a kernel of maps between H^1's; l. 751 claims the absolute Galois group of $K_{cyc,w}$ is $\\prod_{r\\ne\\ell}\\mathbb Z_r$, ignoring tame inertia $\\mathbb Z_\\ell(1)$, so triviality of ker/coker g_3 at bad primes is unjustified; Cor 2.17/Prop 2.18 require G without torsion, but Appendix A allows any $\\ell\\ne p$ ($\\ell=2,3$) and G open in $GL_2(\\mathbb Z_\\ell)$ typically contains $-I$. "
   "The conclusion itself is likely true (for K_cyc both mu vanish by Wit20; for K_inf by Thm 6.3 under pro-l), so severity minor."),
  "missing_hypothesis":None,"stated_elsewhere":None,"counterexample":None,"checks":[],
  "passes":{"restate":"K in {K_cyc, K_inf}, phi: E_1 -> E_2 isogeny, S(E_i/K)^dual Lambda(G)-torsion => mu equal.",
   "attack":"For K_cyc both mu = 0 (Wit20), so equality is trivially true; K(E_1[l^inf]) = K(E_2[l^inf]) since an isogeny is onto on l-divisible groups.",
   "proof_steps":"Prop 2.18 reduction: OK if G torsion-free; finiteness claim l.744: WRONG for K_inf; Case 1 coker g2 (l.748): WRONG (H^1 for H^2); local triviality l.751: GAP; HS / global EC = 1 (Mil86): OK; Case 2 ker g2 (l.773): WRONG; local Shapiro/HS: OK; 'similar to Case 1' for g2 over K_inf: WRONG (E_i[l^inf](K_inf) infinite).",
   "hypothesis_ledger":"torsion used via Prop 2.18; non-isotrivial used for finite torsion over K_cyc; l>=5 / torsion-free G not stated in Appendix but needed for Howson.",
   "cross_statement":"Contradicts the definition K_inf = K(E[l^inf]) (l. 303) at l. 758; ker(g_3) finite vs infinite product at l. 776."},
  "alternate_readings":["l. 756-758 could be a K_inf/K_cyc typo inside Case 1, but Case 2 then relies on it for K_inf, where it is false"],
  "prover_hint":"unclear","prover_note":"Not formalisable; conclusion likely true via mu = 0 for both curves, proof defective in Case 2.","new_claim_suggested":"Proof step of Thm A.1: for K = K_inf, ker(g_i), coker(g_i) (i=2,3) are finite (l. 744) -- false."},
 {"claim_id":"C52","outcome":"NO_DEFECT_FOUND","error_detected":False,"confidence":0.85,"severity":None,"category":None,
  "defect_location":None,"exact_quote":None,
  "evidence":"F is algebraically closed in K = F(t), so j(E) not in F <=> j transcendental over F_p <=> E non-isotrivial. In char p, End_{Kbar}(E) != Z (ordinary CM or supersingular) forces j algebraic over F_p, hence j in F; so j not in F => no CM, and conversely isotrivial curves always have CM over Kbar, so 'no CM' and 'non-isotrivial' coincide. Openness of Gal(K(E[l^inf])/K) in GL2(Z_l) for non-isotrivial E is Igusa's theorem (cited via Pal14 §4). Minor: 'Another p-adic Lie extension' (l. 301) should read l-adic.",
  "missing_hypothesis":None,"stated_elsewhere":None,"counterexample":None,"checks":[],
  "passes":{"restate":"j(E) not in F => E has no CM; such E are non-isotrivial; G_inf open in GL2(Z_l).","attack":"Isotrivial twists, supersingular curves: all have j in F.","proof_steps":"Cited; standard.","hypothesis_ledger":"K = F(t), F finite.","cross_statement":"Consistent with use in §6."},
  "alternate_readings":["'this property' = j not in F (definition of non-isotrivial): correct","'this property' = no CM over Kbar: equivalent in char p, also correct"],
  "prover_hint":"unclear","prover_note":"CM theory of elliptic curves over function fields is not in Mathlib.","new_claim_suggested":None},
 {"claim_id":"C54","outcome":"NO_DEFECT_FOUND","error_detected":False,"confidence":0.75,"severity":None,"category":None,
  "defect_location":None,"exact_quote":None,
  "evidence":"(i) cited Pal14 Thm 3.12: standard. (ii) f.g. over Z_l of S(E/K_cyc)^dual plus Pal14 Thm 4.4 control gives S(E/K_inf)^dual f.g. over Lambda(H); since K_cyc subset K_inf, G/H = Z_l so dim H < dim G and a Lambda(H)-f.g. module is Lambda(G)-torsion. Relies on Nakayama over Lambda(H) (pro-l or open-subgroup reduction) as in Prop 6.2. 'For an arbitrary abelian variety A' reuses A, which in Appendix A denotes ker(phi): notational only.",
  "missing_hypothesis":None,"stated_elsewhere":None,"counterexample":None,"checks":[],
  "passes":{"restate":"S(A/K_cyc)^dual f.g. torsion Lambda; S(E/K_cyc)^dual f.g. Z_l; S(E/K_inf)^dual Lambda(G)-torsion.","attack":"No instance found.","proof_steps":"Cited; dimension argument OK.","hypothesis_ledger":"E non-isotrivial implicit.","cross_statement":"Consistent with Prop 6.2 proof (same citations)."},
  "alternate_readings":[],"prover_hint":"unclear","prover_note":"Cited arithmetic results; not formalisable.","new_claim_suggested":None},
]
for r in reviews:
    q = r["exact_quote"]
    if q is not None:
        assert q in paper, (r["claim_id"], q)
json.dump({"reviews": reviews}, io.open(os.path.join(audit, 'audit', 'adversary_A5.json'), 'w', encoding='utf8'), ensure_ascii=False, indent=1)
print("ok", len(reviews))
