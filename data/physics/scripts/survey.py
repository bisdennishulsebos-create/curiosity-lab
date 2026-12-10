import json, urllib.request, urllib.parse, csv, io
from mast import mast
hosts=["WASP-39","WASP-107","WASP-80","WASP-17","WASP-96","WASP-43","WASP-18","WASP-121","HD 209458","HD 189733","GJ 1214","GJ 486","LHS 475","GJ 1132","LTT 9779","K2-18","TOI-270","HAT-P-26","WASP-69","WASP-52","WASP-166","HAT-P-18","WASP-19","TRAPPIST-1","LHS 1140","WASP-76","WASP-127","HAT-P-12","WASP-77 A","GJ 3470","HAT-P-11","WASP-15","WASP-94 A","WASP-63","KELT-11","TOI-776","L 98-59","GJ 357","LHS 3844","TOI-1231"]
cols="pl_name,hostname,ra,dec,pl_orbper,pl_orbpererr1,pl_ratdor,pl_ratdorerr1,pl_ratdorerr2,st_mass,st_masserr1,st_masserr2,st_rad,st_raderr1,st_raderr2,pl_ratdor_reflink,st_mass_reflink,st_rad_reflink,pl_orbeccen,pl_bmassj,pl_radj"
q=f"select {cols} from pscomppars where hostname in ({','.join(repr(h) for h in hosts)})"
u="https://exoplanetarchive.ipac.caltech.edu/TAP/sync?"+urllib.parse.urlencode({"query":q,"format":"csv"})
rows=list(csv.DictReader(io.StringIO(urllib.request.urlopen(u,timeout=60).read().decode())))
out=[]
for r in rows:
    if not (r["pl_ratdor"] and r["st_mass"] and r["st_rad"] and r["pl_orbper"]): continue
    obs=mast({"service":"Mast.Caom.Filtered.Position","format":"json","params":{"columns":"proposal_id,instrument_name","filters":[{"paramName":"obs_collection","values":["JWST"]},{"paramName":"dataproduct_type","values":["timeseries"]}],"position":f"{r['ra']}, {r['dec']}, 0.01"}})
    props=sorted({o["proposal_id"] for o in obs["data"]})
    r["jwst_programs"]=props
    print(r["pl_name"], r["pl_ratdor"], r["st_mass"], r["st_rad"], len(props), props[:6])
    if props: out.append(r)
json.dump(out,open("survey_raw.json","w"),indent=1)
