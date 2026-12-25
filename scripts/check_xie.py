"""Python 3, standard library only. Integer flow and rational error certificates."""
from collections import deque,Counter
from fractions import Fraction as Q
from itertools import count
def d(j): return 2*3**j-2**j

def flow(x):
    # Weighted Dilworth via capacitated matching, all strict divisibilities.
    s,t=0,2*x
    g=[[] for _ in range(t+1)]
    def add(i,j,c):
        e=[j,c,None]; f=[i,0,e]; e[2]=f
        g[i].append(e); g[j].append(f)
    w=x*(x-1)//2
    for i in range(1,x):
        add(s,i,x-i); add(x+i,t,x-i)
        for j in range(2*i,x,i): add(i,x+j,w+1)
    ans=w
    while True:
        h=[-1]*len(g); h[s]=0; q=deque([s])
        while q:
            i=q.popleft()
            for j,c,_ in g[i]:
                if c and h[j]<0: h[j]=h[i]+1; q.append(j)
        if h[t]<0: return ans
        # Revisit partially used edges by storing a cursor instead.
        p=[0]*len(g)
        def push(i,b):
            if i==t: return b
            while p[i]<len(g[i]):
                e=g[i][p[i]]; j,c,f=e
                if c and h[j]==h[i]+1:
                    a=push(j,min(c,b))
                    if a: e[1]-=a; f[1]+=a; return a
                p[i]+=1
            return 0
        while (a:=push(s,w)): ans-=a

def sums(x):
    # Total count and cost strictly below x, by residue classes.
    n=v=0
    for j in count():
        b=d(j)
        if b>=x: return n,v
        for r in (1,5):
            k=((x-1)//b+6-r)//6
            n+=k; v+=b*k*(r+3*(k-1))

B=512
costs=sorted((m*d(j),m) for j in range(10) for m in range(1,B+1)
             if m%6 in (1,5) and m*d(j)<=B)
assert d(10)>B
print('first tie',next(x for x,k in Counter(x for x,m in costs).items() if k>1))
F={}
for x in range(1,B+1):
    n,v=sums(x)
    F[x]=flow(x)
    assert F[x]==n*x-v==sum(max(0,x-c) for c,_ in costs)
sizes=Counter(); total=0
for n,(x,m) in enumerate(costs,1):
    sizes[m]+=1; total+=x
    A=sorted(b*2**i*3**(k-1-i) for b,k in sizes.items() for i in range(k))
    assert len(A)==n and sum(A)==total==n*x-F[x]
    assert all(y%z for i,y in enumerate(A) for z in A[:i])
print('flow tests',B,'fixed-size certificates',len(costs))
for a in (1,2):
    for J in (10,30,60,120,240):
        M=3**(J//5)
        x=4*3**J*M*round(Q(a*3**J,2**J*M))
        n,v=sums(x)
        K=4*J+20
        lo=sum(Q(1,6*d(j)) for j in range(K))
        hi=lo+Q(1,4*3**K)
        r=[2*(n*x-v-c*x*x)/3**J for c in (hi,lo)]
        e=[2*(v-Q(n*n,4)/c)/3**J for c in (lo,hi)]
        assert max(r[1]-r[0],e[1]-e[0])<Q(1,10**8)
        assert (r[1]<0<e[0] if a==1 else e[1]<0<r[0])
        print(a,J,'2R/3^J, 2E/3^J',float(r[0]),float(e[0]))

# Independent exhaustive recursion, without diagonals, on small initial intervals.
# Split on the smallest remaining element, omitting it or taking it.
from functools import lru_cache
@lru_cache(None)
def best(S):
    if not S: return (0,)
    i=S[0]
    without=best(S[1:])
    take=(10**9,)+tuple(i+z for z in best(tuple(b for b in S if b%i)))
    return tuple(min(u,w) for u,w in zip(without,take)) + (without[len(take):] or take[len(without):])
for x in range(1,39):
    v=best(tuple(range(1,x+1)))
    assert max(x*i-y for i,y in enumerate(v)) == F[x]
print('exhaustive tests through 38 passed')

# Exact oscillation constants with both tails accounted for.
def rho(t): return min(t%2,(-t)%2)**2
for a in (1,2):
    L=Q(5*a*a,23)
    for i in range(41):
        t=a*Q(9,2)**i
        L+=(rho(3*t/2)-rho(t))/3**i
    err=Q(1,2*3**40)
    assert (L+err<0 if a==1 else L-err>0)
    print('L',a,float(L),'exact truncation error at most',err)
