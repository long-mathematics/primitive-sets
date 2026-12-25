"""Illustration only. Run from repo root with NumPy and Matplotlib."""
import numpy as np
import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt
from pathlib import Path

B,r=4.5,2/3
alpha=np.log(3)/np.log(B)
C=sum(1/(6*(2*3**j-2**j)) for j in range(60))
lam=(2*C)**(-alpha)

def variance(p):
    ans=0.
    for i in range(-11,25):
        x=p*B**(-i)
        for j in range(i,25):
            y=x*r**(j-i)
            # Small-argument covariance evaluated without the constant.
            def k(t):
                u=np.abs(t)%2
                return -(u*(2-u))**2/6
            ans+=3.**(i+j-2*(j-i))*(1 if i==j else 2)*(k(3*(x-y))-k(3*x-2*y)-k(2*x-3*y)+k(2*(x-y)))
    return ans/(4*(8*p)**(2*alpha))

def density(xs):
    # Mix uniform intervals analytically after sampling all other variables.
    rng=np.random.default_rng(1297)
    n=2**19
    p=B**(-rng.random(n))
    z=2*rng.random(n)
    ell=rng.geometric(2/3,n)
    d=rng.integers(1,3,n)
    A=np.minimum(z/p,2)-np.minimum(z/p,3*r**ell)
    Y=np.zeros(n)
    for j in range(36):
        Y+=r**j*rng.integers(2,size=n)
    S=A+r**ell*(3-3/7*(d+r*Y))
    t=-4*p-4*p*z/7+20*p*p/23+4*p*S
    g=lambda x:(x%2-1)**2
    for i in range(14):
        t+=3.**(-i)*(g(3**i*z-3*p*B**i)-g(3**i*z-2*p*B**i))
    hi=t/(2*(8*p)**alpha)
    width=18*p*r**(ell+1)/(7*(8*p)**alpha)
    def steps(y):
        return np.bincount(np.searchsorted(xs,y),weights=1/(width*n),minlength=len(xs)+1)[:-1].cumsum()
    return steps(hi-width)-steps(hi)

if __name__=='__main__':
    fig,axes=plt.subplots(1,2,figsize=(11.8,4.25))
    ink,blue,red='#162c40','#006f78','#bd4e2e'
    for a in axes:
        a.spines[['left','right','top']].set_visible(False)
        a.spines['bottom'].set_color('#b9c6cd')
        a.tick_params(length=0,pad=6,colors=ink)
        a.grid(axis='y',color='#e0e7ec',lw=.8)
        a.set_axisbelow(True)
    a,b=axes
    x=np.linspace(-.49,.49,701)
    f=density(x)
    a.plot(x,f,color=blue,lw=2,label='Weighted')
    a.plot(-lam*x,f/lam,color=red,lw=2,label='Minimum sum')
    a.set(xlim=(-.91,.91),ylim=(0,3.25),xlabel='Normalized error')
    u=np.linspace(0,1,1801)
    p=B**(u-1)
    v=variance(p)
    s=np.r_[0.,np.cumsum(np.diff(p)*(v[1:]+v[:-1])/2)]
    w=(s+s[-1]/(B-1))/p
    b.plot(u,v,color=blue,lw=1.6,label='Fixed scale')
    b.plot(u,w,color=red,lw=2.5,label='All inputs to cutoff')
    b.set(xlim=(0,1),xlabel='Fraction of one logarithmic cycle')
    b.ticklabel_format(style='plain',axis='y',useOffset=False)
    for ax,title in zip(axes,['Density under logarithmic sampling','Variance of the weighted error']):
        ax.set_title(title,loc='left',fontsize=14,color=ink,pad=32,weight='bold')
        ax.legend(loc='lower left',bbox_to_anchor=(0,1),frameon=False,borderaxespad=0,ncol=2,fontsize=10)
    fig.tight_layout(pad=1.4,w_pad=3)
    Path('figures').mkdir(exist_ok=True)
    fig.savefig('figures/laws.png',dpi=160)
