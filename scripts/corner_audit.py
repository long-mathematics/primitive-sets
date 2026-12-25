"""Standalone verification of the four 13-place roundings, Python 3.9+.

No imports from endpoints.py. See notes/v2-audit.md for the inequalities.
Run without -O. Supply +1 or -1 for a single sign.
"""
import sys
from decimal import Decimal as D, getcontext
from functools import lru_cache
getcontext().prec=65
alpha=D(3).ln()/D('4.5').ln()
S=10**36

@lru_cache(maxsize=200000)
def denom(i,d):
    x=D(8)*i/d
    assert 1 <= x <= 8
    return int(2*S*(x.ln()*alpha).exp())

def positive(P,Z,M,s):
    # Evaluate the two extreme lift families as functions of the delay.
    # p=P/M and z=Z/M, both positive at box centers.
    t=s*P*(-644*M-92*Z+140*P)*S//(161*M*M)
    # For finite l, p times the sum is
    # min(z,2p) - min(z,3p*r^l) + c*p*r^l.
    # For the lower branch the change of slope is at z=3p*r^l.
    # Check the adjacent integer delays and infinity, without the 1/7 rule.
    m=min(Z,2*P)
    u,v=2*P,3
    if s==1:
        q=max(7*m,12*P)
        return t+4*S*q//(7*M)
    while 3*u>v*Z:
        u*=2
        v*=3
    q=14*v*m-36*u
    # first l with 3*p*r^l <= z gives m - 18*p*r^l/7
    if v>3:
        # preceding delay gives m-z+3*p*r^(l-1)/7
        q=min(q,14*v*(m-Z)+9*u)
    return t-((4*S*q+14*v*M-1)//(14*v*M))

def audit(s):
    low,high= ((46839890808958,46839890808960) if s==1 else
               (48155486245238,48155486245241))
    level=[(i,j) for i in range(2,9) for j in range(2)]
    d,w=9,1
    witness=None
    for n in range(1,39):
        m=2*d*w
        grid=[]
        A=3 if s==1 else 2
        B=5-A
        den=m*m*12**(n-1)
        omit=1+3*S//(2*3**n)
        cost=omit+3+16*S//(2*d)+5*S//(2*w)+2
        for i,j in level:
            p,z=(2*i+1)*w,(2*j+1)*d
            t=positive(p,z,m,s)
            # Common 12-adic denominator for the first n summands.
            # Fix the positive square at the center's nearest odd integer.
            # Keep the negative square exact at each vertex.
            a=b=c=f=pen=mid=0
            x,y,h,u,v=z,p,m,d,w
            for k in range(n):
                l=(x-A*y)%(2*h)-h
                r=(x-B*y)%(2*h)-h
                if not witness:
                    mid=12*mid+l*l-r*r
                a=12*a+(l+u-A*v)**2-((r+u-B*v+h)%(2*h)-h)**2
                b=12*b+(l+u+A*v)**2-((r+u+B*v+h)%(2*h)-h)**2
                c=12*c+(l-u-A*v)**2-((r-u-B*v+h)%(2*h)-h)**2
                f=12*f+(l-u+A*v)**2-((r-u+B*v+h)%(2*h)-h)**2
                pen=12*pen+5*v*v
                x,y,h,u,v=6*x,9*y,2*h,6*u,9*v
            if not witness and t+mid*S//den-omit>0:
                if (t+mid*S//den-omit)*10**14 > low*(denom(p,m)+2):
                    witness=(p,z,m,n)
            upper=t+cost+((max(a,b,c,f)+(pen if s==-1 else 0))*S)//den
            if upper*10**14 >= high*(denom(i,d)-2):
                grid.append((i,j))
        print(s,n,len(level),len(grid),flush=True)
        if not grid:
            assert witness
            print('witness P Z M n',*witness)
            print('weighted signed interval',D(low)/10**14,D(high)/10**14)
            C=sum(D(1)/(6*(2*3**j-2**j)) for j in range(120))
            mult=(-(2*C).ln()*alpha).exp()
            print('reflected magnitude',D(low)/10**14*mult-D('1e-35'),
                  D(high)/10**14*mult+D('1e-35'))
            return
        step=8 if 9**n > 2**n*d*4 else 4
        level=[(i*step+k,j*3+l) for i,j in grid for k in range(step) for l in range(3)]
        d*=step
        w*=3
    raise AssertionError("leftover boxes")

if __name__=='__main__':
    for s in ([int(sys.argv[1])] if len(sys.argv)>1 else [1,-1]):
        assert s in (-1,1)
        audit(s)
