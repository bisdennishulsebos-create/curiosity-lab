import json, sys, urllib.request, urllib.parse
import time
def mast(req, tries=5):
    for i in range(tries):
        try: return _mast(req)
        except Exception as e:
            if i==tries-1: raise
            time.sleep(3)
def _mast(req):
    data = urllib.parse.urlencode({"request": json.dumps(req)}).encode()
    r = urllib.request.urlopen(urllib.request.Request("https://mast.stsci.edu/api/v0/invoke", data=data), timeout=120)
    return json.load(r)
if __name__ == "__main__":
    name = sys.argv[1]
    res = mast({"service":"Mast.Name.Lookup","params":{"input":name,"format":"json"},"format":"json"})
    ra, dec = res["resolvedCoordinate"][0]["ra"], res["resolvedCoordinate"][0]["decl"]
    obs = mast({"service":"Mast.Caom.Filtered.Position","format":"json","params":{"columns":"obsid,obs_id,target_name,proposal_id,instrument_name,filters,t_min,dataproduct_type,calib_level","filters":[{"paramName":"obs_collection","values":["JWST"]}],"position":f"{ra}, {dec}, 0.02"}})
    for o in obs["data"]:
        if o["dataproduct_type"] in ("timeseries",) or "TS" in (o["instrument_name"] or ""):
            print(o["obsid"], o["obs_id"], o["target_name"], o["proposal_id"], o["instrument_name"], o["filters"], o["calib_level"], o["dataproduct_type"])
