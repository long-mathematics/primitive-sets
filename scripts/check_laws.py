"""Exact tests and a separate finite-input experiment. Python 3.9+, no -O."""
from fractions import Fraction as Q
from math import log, sqrt
from random import Random

r,B=Q(2,3),Q(9,2)
def g(t): return (t%2-1)**2
def G(t,h): return g(t-3*h)-g(t-2*h)
def K(t):
    u=t%2
    return Q(4,45)-(u*(2-u))**2/6

def moment(p,low,high):
    """Second moment of the numerator from the covariance kernel."""
    total=Q()
    for i in range(low,high+1):
        x=p*B**(-i)
        for j in range(i,high+1):
            y=x*r**(j-i)
            cov=K(3*x-3*y)-K(3*x-2*y)-K(2*x-3*y)+K(2*x-2*y)
            total+=(1 if i==j else 2)*Q(3)**(i+j-2*(j-i))*cov
    return total

def integrate(p,low,high):
    """Use the last uniform phase, integrate the piecewise affine sum directly."""
    terms=[(Q(3)**i,3**(high-i),p*B**(-i)) for i in range(low,high+1)]
    knots={Q(0),Q(2)}
    for _,a,h in terms:
        for b in [2,3]:
            knots.update(((b*h)%2+2*j)/a for j in range(a))
    x=sorted(knots)
    y=[sum(w*G(a*t,h) for w,a,h in terms) for t in x]
    return sum((v-u)*(c*c+c*d+d*d)/6 for u,v,c,d in zip(x,x[1:],y,y[1:]))

def exact():
    for p in (Q(2,9),Q(1,3),Q(1,2),Q(2,3),Q(1)):
        for ij in [(-3,1),(-1,4),(0,3)]:
            assert moment(p,*ij)==integrate(p,*ij)
    print('15 exact integrations against covariance passed')
    for p,a,b in [(Q(1),1495,1496),(Q(2,3),869,870)]:
        v=moment(p,-20,20)
        assert a<1000*v<b
        tail=4*p*r**20+Q(1,2*3**20)
        assert tail<Q(13,10000)
        if p==1: assert v<(Q(123,100)-tail)**2
        else: assert v>(Q(93,100)+tail)**2
        print('p',p,'truncated moment x 1000 strictly between',a,b)
    assert B**7<3**10 and Q(123,93)**10 < Q(3,2)**7
    print('normalization comparison passed')
    # D+rU and binary+U have the same four unit-cell multiplicities.
    assert [sum(i<=k<i+2 for i in range(3)) for k in range(4)] == [
        sum(i<=k<i+3 for i in range(2)) for k in range(4)] == [1,2,2,1]
    print('uniform factor identity passed')
    rng=Random(483921)
    for j in range(100):
        p=rng.choice([Q(2,9),Q(1),Q(rng.randint(2,9),9)])
        z=rng.choice([Q(0),Q(2),Q(2)*p*r,Q(3)*p*r,Q(rng.randrange(201),100)])
        l=1+j%9
        digits=[0]*(l-1)+[1+j%2]+[rng.randrange(3) for _ in range(8)]
        m=0
        t=Q()
        for k,d in enumerate(digits,1):
            m+=d*3**(k-1)
            t+=3**k*G((z+2*m)/3**k,p*B**(-k))
        # Continue with zero digits. Both shifted arguments use the same quadratic.
        h=len(digits)+1
        t+=2*p*r**h/(1-r)-2*p*(z+2*m)*(r/3)**h/(1-r/3)+5*p*p*Q(4,27)**h/(1-Q(4,27))
        A=sum(max(0,min(r**k,z/p-2*r**k)) for k in range(1,l))
        S=A+3*r**l-Q(3,7)*sum(r**k*d for k,d in enumerate(digits,1))
        assert t==-4*p-4*p*z/7+20*p*p/23+4*p*S
    print('100 direct lifts with geometric continuation passed')

def experiment():
    # No use of K or optimized lifts in the finite input experiment.
    rng=Random(90483)
    alpha=log(3)/log(4.5)
    unit=10**100
    ds=[2*3**j-2**j for j in range(230)]
    C=sum(unit//(6*d) for d in ds)
    def costs(x):
        count=total=0
        for d in ds:
            if d>x: break
            q=x//d
            a,b=(q+5)//6,(q+1)//6
            count+=a+b
            total+=d*(a*(3*a-2)+b*(3*b+2))
        return count,total
    def samples(x):
        n,v=costs(x)
        R=((x*n-v)*unit-C*x*x)/unit/x**alpha
        # Invert for an independently prescribed integer size near 2Cx.
        m=2*C*x//unit
        lo,hi=x-512,x+512
        assert costs(lo)[0]<m<=costs(hi)[0]
        while hi-lo>1:
            mid=(hi+lo)//2
            if costs(mid)[0]>=m: hi=mid
            else: lo=mid
        k,w=costs(hi)
        s=w-(k-m)*hi
        E=(4*C*s-unit*m*m)/(4*C)/m**alpha
        return R,E
    J=36
    D=8*B**J
    mult=(unit/(2*C))**alpha
    for p in [Q(1),Q(2,3)]:
        center=round(D*p)
        period=4*3**(J+6)
        rows=[samples(center+rng.randrange(period)) for _ in range(6000)]
        print('diagnostic p',p,'weighted second moment %.6f, reflected %.6f, max aligned gap %.3g'%(
              sum(x*x for x,y in rows)/len(rows),sum((y/mult)**2 for x,y in rows)/len(rows),
              max(abs(x+y/mult) for x,y in rows)))
        print('predicted phase variance %.6f'%(float(moment(p,-20,20))/(4*float(8*p)**(2*alpha))))
if __name__=='__main__':
    exact()
    experiment()
