import itertools, networkx as nx
Z5=range(5); V2=list(itertools.product(Z5,Z5))
def sub(a,b): return tuple((x-y)%5 for x,y in zip(a,b))
def cay(V,S):
    G=nx.Graph(); G.add_nodes_from(V)
    for g,h in itertools.combinations(V,2):
        if sub(g,h) in S or sub(h,g) in S: G.add_edge(g,h)
    return G
C5=nx.Graph(); C5.add_nodes_from(Z5); C5.add_edges_from((i,(i+1)%5) for i in Z5)
# C30
G1=cay([(x,) for x in Z5],{(4,)}); C30=nx.relabel_nodes(G1,lambda t:t[0])
print("C30 Cay(Z5,{4}) == C5 (labelled):", set(map(frozenset,C30.edges()))==set(map(frozenset,C5.edges())))
# OR and strong products
def orp(G,H):
    P=nx.Graph(); P.add_nodes_from(itertools.product(G.nodes,H.nodes))
    for a,b in itertools.combinations(P.nodes,2):
        if G.has_edge(a[0],b[0]) or H.has_edge(a[1],b[1]): P.add_edge(a,b)
    return P
def strong(G,H):
    P=nx.Graph(); P.add_nodes_from(itertools.product(G.nodes,H.nodes))
    for a,b in itertools.combinations(P.nodes,2):
        if (a[0]==b[0] or G.has_edge(a[0],b[0])) and (a[1]==b[1] or H.has_edge(a[1],b[1])): P.add_edge(a,b)
    return P
E=lambda G:set(map(frozenset,G.edges()))
OR=orp(C5,C5); ST=strong(C5,C5)
T={x for x in V2 if x[0]>=4 or x[1]>=4}; S={x for x in V2 if x[0]+x[1]>=4}
CT=cay(V2,T); H=cay(V2,S)
print("C31 Cay(Z5^2,T) == C5 v C5:", E(CT)==E(OR))
print("C32 E(C5vC5) subset E(H):", E(OR)<=E(H), " |E(OR)|,|E(H)|=",len(E(OR)),len(E(H)))
missing=[e for e in E(H) if e not in E(OR)]
print("C33 E(H) subset E(C5vC5)?", not missing, " example edge of H not in C5vC5:", sorted(map(tuple,[sorted(missing[0])]))[0] if missing else None, "  #such edges:",len(missing))
print("  (0,0)-(2,2) in H:",H.has_edge((0,0),(2,2))," in C5vC5:",OR.has_edge((0,0),(2,2)))
# C34
print("C34 |E(C5^v2)|=",OR.number_of_edges()," |E(C5^x2)|=",ST.number_of_edges()," isomorphic:",nx.is_isomorphic(OR,ST))
comp=nx.complement(ST); print("   complement(C5^x2) iso C5^v2:",nx.is_isomorphic(comp,OR), "; complement(C5^x2) iso C5^x2:",nx.is_isomorphic(comp,ST))
# m=3
OR3=orp(OR,C5); ST3=strong(ST,C5); print("   m=3 edges OR,strong:",OR3.number_of_edges(),ST3.number_of_edges())
# C36: xi_paper(H) <= 3 via colouring of complement(H); alpha(C5vC5)=4 gives xi_paper(C5vC5)>=4
cH=nx.complement(H)
diffs=sorted({sub(a,b) for a,b in cH.edges()}|{sub(b,a) for a,b in cH.edges()}); print("C36 non-adjacency differences in H:",diffs)
col=nx.coloring.greedy_color(cH,strategy='DSATUR'); k=max(col.values())+1
ok=all(col[a]!=col[b] for a,b in cH.edges()); print("   proper colouring of complement(H) with",k,"colours:",ok,"-> xi_paper(H) <=",k)
# exact chromatic of complement(H) small search
def colorable(G,k):
    nodes=sorted(G.nodes,key=lambda v:-G.degree(v)); c={}
    def bt(i):
        if i==len(nodes): return True
        v=nodes[i]
        for col_ in range(k):
            if all(c.get(u)!=col_ for u in G[v]): c[v]=col_; 
            else: continue
            if bt(i+1): return True
            del c[v]
        return False
    return bt(0)
print("   complement(H) 2-colourable:",colorable(cH,2)," 3-colourable:",colorable(cH,3))
cOR=nx.complement(OR)
alpha=max(len(c) for c in nx.find_cliques(cOR)); print("   alpha(C5vC5)=",alpha," -> xi_paper(C5vC5) >=",alpha, "(orthonormal on an independent set)")
print("   chi(complement(C5vC5)) 5-colourable:",colorable(cOR,5),"4:",colorable(cOR,4))
# C37 boundary instance: n=1, l=5, d=4 -> H_5^1(4)=C5, claimed xi_sym = 5^0 = 1
print("C37 H_5^1(4)==C5:",set(map(frozenset,nx.relabel_nodes(cay([(x,) for x in Z5],{x for x in [(y,) for y in Z5] if x[0]>=4}),lambda t:t[0]).edges()))==E(C5))
H28=cay(V2,{x for x in V2 if x[0]+x[1]>=8}); print("   H_5^2(8) edges:",H28.number_of_edges()," complement nonempty:",nx.complement(H28).number_of_edges()>0, " claimed xi_sym=5^(2-2)=1")
# reading: orthogonal iff both g-h and h-g in S
SS={x for x in S if sub((0,0),x) in S}; print("   S cap -S (n=2,d=4):",sorted(SS))
