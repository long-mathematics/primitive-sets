"""A second variance certificate using only phase integration and digit moments.

No covariance kernel and no randomized tests. Run with Python 3.9+ without -O.
"""
from fractions import Fraction as F

def verify(p):
    r=F(2,3)
    # Keep k = -6,...,0. On each interval the difference of squares is affine.
    knots={F(0),F(2)}
    terms=[]
    for i in range(7):
        scale=3**i
        t=p*F(9,2)**i
        terms.append((scale,t))
        for b in (2,3):
            knots.update(((b*t)%2+2*j)/scale for j in range(scale))
    # A_l = min(y,2) - min(y,3 r^l) has only these two possible breaks.
    L=14
    knots.add(2*p)
    knots.update(3*p*r**l for l in range(1,L+1))
    xs=sorted(knots)
    def g(t): return (t%2-1)**2
    def center(z):
        return sum((g(q*z-3*t)-g(q*z-2*t))/q for q,t in terms)-4*p-4*p*z/7+20*p*p/23
    js=[center(z) for z in xs]
    # Conditional on the first nonzero position the current digit is fair
    # on {1,2}. The remaining digits each have variance 2/3.
    v=F(1,4)+r*r*F(2,3)/(1-r*r)
    m=F(0)
    for l in range(1,L+1):
        u=r**l
        ys=[j+4*(min(z,2*p)-min(z,3*p*u)+F(3,2)*p*u) for j,z in zip(js,xs)]
        sq=sum((b-a)*(s*s+s*t+t*t)/6 for a,b,s,t in zip(xs,xs[1:],ys,ys[1:]))
        m+=F(2,3**l)*(sq+(12*p*u/7)**2*v)
    # Omitted digits event costs at most P(event)*(3/2+4)^2 in moment.
    # Dropped negative indices have sup norm <= 1/(2*3^6).
    e=F(1,2*3**6)
    if p==1:
        assert m+F(121,4*3**L)<(F(123,100)-e)**2
    else:
        assert p==F(2,3) and m>(F(93,100)+e)**2
    print('p',p,'segments',len(xs)-1,'partial moment',float(m),'exact inequality passed')

if __name__=='__main__':
    verify(F(1))
    verify(F(2,3))
    assert 9**7<2**7*3**10 and 123**10*2**7<93**10*3**7
    print('strict normalized variance separation passed')
