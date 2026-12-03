# Theorem 3.4 iterative step, application of Lemma 3.3 (l. 197-198).
# Ladder: p1,p2 in layer 0 (bags B_x1, B_x2 on C_f), a,b layer 1, v1,v2 layer 2.
# T-paths P1 = v1-a-p1, P2 = v2-b-p2; extra G-edges (a,b) and (v1,v2) [(v1,v2) = bichromatic edge of Claim 3.5].
# B = {a,v1} u {b,v2}. Def 3.2 indexing: u_1=a,u_2=v1 ; v_1=b,v_2=v2 (index = layer). Root edge (u_1,v_1)=(a,b) in E,
# so B is a bipod per Def 3.2; it is a 4-cycle, so not acyclic. Apply Lemma 3.3's construction literally.
E = {frozenset(e) for e in [("p1","a"),("a","v1"),("p2","b"),("b","v2"),("a","b"),("v1","v2"),("p1","p2"),("p1","b"),("a","v2")]}  # (p1,b),(a,v2) triangulate the ladder
layer = {"p1":0,"p2":0,"a":1,"b":1,"v1":2,"v2":2}
U = {1:"a",2:"v1"}; V = {1:"b",2:"v2"}
R = [(i,j) for i in U for j in V if frozenset((U[i],V[j])) in E]
i = max(a for a,_ in R); j = max(b for a,b in R if a==i)
Gp = [U[k] for k in U if k>=i] + [V[k] for k in V if k>=j]
print("cross pairs R =", R, " Lemma 3.3 picks (i,j) =", (i,j), " G' =", Gp)
adj = lambda x,S: any(frozenset((x,y)) in E for y in S)
print("G' adjacent to p1 (B_x1)?", adj("p1",Gp), "  to p2 (B_x2)?", adj("p2",Gp))
print("vertices of B dropped by Lemma 3.3:", sorted((set(U.values())|set(V.values()))-set(Gp)))
# Mirror choice (i,j minimal, keep prefixes) instead:
i2 = min(a for a,_ in R); j2 = min(b for a,b in R if a==i2)
Gm = [U[k] for k in U if k<=i2] + [V[k] for k in V if k<=j2]
print("mirrored (min, prefixes) G'' =", Gm, " adj p1:", adj("p1",Gm), " adj p2:", adj("p2",Gm))
# Variant without edge (a,b): B = path a-v1-v2-b, acyclic, but root edge (u_1,v_1)=(a,b) not in E -> Def 3.2 P2b fails
print("Def 3.2 P2b needs (u_s,v_s) = (a,b) in E; without that edge B (=path a-v1-v2-b) is not a Def-3.2 bipod.")
