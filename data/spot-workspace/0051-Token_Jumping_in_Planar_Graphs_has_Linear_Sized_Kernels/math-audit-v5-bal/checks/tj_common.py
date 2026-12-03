from itertools import combinations
def indep(adj, S):
    return all(b not in adj[a] for a, b in combinations(S, 2))
def reachable(n, adj, A, B):
    A, B = frozenset(A), frozenset(B)
    seen = {A}; st = [A]
    while st:
        S = st.pop()
        if S == B: return True
        for u in S:
            R = S - {u}
            for v in range(n):
                if v in S: continue
                if any(v in adj[w] for w in R): continue
                T = R | {v}
                if T not in seen: seen.add(T); st.append(T)
    return B in seen
