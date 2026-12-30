import sys; sys.path.insert(0,"clips"); from film import *
P="com.k1.pitcher"
def names(): return [q[0] for q in nodes() if q[0]]
def tn(x,exact=True,w=1.2):
    n=find(x,exact)
    if n: sh(f"input tap {(n[1][0]+n[1][2])//2} {(n[1][1]+n[1][3])//2}"); time.sleep(w)
    return bool(n)
sh(f"am force-stop {P}"); sh(f"monkey -p {P} -c android.intent.category.LAUNCHER 1"); time.sleep(3); print(names())
for f in ("Evening Study","Quiet Morning","Blue Lantern"):
    for _ in range(4):
        if not tn("Skip"): break
    if not find("Import",True): tn("Library",w=1.5)
    if not tn("Import",w=2.5): print("no import",names()); break
    if not find(f,False): tn("Show roots",w=1.2); print(names()[:20]); tn("Android SDK built",False,1.8) or tn("sdk_",False,1.8); tn("Music",w=1.8)
    print("pick",f,tn(f,False,4)); 
for _ in range(4):
    if not tn("Skip"): break
print(names()); shot("clips/raw/p.png")
