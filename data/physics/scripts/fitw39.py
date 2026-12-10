import numpy as np, json
from scipy.optimize import least_squares
from ecsv import read
from transit import flux, zsep
SETS=[("NIRSpec PRISM","../jwst_whtlt/jw01366-o004_t001_nirspec_clear-prism-s1600a1-sub512_whtlt.ecsv","whitelight_flux_NRS1","BJD_TDB_NRS1","0.6–5.3 µm"),
      ("NIRCam F322W2","../jwst_whtlt/jw01366-o002_t001_nircam_f322w2-grismr-subgrism256_whtlt.ecsv","whitelight_flux","BJD_TDB","2.4–4.0 µm"),
      ("NIRISS SOSS","../jwst_whtlt/jw01366-o001_t001_niriss_clear-gr700xd-substrip256_whtlt.ecsv","whitelight_flux_order_1","BJD_TDB","0.85–2.8 µm"),
      ("NIRSpec G395H","../jwst_whtlt/jw01366-o003_t001_nirspec_f290lp-g395h-s1600a1-sub2048_whtlt.ecsv","whitelight_flux_NRS2","BJD_TDB_NRS2","3.8–5.2 µm (NRS2)")]
P0=4.0552765
def load(fn,fc,tc,bin_to=None):
    d=read(fn); t=d[tc]; f=d[fc]; ok=np.isfinite(f)&np.isfinite(t)
    t,f=t[ok],f[ok]
    from scipy.ndimage import median_filter
    f=f/np.median(f); med=median_filter(f,31,mode='nearest'); mad=np.median(np.abs(f-med))*1.4826
    good=np.abs(f-med)<5*mad; t,f=t[good],f[good]
    if len(t)>2000:  # bin PRISM to ~ 1 min
        n=len(t)//540; m=len(t)//n*n
        t=t[:m].reshape(-1,n).mean(1); f=f[:m].reshape(-1,n).mean(1)
    f=f/np.median(f)
    keep=t>t.min()+0.5/24   # drop first 30 min (detector settling ramp)
    return t[keep],f[keep],t,f
def model(p,t,P,step_t):
    t0,rp,aR,b,q1,q2,c0,c1,c2,s=p
    u1=2*np.sqrt(q1)*q2; u2=np.sqrt(q1)*(1-2*q2)
    tm=t.mean(); x=t-tm
    base=c0+c1*x+c2*x**2
    if step_t is not None: base=base*np.where(t>step_t,1+s,1)
    return base*flux(zsep(t,t0,P,aR,b),rp,u1,u2)
def fit(t,f,P,tguess,step_t=None):
    lo=[tguess-0.05,0.1,5,0,0,0,0.9,-1,-5,-0.05]; hi=[tguess+0.05,0.2,20,0.95,1,1,1.1,1,5,0.05]
    fun=lambda p:(model(p,t,P,step_t)-f)
    best=None
    for b0 in [0.25,0.45,0.65]:
        for a0 in [10.5,11.4,12.3]:
            p0=[tguess,0.146,a0,b0,0.3,0.3,1,0,0,0]
            rr=least_squares(fun,p0,bounds=(lo,hi),x_scale='jac')
            if best is None or rr.cost<best.cost: best=rr
    r=best
    res=r.fun; sig=np.std(res)
    J=r.jac; cov=np.linalg.pinv(J.T@J)*sig**2
    # red-noise beta factor (time-averaging)
    betas=[]
    for nb in [5,10,20]:
        m=len(res)//nb*nb; rb=res[:m].reshape(-1,nb).mean(1)
        exp=sig/np.sqrt(nb)*np.sqrt((m//nb)/(m//nb-1)); betas.append(max(1,np.std(rb)/exp))
    beta=np.mean(betas)
    err=np.sqrt(np.diag(cov))*beta
    return r.x,err,sig,beta,res
out=[]
for P in [P0,None]:
    pass
results=[]
for name,fn,fc,tc,wl in SETS:
    t,f,traw,fraw=load(fn,fc,tc)
    tg=t[np.argmin(np.convolve(f,np.ones(15)/15,'same')[10:-10])+10]
    step=None
    if "G395H" in name:
        # locate the flux jump: largest jump in smoothed residual-free series inside transit
        sm=np.convolve(f,np.ones(9)/9,'same'); dj=sm[9:]-sm[:-9]
        mid=(t>tg-0.04)&(t<tg+0.04)
        idx=np.argmin(np.where(mid[:-9],dj,0)); step=t[idx+4]
    x,e,sig,beta,res=fit(t,f,P0,tg,step)
    results.append(dict(name=name,wl=wl,t=t,f=f,x=x,e=e,sig=sig,beta=beta,res=res,step=step,file=fn.split("/")[-1],traw=traw,fraw=fraw))
    print(f"{name:15s} t0={x[0]:.5f}±{e[0]:.5f} rp={x[1]:.4f}±{e[1]:.4f} aR={x[2]:.3f}±{e[2]:.3f} b={x[3]:.3f}±{e[3]:.3f} sig={sig*1e6:.0f}ppm beta={beta:.2f} step={step}")
np.save("w39_fit1.npy",np.array([[r['x'][0],r['e'][0]] for r in results]))
import pickle; pickle.dump(results,open("w39_results.pkl","wb"))
