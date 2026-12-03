from A1_graphlib import *
random.seed(0); f3=f4=f5=f6=f7=0; N=0
for t in range(250):
    G=rand_graph(random.randint(1,3),random.random());H=rand_graph(random.randint(1,3),random.random())
    S=strong(*G,*H);O=orp(*G,*H)
    aG,aH=alpha(*G),alpha(*H); cG,cH=chi(*G),chi(*H)
    if alpha(*O)!=aG*aH: f4+=1
    if aG*aH>alpha(*S): f5+=1
    if chi(*S)>chi(*O): f6+=1
    if chi(*O)>cG*cH: f7+=1
    # Prop2 intended, common vertex set
    V=H[0]; H1=rand_graph(len(V))[1]; H2=rand_graph(len(V))[1]
    L=strong(*G,V,H1|H2)[1]; R=strong(*G,V,H1)[1]|strong(*G,V,H2)[1]
    if L!=R: f3+=1
    N+=1
print("trials",N,"fail C03(intended)",f3,"C04",f4,"C05",f5,"C06",f6,"C07",f7)
C5=list(range(5)),{frozenset((i,(i+1)%5)) for i in range(5)}
