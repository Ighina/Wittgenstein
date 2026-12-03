# l. 89: sum_{P^1} 2 + 2k + sum_{P^2} 4 < 4|P| + 2k < 12|X| + 2k < 24k + 2k
# Check each strict link on boundary instances.
fails=[]
for k in range(0,6):
    for x in range(0,2*k+1):            # |X| <= 2k
        if not (12*x+2*k < 24*k+2*k): fails.append(('12|X|+2k<24k+2k',k,x))
for p1 in range(0,5):
    for p2 in range(0,5):
        if not (2*p1+4*p2 < 4*(p1+p2)): fails.append(('2|P1|+4|P2|<4|P|',p1,p2))
print(fails[:12], len(fails))
print("k=1,|X|=2:", 12*2+2, "<", 24+2, "?", 12*2+2 < 26)
print("arith 53k,67k:", 26+26+1, 2+4+53+8)
