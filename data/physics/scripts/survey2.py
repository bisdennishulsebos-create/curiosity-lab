import json, re, numpy as np
G=6.674e-11; RSUN=6.957e8; MSUN=1.98847e30
rows=json.load(open("survey_raw.json")); out=[]
def ref(s):
    m=re.search(r'href=(\S+?)\s+target=ref>\s*(.*?)\s*</a>',s or ""); return (m.group(2).replace("&amp;","&"),m.group(1)) if m else (None,None)
def f(x): 
    try: return float(x)
    except: return None
for r in rows:
    P=f(r["pl_orbper"])*86400; aR=f(r["pl_ratdor"]); M=f(r["st_mass"]); Rs=f(r["st_rad"])
    saR=np.nanmean([abs(f(r["pl_ratdorerr1"]) or np.nan),abs(f(r["pl_ratdorerr2"]) or np.nan)])
    sM=np.nanmean([abs(f(r["st_masserr1"]) or np.nan),abs(f(r["st_masserr2"]) or np.nan)])
    sR=np.nanmean([abs(f(r["st_raderr1"]) or np.nan),abs(f(r["st_raderr2"]) or np.nan)])
    rt=3*np.pi*aR**3/(G*P**2)/1000; rs=M*MSUN/(4/3*np.pi*(Rs*RSUN)**3)/1000
    srt=rt*3*saR/aR if np.isfinite(saR) else None
    srs=rs*np.sqrt((sM/M)**2+(3*sR/Rs)**2) if np.isfinite(sM) and np.isfinite(sR) else None
    ra=ref(r["pl_ratdor_reflink"]); rm=ref(r["st_mass_reflink"]); rr=ref(r["st_rad_reflink"])
    e=f(r["pl_orbeccen"])
    out.append(dict(pl=r["pl_name"],P=f(r["pl_orbper"]),aR=aR,aRe=None if not np.isfinite(saR) else saR,M=M,Me=None if not np.isfinite(sM) else sM,R=Rs,Re=None if not np.isfinite(sR) else sR,
        rho_t=round(rt,4),rho_te=None if srt is None else round(srt,4),rho_s=round(rs,4),rho_se=None if srs is None else round(srs,4),ecc=e,
        ref_aR=ra[0],url_aR=ra[1],ref_M=rm[0],url_M=rm[1],ref_R=rr[0],url_R=rr[1],same=(ra[0]==rm[0]),jwst=r["jwst_programs"]))
out.sort(key=lambda o:o["rho_s"])
for o in out:
    z=(o["rho_t"]-o["rho_s"])/np.hypot(o["rho_te"] or 0,o["rho_se"] or 0) if (o["rho_te"] or o["rho_se"]) else np.nan
    o["z"]=None if not np.isfinite(z) else round(float(z),2)
    print(f'{o["pl"]:14s} P={o["P"]:.3f} rho_t={o["rho_t"]:.3f}±{o["rho_te"]} rho_s={o["rho_s"]:.3f}±{o["rho_se"]} z={o["z"]} e={o["ecc"]} same={o["same"]} {o["ref_aR"]} | {o["ref_M"]}')
json.dump(out,open("survey.json","w"))
