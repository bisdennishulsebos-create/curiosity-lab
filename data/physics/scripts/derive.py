import numpy as np, pickle, json
from scipy.optimize import least_squares
from transit import flux, zsep
import fitw39 as F
G=6.674e-11; RSUN=6.957e8; MSUN=1.989e30
R=pickle.load(open("w39_results.pkl","rb"))
t0=np.array([r["x"][0] for r in R]); e=np.array([r["e"][0] for r in R])
P0=F.P0; ep=np.round((t0-t0[0])/P0).astype(int)
w=1/e**2; A=np.vstack([np.ones_like(ep),ep]).T
cov=np.linalg.inv(A.T@(A*w[:,None])); sol=cov@A.T@(w*t0)
T0,P=sol; sP=np.sqrt(cov[1,1])*max(1,np.sqrt(np.sum(((t0-(sol[0]+sol[1]*ep))/e)**2)/2)); sT0=np.sqrt(cov[0,0])
resid=(t0-(T0+P*ep))*86400
chi2=np.sum((resid/86400/e)**2)
print("epochs",ep,"P=%.6f ± %.6f d"%(P,sP),"O-C (s):",np.round(resid,1),"chi2",chi2)
# refit with JWST-derived P
out=[]
for r,(name,fn,fc,tc,wl) in zip(R,F.SETS):
    x,er,sig,beta,res=F.fit(r["t"],r["f"],P,r["x"][0],r["step"])
    aR,saR=x[2],er[2]
    rho=3*np.pi*aR**3/(G*(P*86400)**2)
    srho=rho*np.sqrt((3*saR/aR)**2+(2*sP/P)**2)
    # data binned to 4 min, detrended by baseline
    p=x; tm=r["t"].mean(); xx=r["t"]-tm
    base=p[6]+p[7]*xx+p[8]*xx**2
    if r["step"] is not None: base=base*np.where(r["t"]>r["step"],1+p[9],1)
    fd=r["f"]/base
    bw=4/1440; edges=np.arange(r["t"].min(),r["t"].max()+bw,bw)
    idx=np.digitize(r["t"],edges)
    bt=[];bf=[];be=[]
    for k in np.unique(idx):
        m=idx==k
        if m.sum()<2: continue
        bt.append((r["t"][m].mean()-x[0])*24); bf.append(fd[m].mean()); be.append(fd[m].std()/np.sqrt(m.sum()))
    tt=np.linspace(-4,4,321)/24+x[0]
    u1=2*np.sqrt(x[4])*x[5]; u2=np.sqrt(x[4])*(1-2*x[5])
    mf=flux(zsep(tt,x[0],P,x[2],x[3]),x[1],u1,u2)
    # raw (unnormalised-by-baseline) binned too, for "what JWST actually recorded"
    rb=[r["f"][idx==k].mean() for k in np.unique(idx) if (idx==k).sum()>=2]
    out.append(dict(name=name,wl=wl,file=r["file"],epoch=int(ep[len(out)]),t0=x[0],t0e=er[0],rp=x[1],rpe=er[1],aR=aR,aRe=saR,b=x[3],be=er[3],u1=u1,u2=u2,
        rho=rho/1000,rhoe=srho/1000,sig_ppm=sig*1e6,beta=beta,npts=len(r["t"]),step_hr=None if r["step"] is None else (r["step"]-x[0])*24,
        step_frac=float(x[9]) if r["step"] is not None else None,
        bin_t=np.round(bt,4).tolist(),bin_f=np.round(bf,6).tolist(),bin_e=np.round(be,6).tolist(),raw_f=np.round(rb,6).tolist(),
        mod_t=np.round((tt-x[0])*24,4).tolist(),mod_f=np.round(mf,6).tolist()))
    print(f"{name:14s} aR={aR:.3f}±{saR:.3f} b={x[3]:.3f} rp={x[1]:.4f} rho={rho/1000:.3f}±{srho/1000:.3f} g/cc")
rhos=np.array([o["rho"] for o in out]); rw=1/np.array([o["rhoe"] for o in out])**2
print("weighted mean rho",np.sum(rhos*rw)/rw.sum(),"+-",1/np.sqrt(rw.sum()),"spread std",rhos.std(ddof=1))
json.dump(dict(P=P,Pe=sP,T0=T0,T0e=sT0,oc_s=resid.round(2).tolist(),chi2=chi2,sets=out),open("w39_analysis.json","w"))
