import numpy as np
from scipy.special import ive
rng=np.random.default_rng(1)
def A(d,k): return ive(d/2,k)/ive(d/2-1,k)
ks=np.concatenate([np.linspace(1e-4,5,2000),np.linspace(5,200,2000)])
for d in (4,2):
    a=A(d,ks); tr=a/ks; al=1-(d-1)*a/ks-a**2
    print(f"S^{d-1}: max var along mean {al.max():.5f} (k=0 value {1/d}); max transverse {tr.max():.5f}; k*transverse at k=200: {200*tr[-1]:.4f}")
# K_free(t): E over B of transverse var for one link, vs 1/(4+t),1/(2+t)
for d,c in ((4,4),(2,2)):
    for t in (0.5,1,2,4,8,16):
        y=t*np.eye(d)[0]+np.sqrt(t)*rng.standard_normal((20000,d)); k=np.linalg.norm(y,axis=1)
        print(f"d={d} t={t}: E[transverse var]={np.mean(A(d,k)/k):.4f}  1/({c}+t)={1/(c+t):.4f}  1/({c//2}+t)={1/(c//2+t):.4f}")
# two coupled links exp(J<x,y>) on S^3 x S^3, no tilt: Cov=[[1/4,A/4],[A/4,1/4]] -> op norm (1+A(J))/4
for J in (1,4,16,64): print(f"two-link pair J={J}: op norm {(1+A(4,J))/4:.4f}")
# antipodal vMF mixture on S^3: variance along mu
k=50; a=A(4,k); m2=1-3*a/k; print(f"mixture of vMF(+-50 mu): Var<mu,x> = {m2:.4f}")
