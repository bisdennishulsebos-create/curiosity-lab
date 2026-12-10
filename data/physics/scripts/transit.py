import numpy as np
RG = np.linspace(0,1,801)[1:]-0.5/800  # radial grid midpoints
DR = 1/800
def flux(z, p, u1, u2):
    z=np.atleast_1d(z)[:,None]; r=RG[None,:]
    mu=np.sqrt(1-RG**2); I=(1-u1*(1-mu)-u2*(1-mu)**2)[None,:]
    c=(r**2+z**2-p**2)/(2*r*np.maximum(z,1e-9))
    alpha=np.where(c<=-1, np.pi, np.where(c>=1, 0.0, np.arccos(np.clip(c,-1,1))))
    alpha=np.where((z<1e-9)&(r<p), np.pi, alpha)
    blocked=(I*2*r*alpha).sum(1)*DR
    total=(I[0]*2*np.pi*RG).sum()*DR
    return 1-blocked/total
def zsep(t,t0,P,aR,b):
    inc=np.arccos(b/aR); ph=2*np.pi*(t-t0)/P
    z=aR*np.sqrt(np.sin(ph)**2+(np.cos(inc)*np.cos(ph))**2)
    return np.where(np.cos(ph)>0, z, 99.0)
