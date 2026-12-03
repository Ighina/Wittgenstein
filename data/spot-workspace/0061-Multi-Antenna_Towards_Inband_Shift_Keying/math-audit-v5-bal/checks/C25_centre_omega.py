import itertools, math
M=4
for off in (0.0, +0.5, -0.5):   # carrier offset from band centre, in units where pi phase shift ~ large deviation (deviation >> spacing)
    best=None
    for w in itertools.product((0,1),repeat=M-1):
        shifts=[0]+[2*math.pi*k/M-2*math.pi*w[k-1] for k in range(1,M)]
        dev=max(abs(off*0.01+s) for s in shifts)
        cand=(round(dev,9),w,[round(s/math.pi,3) for s in shifts])
        if best is None or cand[0]<best[0][0]: best=[cand]
        elif cand[0]==best[0][0]: best.append(cand)
    print("offset",off,"->",[(b[1],b[2]) for b in best])
