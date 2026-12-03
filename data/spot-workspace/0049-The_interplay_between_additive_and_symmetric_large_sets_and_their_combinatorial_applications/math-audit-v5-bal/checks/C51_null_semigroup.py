# Null semigroup on N0: x*y = 0 for all x,y (commutative, associative). Colour 0 red, rest blue.
# FS of an injective sequence contains its terms (|alpha|=1) and 0 (|alpha|>=2): never monochromatic.
op=lambda x,y:0
S=range(0,20)
assert all(op(op(a,b),c)==op(a,op(b,c)) and op(a,b)==op(b,a) for a in S for b in S for c in S)
import itertools
seq=[3,5,7,11]  # any injective sequence (prefix)
FS=set()
for r in range(1,len(seq)+1):
    for al in itertools.combinations(seq,r):
        v=al[0]
        for y in al[1:]: v=op(v,y)
        FS.add(v)
col=lambda x:'red' if x==0 else 'blue'
print("FS prefix:",sorted(FS),"colours:",{col(v) for v in FS})
print("finite S={0}: an injective N-indexed sequence in S does not exist")
