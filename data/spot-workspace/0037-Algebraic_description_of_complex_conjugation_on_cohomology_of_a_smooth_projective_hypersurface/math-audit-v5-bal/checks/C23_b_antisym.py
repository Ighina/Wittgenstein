def b(i,j): return (-1)**(i*(i+1)//2 + j*(j+1)//2 + j*j)
bad=[]
for n in range(1,41):
    for i in range(n):
        j=n-1-i
        if n%2==0 and b(j,i)!=-b(i,j): bad.append((n,i))
        if n%2==1 and b(j,i)!=b(i,j): bad.append(('odd',n,i))
print("violations:",bad)
