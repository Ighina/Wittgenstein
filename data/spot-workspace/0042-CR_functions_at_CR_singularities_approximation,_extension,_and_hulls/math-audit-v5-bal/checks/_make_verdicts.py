import json, glob

rev = {}
for f in sorted(glob.glob('audit/adversary_*.json')):
    for r in json.load(open(f, encoding='utf-8'))['reviews']:
        rev[r['claim_id']] = r
claims = json.load(open('audit/claims.json', encoding='utf-8'))['claims']
aud = {}
for f in sorted(glob.glob('audit/statement_audit_*.json')):
    for a in json.load(open(f, encoding='utf-8'))['audits']:
        aud[a['claim_id']] = a


def devs(c):
    return aud.get(c, {}).get('deviations', []) or []


V = {}


def ok(c, conf, note):
    r = rev[c]
    V[c] = dict(audit_status='REVIEWED_OK', error_detected=False, confidence=min(conf, 0.85), severity=None,
                category=None, exact_quote=None, evidence=r.get('evidence', ''),
                reasoning=note, channels=['adversary'])


for c, conf, note in [
    ('C01', .85, 'Adversary: CR_P => CR and CR_H => CR_P are standard; CR_H in C^k needs k <= l, which is the stated range.'),
    ('C04', .70, 'Adversary: M_CR open by definition, dense by semicontinuity of dim T^{0,1}; the "f CR iff f|M_CR CR" step is not argued for continuous f with a fat singular set, but no counterexample was found.'),
    ('C05', .85, 'Adversary: both inclusions standard (uniform limits; local Taylor series on a polydisc).'),
    ('C06', .85, "Adversary: Severi's theorem applies (non-generic CR M via the intrinsic complexification) plus Theorem 2.3(i)."),
    ('C07', .80, 'Adversary: Baouendi-Treves gives CR in CR_P for C^2 CR M; reverse inclusion holds on any C^1 M.'),
    ('C09', .80, 'Adversary: each observation follows from the definitions as described in the introduction; Definition 3.1 has no body in the manuscript.'),
    ('C10', .75, 'Adversary: z_n real on M, so the pole i*eps is off M and approaches q. Orchestrator caveat: if z_n is constant on M (e.g. a complex submanifold of {z_n=0}), 1/(z_n - i eps)|M is constant and gives no obstruction; the sentence implicitly assumes z_n non-constant on M near q. Not promoted to a finding.'),
    ('C11', .85, 'Adversary: maximum modulus on P o phi, induction on k.'),
    ('C14', .80, 'Adversary: zero-count / Kontinuitaetssatz argument along the shrinking family is sound.'),
    ('C16', .62, 'Adversary: holds when X in (5) is read as its closure (the proof discusses z3 = 0 discs, which (5) as printed does not contain, so (5) is not compact as printed); hypotheses on phi_k satisfiable (checks/C16_sequence.py).'),
    ('C17', .85, 'Adversary (sympy, checks/C17_levi.py): Levi form diag(eps+4|z1|^2, eps-4|z2|^2) = eps*I at 0; affine discs attach for eps = 0.'),
    ('C18', .85, 'Adversary (checks/C18_C19_C20.py): tangent plane complex only at z = 0.'),
    ('C20', .80, 'Adversary: valid at image level; as maps, discs B(zeta)/sqrt(n) with B a finite Blaschke product are also attached, so "only the phi_n" holds up to reparametrisation.'),
    ('C21', .75, 'Adversary: as C20, finitely many disc images (up to reparametrisation, excluding constant discs).'),
    ('C27', .85, 'Adversary: X is two discs meeting only at q with |z3| = 1 on X; continuations of sqrt(z3) give i and -i at (0,0,-1). Rests on C25 (proved) and C26 (proved).'),
]:
    ok(c, conf, note)

for c in ('C02', 'C03'):
    r = rev[c]
    V[c] = dict(audit_status='NOT_FORMALIZABLE', error_detected=False, confidence=r.get('confidence', .55), severity=None,
                category=None, exact_quote=None, evidence=r.get('evidence', ''),
                reasoning='Proof is a pointer to Theorems 5.1/7.1/8.1, which are not in the (truncated) manuscript; neither Lean nor the adversary could check it. Adversary found the cross-references not inconsistent.',
                channels=['adversary'])


def rerr(c, conf, sev, cat, reasoning):
    r = rev[c]
    V[c] = dict(audit_status='REVIEWED_ERROR', error_detected=True, confidence=min(conf, .85), severity=sev,
                category=cat, exact_quote=r.get('exact_quote'), evidence=r.get('evidence', ''),
                reasoning=reasoning, channels=['adversary'])


rerr('C08', .62, 'minor', 'Misapplied result',
     'Adversary: in the non-generic simply connected case local holomorphic extensions are not unique, so the monodromy theorem has no single germ to continue; proof gap, no counterexample to the conclusion. Confidence below the 0.7 finding threshold.')
rerr('C12', .70, 'minor', 'Definition boundary case',
     'Adversary: with strict monotonicity, q is never in SADH_q(X) (distance 0 at t=0 and t=1), whereas the relaxed (non-decreasing) definition contains q via the constant family; so "we get the same set" fails at z = q. Same root cause as C15 (Lean-refuted).')
rerr('C13', .65, 'minor', 'Definition boundary case',
     'Adversary: q in X but q not in SADH_q(X) under Definition 3.3, so X subset SADH_q(X) fails at q; true for X minus {q}. Same root cause as C15 (Lean-refuted). Confidence below threshold.')


def lean(c, status, conf, reasoning, sev=None, cat=None, quote=None, basis=None):
    d = dict(audit_status=status, error_detected=status == 'REFUTED', confidence=conf, severity=sev, category=cat,
             exact_quote=quote, evidence=rev.get(c, {}).get('evidence', ''), reasoning=reasoning,
             channels=['lean', 'statement_audit', 'adversary'], deviations=devs(c))
    if basis:
        d['refutation_basis'] = basis
    V[c] = d


lean('C19', 'PROVED', .95, 'Lean proof of Claims/C19.lean compiles (standard axioms); statement audit FAITHFUL_WITH_DEVIATIONS (n >= 1 explicit). Adversary agrees.')
lean('C23', 'PROVED', .95, 'Lean proof of DH(T^2) = closed bidisc compiles (max modulus per coordinate; Moebius discs); audit FAITHFUL_WITH_DEVIATIONS (D^2 read as closed bidisc). Adversary agrees.')
lean('C25', 'PROVED', .96, 'Lean proof that (0,0,-1) is not in X of (11) compiles; audit FAITHFUL. Adversary agrees.')
lean('C26', 'PROVED', .95, 'Revised statement (v2, after the first audit found v1 weakened) asserting continuity, holomorphy, exact attachment, phi_0 = q and strict monotonicity of |phi_t(0) - q| for both families; Lean proof compiles; fresh audit FAITHFUL_WITH_DEVIATIONS. Adversary agrees.')
lean('C22', 'REFUTED', .94,
     'Lean proves the negation of the set equality (9) with X exactly as (8): (3/2, 1) lies in the right-hand side of (9) (|z1| <= 2, |z2| = 1, Im z2 = 0 <= 0) but on no disc attached to X - the boundary of a disc lies in one component (|phi1| in {1,2} is constant on the connected circle), and maximum modulus on phi1 resp. exp(-i phi2) excludes both cases. Statement audit FAITHFUL. Adversary independently found the same witness (checks/C22_eq9_boundary.py). Eq. (8) uses Im z2 < 0 for X2 while (9) uses Im z2 <= 0 (and (10) uses <=): the points (z1, +-1) with 1 < |z1| <= 2 are wrongly included. Downstream conclusions (T^2 in DH(X), DH(X) does not contain the bidisc, DH^2(X) does) are unaffected.',
     sev='minor', cat='Inconsistent set definition', quote='∪ {z ∈ ℂ² : |z₁| ≤ 2, |z₂| = 1, and Im z₂ ≤ 0}.   (9)', basis='lean')
lean('C15', 'REFUTED', .88,
     'Lean proves the negation of Lemma 3.8 with SADH_q exactly as Definition 3.3 (phi_0 = q, z = phi_1(0), |phi_t(0) - q| strictly increasing): for n = 1, q = 0, X the closed unit disc, every w != 0 with |w| <= 1 is in SADH_0(X) via phi_t = t*w, but 0 is not, since strict monotonicity forces |z - q| > 0; so SADH_0(X) is not closed. Statement audit FAITHFUL. The defect is a boundary case of Definition 3.3 (q itself is excluded, contrary to l. 119 "a ball centered at q"); the lemma survives for SADH_q(X) union {q}. The proof also opens with "suppose p1 in SADH_q(X)" where the closure is meant, and the "small function linear in t" perturbation does not re-check strict monotonicity (adversary). C12 and C13 share the root cause.',
     sev='minor', cat='Definition boundary case', quote='Lemma 3.8. If X ⊂ ℂⁿ is compact, then SADH_q(X) is compact.', basis='lean')
V['C24'] = dict(audit_status='REFUTED', error_detected=True, confidence=.80, severity='minor', category='Counterexample',
                exact_quote=rev['C24']['exact_quote'], evidence=rev['C24']['evidence'],
                reasoning="Adversary built an explicit approximately attached shrinking family (checks/C24_sadh_mixing_disc.py; boundary distance 0.0106 at c=0.01, 0.0050 at c=0.005) through (0,0,1/2), which is not in DH(X') because exactly attached discs have z3 constant and |z2| = z3. So SADH_0(X') = DH(X') is false and the stated need to iterate SADH_0 is unsupported. Orchestrator checked the construction by hand (|k| = 1 on the upper arc, 2 on the lower; phi3 -> 0 at zeta = +-1 where the two pieces of X' meet). Not certified in Lean (approximate attachment; claim PARTIALLY formalizable). Severity minor: an illustrative example, not a main result. The DH part (C22/C23) is unaffected.",
                channels=['adversary', 'python'], refutation_basis='python')

out = []
for c in claims:
    cid = c['claim_id']
    v = V[cid]
    v['claim_id'] = cid
    v.setdefault('deviations', devs(cid))
    v.setdefault('missing_hypothesis', None)
    v['checks'] = rev.get(cid, {}).get('checks', [])
    v['informal_review'] = rev.get(cid)
    out.append(v)

summary = ("27 claims from a manuscript truncated after Example 3.14 (Theorems 4.x-9.x only referenced). "
           "Lean: 6 claims frozen and independently audited (C26 revised once after the auditor found v1 weakened); "
           "4 PROVED (C19 disc attachment, C23 DH(T^2) = closed bidisc, C25 and C26 for Example 3.14) and 2 REFUTED: "
           "C22, eq. (9) inconsistent with eq. (8) (Im z2 <= 0 vs < 0; witness (3/2,1)); C15, Lemma 3.8 false under Definition 3.3 as written, "
           "because strict monotonicity excludes q from SADH_q(X) (closed disc, q = 0). "
           "Python/adversary: C24, SADH_0(X') = DH(X') refuted by an approximately attached disc switching pieces at the origin. "
           "The C15 root cause also breaks Remark 3.6 and X subset SADH_q(X) at z = q (C12, C13). C08 (monodromy in the non-generic case) is a proof gap below threshold. "
           "No channel disagreements: every Lean verdict matched the adversary's. All findings are minor (definitional boundary cases, an equation inconsistency, an example); no main theorem was shown false.")
json.dump({'verdicts': out, 'verdict': 'MINOR_ERRORS', 'verdict_confidence': 0.85, 'summary': summary},
          open('audit/verdicts.json', 'w', encoding='utf-8'), ensure_ascii=False, indent=2)
print(len(out), sorted(set(v['audit_status'] for v in out)))
