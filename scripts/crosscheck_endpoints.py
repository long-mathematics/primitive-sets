"""Independent phase checks with fractions and direct finite sums. No packages."""
from fractions import Fraction as F
from decimal import Decimal as D, localcontext
from itertools import product
from random import Random
from endpoints import profile, power, Q, dual_scale

B=F(9,2)
r=F(2,3)
def g(x):
    # Distance to the nearest odd integer, using rounding instead of residues.
    return (x-1-2*round((x-1)/2))**2

def diff(t,u):
    return g(t-3*u)-g(t-2*u)

def optim(p,z,sign):
    d=p.denominator*z.denominator
    h=profile(int(p*d),int(z*d),d,1,sign)[0]
    return F(h,Q)-sign*diff(z,p)

# Enumerate every lift through K, then complete the zero-digit case by
# summing until the shifts fall below z. For nonzero digits, continue
# in either direction via ordinary signed representatives.
def check_lifts(p,z,K=5):
    v=[(z,F(0))]
    for k in range(1,K+1):
        v=[(t,s+3**k*diff(t,p/B**k)) for x,s in v
           for t in ((x+2*i)/3 for i in range(3))]
    assert len(v)==3**K
    # For the tested z>0 we require the crossing to have happened by K.
    assert z==0 or z>=3*p*r**K
    def finish(t,sgn):
        h=p/B**K
        # Sum the polynomial of the chosen lift as geometric series.
        return 3**K*(2*h*sgn*r/(1-r)-2*h*t/(B-1)
                       +5*h*h*(3/B**2)/(1-3/B**2))
    for s in (-1,1):
        vals=[]
        for t,y in v:
            if t==0:
                # At zero take the largest nonzero lift immediately for
                # the upper branch, or continue zero for the lower one.
                if s==1:
                    vals.append(s*(y+3**(K+1)*diff(F(2,3),p/B**(K+1))
                                +3**(K+1)*(4*p/B**(K+1)-F(4,7)*p/B**(K+1)*F(2,3)
                                +F(20,23)*(p/B**(K+1))**2)))
                else:
                    vals.append(s*(y+finish(0,-1)))
            else:
                vals.append(s*(y+finish(t if s==1 else t-2,s)))
        assert 0<=max(vals)-optim(p,z,s)<=F(3,Q)

def check_box(P,Z,D0,W,n,s):
    center,correction=profile(P,Z,D0,n,s,W)
    p,z=F(P,D0),F(Z,D0)
    exact=s*sum(diff(z*3**i,p*B**i)/3**i for i in range(n))
    # The two independent floors of the finite part differ by less than one unit.
    assert abs(exact+optim(p,z,s)-F(center,Q))<=F(1,Q)
    for a,b in product([-1,1],repeat=2):
        val=s*sum(diff((z+F(a,W))*3**i,(p+F(b,D0))*B**i)/3**i for i in range(n))
        assert val-exact<=F(correction,Q)

def direct(s,P,Z,J):
    # At these interior test points the upper lift uses all 0 digits,
    # the lower all 2 digits. Construct an actual integer input.
    p,z=F(P,10**16),F(Z,10**16)
    assert z>=2*p
    q=J//5
    offset=2*3**J*(s*3**q+1-s-z)
    step=4*3**(J+q)
    x=round(offset)+step*round((8*p*B**J-offset)/step)
    # Sum directly over odd multiples, subtracting odd multiples of three.
    # Decimal arithmetic here is only a convergence test, not a certificate.
    with localcontext() as c:
        c.prec=2*J+90
        C=D(0)
        weight=0
        for i in range(5*J+120):
            d=2*3**i-2**i
            C+=D(1)/(6*d)
            for m,t in [(d,1),(3*d,-1)]:
                h=(x+m)//(2*m)
                weight+=t*h*(x-h*m)
        alpha=D(3).ln()/D('4.5').ln()
        R=(D(weight)-C*x*x)/D(x)**alpha
        test=optim(p,z,s)+s*sum(diff(z*3**i,p*B**i)/3**i for i in range(62))
        target=s*D(test.numerator)/D(test.denominator)/(2*(8*D(P)/10**16)**alpha)
        assert abs(R-target)<D('1e-10')
        print('sign',s,'J',J,'direct',format(R,'.15f'),'profile',format(target,'.15f'))

if __name__=='__main__':
    for p in [F(2,9),F(1,3),F(1,2),F(2,3),F(1)]:
        for z in [F(0),F(2),2*p,F(12,7)*p,F(10,7)*p,F(4,3)*p,F(1,2)*p,p]:
            check_lifts(p,z)
    print('40 phase tests, each with 243 depth-five lifts, passed')
    rng=Random(761)
    with localcontext() as ctx:
        ctx.prec=80
        alpha=D(3).ln()/D('4.5').ln()
        scale=dual_scale()
        C=sum(D(1)/(6*(2*3**i-2**i)) for i in range(205))
        assert scale[0]<Q*(2*C)**(-alpha)<scale[1]
        for _ in range(250):
            n=rng.randrange(2,20)
            W=2*3**n
            d=W*9*2**n
            P=rng.randrange(2*d//9+1,d)
            Z=rng.randrange(d//W,2*d-d//W)
            for s in [1,-1]: check_box(P,Z,d,W,n,s)
            lo,hi=power(8*P,d)
            assert lo<Q*(8*D(P)/d)**alpha<hi
    print('500 signed rectangles and 250 power checks passed')
    direct(1,5028958533640481,16127970212176908,360)
    direct(-1,6715932430311794,13437725748118479,360)
