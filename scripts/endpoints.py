"""Outward integer bounds for the four primitive-set endpoints. Python 3.9+."""
from math import isqrt
from functools import lru_cache
import sys

# Fixed point arithmetic. Every interval represents [lo/Q,hi/Q].
Q = 1 << 108

def up(x, y):
    return -((-x)//y)

def log_bounds(x,y):
    # 1 <= x/y <= 9/2.  log = 2 atanh((x-y)/(x+y)).
    assert y <= x and 2*x <= 9*y
    a,b = x-y,x+y
    u,v = a,b
    low = high = 0
    for i in range(96):
        low += 2*Q*u//((2*i+1)*v)
        high += up(2*Q*u,(2*i+1)*v)
        u *= a*a
        v *= b*b
    high += up(2*Q*u*b*b,193*v*(b*b-a*a))
    return low,high

A,B = log_bounds(3,1)
L,H = log_bounds(9,2)
BITS = 80
e = (A << BITS)//H
assert e == (B << BITS)//L and e < 1 << BITS
digits = [i for i in range(BITS-1,-1,-1)]

@lru_cache(100000)
def power(x,y):
    # Bound (x/y)^alpha. Successive square roots supply the binary powers.
    assert y <= x
    lo,hi = Q*x//y,up(Q*x,y)
    l=h=Q
    for i in digits:
        lo,hi=isqrt(Q*lo),isqrt(Q*hi)+1
        if (e>>i)&1:
            l,h=l*lo//Q,up(h*hi,Q)
    return l,up(h*hi,Q)

def profile(P,Z,D,n,sign,W=None):
    # floor the signed terms separately, omitting indices -n,-n-1,...
    # g(t)=(1-t mod 2)^2, with the residue taken before subtraction.
    acc=dz=dp=penalty=0
    U,V=(D//W if W else 0),1
    u,v,w=Z,P,D
    for i in range(n):
        a=(u-3*v)%(2*w)-w
        b=(u-2*v)%(2*w)-w
        acc=12*acc+(a-b)*(a+b)
        if W:
            # Combine the slopes before taking absolute values. Only the
            # negatively signed square can need an upward cusp correction.
            dz=12*dz+2*(a-b)*U
            dp=12*dp+2*(2*b-3*a)*V
            c=b if sign==1 else a
            r=U+3*V
            assert r <= 2*w
            penalty=12*penalty+V*(2*U+5*V)+4*w*max(0,abs(c)+r-w)
            U,V=6*U,9*V
        u,v,w=6*u,9*v,2*w
    correction=up(Q*(abs(dz)+abs(dp)+penalty),12**(n-1)*D*D)
    neg=sign*Q*acc//(12**(n-1)*D*D)
    base=sign*Q*P*(-644*D-92*Z+140*P)//(161*D*D)
    # w/d below gives p S, for S the optimal lift contribution.
    if sign==1:
        w,d=max(12*P,7*min(Z,2*P)),7*D
    elif Z==0:
        w,d=0,1
    else:
        u,v=3*Z,2*P
        while 7*u<15*v:
            u,v=3*u,2*v
        w=3*v+(7*max(0,u-3*v) if u!=3*Z else 0)
        d=7*D*(u//Z)
    return neg+base+sign*4*Q*w//d,correction

def search(sign,nmax,seed=None,plain=False):
    # Uniform subdivisions of [2/9,1] x [0,2], with safe pruning.
    # A box at level n has side lengths 1/(9*2^a) and 1/2^b.
    assert sign in (-1,1) and nmax>=1
    lower=0
    if seed:
        P,Z,D=seed
        assert 2*D<=9*P<=9*D and 0<=Z<=2*D
        t=profile(P,Z,D,nmax+4,sign)[0]-up(3*Q,2*3**(nmax+4))
        assert t>0
        lower=t*Q//(2*power(8*P,D)[1])
    cells=[(i,j) for i in range(2,9) for j in (0,1)]
    a=b=0
    for n in range(1,nmax+1):
        # midpoint error for the numerator
        D=18<<a
        W=2<<b
        err=up(3*Q,2*3**n)+up(5*Q,W)+up(16*Q,D)
        if plain:
            # Global Lipschitz estimate without signed branch information.
            err = up(3*Q,2*3**n)+up((4*n+5)*Q,W)+up((20*3**n-4*2**n)*Q,D*2**n)
        assert D%W==0
        # derivative of 2(8p)^alpha is bounded by 16
        margin=up(16*Q,D)
        live=[]
        upper=0
        for i,j in cells:
            P=2*i+1
            Z=(2*j+1)*(D//W)
            mid,delta=profile(P,Z,D,n,sign,None if plain else W)
            if mid+delta+err+3<=0: continue
            l,h=power(8*P,D)
            # Lower estimate at this actual point. No box variation needed.
            val=(mid-up(3*Q,2*3**n))*Q//(2*h)
            if val>lower:
                lower=val
            assert 2*l>margin
            bound=up((mid+delta+err+3)*Q,2*l-margin)
            if bound>=lower:
                live.append((i,j,bound))
                upper=max(upper,bound)
        assert upper>=lower>0
        print('level',n,'boxes',len(cells),'survived',len(live),'bounds',fmt(lower),fmt(upper,True),flush=True)
        if n==nmax: return lower,upper
        na=(9**(n+1)).bit_length()-(n+1)-4
        nb=(3**(n+1)).bit_length()-2
        if plain:
            na=(9**(n+1)).bit_length()-(n+1)-5
            nb=((n+1)*3**(n+1)).bit_length()-4
        # Guarantee divisibility of D by W, never coarsen.
        b1=max(b,nb)
        a1=max(a,na,b1)
        di,dj=1<<(a1-a),1<<(b1-b)
        cells=[(i*di+t,j*dj+u) for i,j,val in live if val>=lower
               for t in range(di) for u in range(dj)]
        a,b=a1,b1

def fmt(t,hi=False):
    z=up(t*10**16,Q) if hi else t*10**16//Q
    return ('-' if z<0 else '')+str(abs(z)//10**16)+'.'+str(abs(z)%10**16).zfill(16)

def dual_scale():
    c=sum(Q//(6*(2*3**i-2**i)) for i in range(80))
    return power(Q,2*(c+80+up(Q,4*3**80)))[0],power(Q,2*c)[1]

if __name__=='__main__':
    nmax=int(sys.argv[1]) if len(sys.argv)>1 else 22
    scale=dual_scale()
    for s,seed in [(1,(5028958533640481,16127970212176908,10**16)),
                   (-1,(6715932430311794,13437725748118479,10**16))]:
        if len(sys.argv)>2 and sys.argv[2] not in ("plain",str(s)): continue
        lo,hi=search(s,nmax,seed,"plain" in sys.argv)
        el,eh=lo*scale[0]//Q,up(hi*scale[1],Q)
        if s<0: lo,hi=-hi,-lo
        else: el,eh=-eh,-el
        print('R',fmt(lo),fmt(hi,True),'E',fmt(el),fmt(eh,True))
