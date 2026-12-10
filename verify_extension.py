from itertools import combinations_with_replacement
from math import isqrt,gcd
K=22500
SOLVED={(3,4,4),(3,4,5),(3,4,7),(3,5,5),(4,4,5)}
def root(v,e):
    lo,hi=0,1<<((v.bit_length()+e-1)//e)
    while hi-lo>1:
        m=(lo+hi)//2
        if m**e<=v:lo=m
        else:hi=m
    return lo

def regions():
    # K < 2^15; H < 2^(1260/13), so k <= 96.
    primes=sorted([4]+[p for p in range(3,97,2) if all(p%d for d in range(3,isqrt(p)+1,2))])
    for i,j,k in combinations_with_replacement(primes,3):
        if i==k or i==j==3 or (i,j,k) in SOLVED:continue
        D=i*j*k; S=i*j+i*k+j*k; d=4*D-5*S
        assert 105*S<=71*D and d>0
        if k*d>=60*D:continue
        # R^D <= H^S * k^(ik) j^(ij) / (j+k)^(ik+ij)
        num=K**(4*D)*k**(5*i*k)*j**(5*i*j)
        den=(j+k)**(5*i*(j+k))
        if (den<<(k*d))>num:continue
        bits=k
        while (den<<(bits*d))<num:bits+=1
        old=(1<<((56*D+d-1)//d)) if k*d<56*D else 0
        if (1<<bits)>old:yield (i,j,k),1<<bits,old

def run():
    regions_count=pairs=hits=0
    for (i,j,k),L,old in regions():
        regions_count+=1
        jp=[(a,a**j) for a in range(2,root(L,j)+1)]
        kp=[(b,b**k) for b in range(2,root(L,k)+1)]
        pairs+=len(jp)*len(kp)
        mod={3:9*7*13*19,4:16*5*13,5:11*25}.get(i,101)
        ok={pow(r,i,mod) for r in range(mod)}
        for b,v in kp:
            for a,u in jp:
                for w in (u+v,abs(u-v)):
                    if w<2**i or w>L or max(u,v,w)<=old or w%mod not in ok:continue
                    if root(w,i)**i==w:
                        hits+=1
                        if gcd(a,b)==1:raise RuntimeError(('primitive',i,j,k,a,b,w))
    print(regions_count,pairs,hits,0)

if __name__=='__main__':run()
