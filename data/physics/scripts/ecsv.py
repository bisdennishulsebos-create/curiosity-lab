import numpy as np
def read(f):
    lines=[l for l in open(f) if not l.startswith("#")]
    hdr=lines[0].split()
    arr=np.array([[float(x) if x not in ("nan","") else np.nan for x in l.split()] for l in lines[1:] if l.strip()])
    return {h:arr[:,i] for i,h in enumerate(hdr)}
