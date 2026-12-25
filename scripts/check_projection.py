"""Independent variance audit using conditional expectation and a slope sweep.

Run with Python 3.9+ and assertions. All proof comparisons use integers or
fractions. See notes/laws-audit.md for the residual variance bound.
"""
from fractions import Fraction as Q
from math import lcm

def projected(p):
    # The top variable z is Z_6. Terms are w G(qz,h). The last three
    # are conditional means, averaged over preimages of z.
    terms=[(3**(6-i),3**(i+5),p*Q(2,9)**i) for i in range(-5,7)]
    terms.extend((1,3**(11-j),p*Q(2,9)**6*Q(2,3)**j) for j in (1,2,3))
    grid=lcm(*(q*h.denominator for q,_,h in terms))
    # Multiply weights by 3^5. Store values in units grid^-2. A grid step moves z by 1/grid.
    value=slope=0
    jumps={}
    for q,w,h in terms:
        shift=h.numerator*(grid//h.denominator)
        for a,sign in [(3,1),(2,-1)]:
            t=(-a*shift)%(2*grid)-grid
            value+=sign*w*t*t
            slope+=2*sign*w*q*t
            # At a crossing of an even integer, g' jumps from 2 to -2.
            assert a*shift%q==0 and 2*grid%q==0
            step=2*grid//q
            first=(a*shift//q)%step
            for x in range(first or step,2*grid,step):
                jumps[x]=jumps.get(x,0)-4*grid*sign*w*q
    start=value
    area=square=prev=0
    for x in sorted(jumps)+[2*grid]:
        dx=x-prev
        right=value+dx*slope
        area+=dx*(value+right)
        square+=dx*(value*value+value*right+right*right)
        slope+=jumps.get(x,0)
        value,prev=right,x
    assert value==start and area==0
    return Q(square,6*grid**5*3**10),len(jumps)+1

def check():
    r=Q(2,3)
    neg=Q(1,2*3**5)
    for p in (Q(1),r):
        m,count=projected(p)
        # Conditional mean tail (j >= 4), then orthogonal residual.
        mean_tail=2*p*r**6*(r/3)**4/(1-r/3)
        residual_sq=Q(16,3)*p**2*r**12
        if p==1:
            assert m<Q(1218,1000)**2
            assert (Q(1218,1000)+mean_tail)**2+residual_sq < (Q(1238,1000)-neg)**2
        else:
            assert m>(Q(927,1000)+mean_tail+neg)**2
        print(p,'segments',count,'projected second moment x 10^9, floor',m*10**9//1)
    assert Q(9,2)**18 < 3**25
    assert Q(1238,927)**25 < Q(3,2)**18
    print('strict normalized variance separation passed by projection')

if __name__=='__main__':
    check()
