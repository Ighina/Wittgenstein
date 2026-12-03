bad=[]
for p in [3,5,7,11,13,17,19,23,29,31,37,41]:
    for a in range(p):
        for b in range(p):
            if a and b and (a*a+b*b)%p==0 and (a+b)%p==0: bad.append((p,a,b))
print("p odd, a,b!=0, a^2+b^2=0, a+b=0 :",bad)
print("p=2 witness a=b=1:", (1+1)%2==0 and (1+1)%2==0)
