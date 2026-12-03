# 4-cycle with BFS layers, consecutive layers differ by exactly 1 (bipartite): the min-layer vertex's
# two cycle-neighbours lie in a common layer min+1.
from itertools import product
bad=0;cnt=0
for L in product(range(5),repeat=4):
    if all(abs(L[i]-L[(i+1)%4])==1 for i in range(4)):
        cnt+=1
        i=L.index(min(L))
        if not (L[(i+1)%4]==L[(i-1)%4]==L[i]+1): bad+=1
print("valid layer patterns",cnt,"violations",bad)
