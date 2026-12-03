# Thm 4.11 at l=-1,k=0 (l | k-1 = -1): a odot b = -ab, absorbing element 0.
# {principal ultrafilter at 0} is a two-sided ideal of (beta Z, odot) => K = {0^}, central sets = sets containing 0.
# H(z2,y1) := z2 (i.e. z2 = 0): every odot-central set (contains 0) has a solution.
# G(z1,x1,x2) := z1 - (2*x2 - x1), x1 != x2: every additively PS set contains a 3-AP => solution.
# Joined system z = 2*x2 - x1, z = 0, x1 != x2, colouring c = [n==0].
odot=lambda u,v: -u*v
assert all(odot(0,v)==0 and odot(v,0)==0 for v in range(-50,51))
N=60
col=lambda n: int(n==0)
sols=[(x1,x2) for x1 in range(-N,N+1) for x2 in range(-N,N+1)
      if x1!=x2 and 2*x2-x1==0 and col(x1)==col(x2)==col(0)]
print("monochromatic joined solutions in [-60,60]^2:",sols)
# sanity: PS set 2Z (syndetic) contains G-solution x1=0,x2=2,z1=4
print("G solvable in 2Z:", 2*2-0==4)
