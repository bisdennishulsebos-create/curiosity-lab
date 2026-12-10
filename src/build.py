import json, html, os, shutil
H=os.path.dirname(os.path.abspath(__file__)); R=os.path.dirname(H)
css=open(f"{H}/lab.css").read()
def build(src, out, data=None, prompt=None):
    s=open(f"{H}/{src}").read().replace("/*CSS*/",css)
    if data is not None: s=s.replace("/*DATA*/",open(data).read())
    if prompt: s=s.replace("/*PROMPT*/",html.escape(open(f"{H}/{prompt}").read()))
    for n in ("physics","history"): s=s.replace(f"/*PROMPT_{n.upper()}*/",html.escape(open(f"{H}/prompt-{n}.txt").read()))
    os.makedirs(os.path.dirname(out),exist_ok=True); open(out,"w").write(s); return out
p=build("physics.html",f"{R}/physics/index.html",f"{R}/data/physics/physics_data.json","prompt-physics.txt")
shutil.copy(p,f"{R}/physics/curiosity-lab-physics.html")
if os.path.exists(f"{H}/history.html"):
    h=build("history.html",f"{R}/history/index.html",f"{R}/data/history/history_data.json","prompt-history.txt")
    shutil.copy(h,f"{R}/history/curiosity-lab-history.html")
if os.path.exists(f"{H}/index.html"):
    build("index.html",f"{R}/index.html",f"{R}/data/landing_data.json")
for n in ("physics","history"): shutil.copy(f"{H}/prompt-{n}.txt",f"{R}/prompts/{n}-prompt.txt") if os.path.isdir(f"{R}/prompts") else None
print("built")
