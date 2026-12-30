"""adb helper: ui.py cmd... ; used by the recording scripts"""
import subprocess,re,sys,time,html
ADB=['/home/k1/Android/Sdk/platform-tools/adb','-s','emulator-5580']
def sh(c): return subprocess.run(ADB+['shell',c],capture_output=True,text=True).stdout
def nodes():
    for _ in range(3):
        sh('uiautomator dump /sdcard/u.xml'); x=sh('cat /sdcard/u.xml')
        if '<node' in x: break
        time.sleep(.5)
    out=[]
    for m in re.finditer(r'<node [^>]*>',x):
        a=dict(re.findall(r'([\w-]+)="([^"]*)"',m.group(0)))
        l,t,r,b=map(int,re.findall(r'\d+',a['bounds']))
        out.append((html.unescape(a.get('text') or a.get('content-desc') or ''),(l,t,r,b),a.get('clickable')=='true',a.get('class','').split('.')[-1]))
    return out
def find(s,exact=False,idx=0):
    r=[n for n in nodes() if (n[0]==s if exact else s.lower() in n[0].lower())]
    return r[idx] if len(r)>idx else None
def tap(s,exact=False,idx=0,wait=1.0):
    n=find(s,exact,idx) if isinstance(s,str) else None
    if isinstance(s,str) and not n: print('MISSING',s); return False
    x,y=((n[1][0]+n[1][2])//2,(n[1][1]+n[1][3])//2) if n else s
    sh(f'input tap {x} {y}'); time.sleep(wait); return True
def wait(s,exact=True,secs=12):
    e=time.time()+secs
    while time.time()<e:
        n=find(s,exact)
        if n: return n
        time.sleep(.3)
    print('TIMEOUT',s,[n[0] for n in nodes() if n[0]][:25]); sys.exit(1)
def go(s,exact=True,w=1.0):
    n=wait(s,exact); x,y=(n[1][0]+n[1][2])//2,(n[1][1]+n[1][3])//2; sh(f'input tap {x} {y}'); time.sleep(w)
def dump():
    for t,b,c,k in nodes():
        if t or c: print(b,'C' if c else ' ',k,repr(t))
def shot(p): open(p,'wb').write(subprocess.run(ADB+['exec-out','screencap','-p'],capture_output=True).stdout)
if __name__=='__main__':
    dump()
