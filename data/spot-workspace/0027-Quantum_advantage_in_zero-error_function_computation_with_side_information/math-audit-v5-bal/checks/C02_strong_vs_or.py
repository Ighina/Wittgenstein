from A1_graphlib import *
VG=[0,1];EG={frozenset((0,1))};VH=[0,1];EH=set()
S=strong(VG,EG,VH,EH);O=orp(VG,EG,VH,EH)
print("G=K2,H=2 isolated: |E(strong)|=",len(S[1]),"|E(OR)|=",len(O[1]))
print("OR-only edges:",[tuple(e) for e in O[1]-S[1]])
print("strong subset of OR:",S[1]<=O[1])
# also G=H=C5
C5=list(range(5)),{frozenset((i,(i+1)%5)) for i in range(5)}
S=strong(*C5,*C5);O=orp(*C5,*C5); print("C5: |E strong|=",len(S[1]),"|E OR|=",len(O[1]),"subset",S[1]<=O[1])
random.seed(1); bad=0
for t in range(300):
    G=rand_graph(random.randint(1,3));H=rand_graph(random.randint(1,3))
    if not strong(*G,*H)[1]<=orp(*G,*H)[1]: bad+=1
print("random: strong not subset of OR count:",bad)
