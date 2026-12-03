# Theorem 3.4 bag: P1 = T-path from p1 down to t1, P3 = T-path from p3 down to t3, edge (t1,t3) at the DEEP end.
# Bag B = (P1\p1) u (P3\p3). Check Def 3.2(b) literally and apply Lemma 3.3 literally (i max, then j max, keep suffixes).
P1=[('u',1),('u',2),('u',3)]   # u_i in L_i ; u_3 = t1, u_1 is the child of p1 (p1 in L_0)
P3=[('v',1),('v',2),('v',3)]   # v_3 = t3, v_1 is the child of p3
E={frozenset({P1[0],P1[1]}),frozenset({P1[1],P1[2]}),frozenset({P3[0],P3[1]}),frozenset({P3[1],P3[2]}),
   frozenset({P1[2],P3[2]}),   # the found edge (t1,t3)
   frozenset({P1[1],P3[1]})}   # an extra cross edge -> B has a cycle u2-u3-v3-v2-u2
adj=lambda a,b: frozenset({a,b}) in E
print("Def 3.2(b): (u_{s_u},v_{s_v}) =",(P1[0],P3[0]),"in E?",adj(P1[0],P3[0]))
# Lemma 3.3 proof literally: choose i maximal, then j maximal with (u_i,v_j) in E
i=max(a for (_,a) in P1 if any(adj(('u',a),w) for w in P3))
j=max(b for (_,b) in P3 if adj(('u',i),('v',b)))
Gp=[x for x in P1 if x[1]>=i]+[x for x in P3 if x[1]>=j]
print("Lemma 3.3 literal: i=%d j=%d  G' ="%(i,j),Gp)
print("G' contains child of p1 (u_1)?",P1[0] in Gp," child of p3 (v_1)?",P3[0] in Gp)
# Repaired orientation: choose shallowest cross edge, keep prefixes
i2=min(a for (_,a) in P1 if any(adj(('u',a),w) for w in P3))
j2=min(b for (_,b) in P3 if adj(('u',i2),('v',b)))
Gq=[x for x in P1 if x[1]<=i2]+[x for x in P3 if x[1]<=j2]
print("repaired (prefixes up to shallowest cross edge): G' =",Gq,"contains u_1,v_1:",P1[0] in Gq and P3[0] in Gq)
