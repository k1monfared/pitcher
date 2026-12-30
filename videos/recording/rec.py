"""Records a scripted run of an app in the emulator and composes a captioned 1080x1920 video."""
import subprocess,time,json,os,sys
from PIL import Image,ImageDraw,ImageFont
from ui import *
W,H=1080,1920; PW,PH=720,1600; PX,PY=180,296
FB=subprocess.run(['fc-match','-f','%{file}','sans:bold'],capture_output=True,text=True).stdout
FR=subprocess.run(['fc-match','-f','%{file}','sans'],capture_output=True,text=True).stdout
class Rec:
    def __init__(s,name,app,accent): s.name,s.app,s.accent=name,app,accent; s.caps=[]
    def start(s):
        sh('rm -f /data/local/tmp/r.mp4'); s.p=subprocess.Popen(ADB+['shell','screenrecord --bit-rate 10000000 --time-limit 175 /data/local/tmp/r.mp4'])
        for _ in range(50):
            if 'r.mp4' in sh('ls /data/local/tmp/r.mp4 2>/dev/null'): break
            time.sleep(.1)
        time.sleep(.4); s.t0=time.time()-.4
    def cap(s,t,hold=.6): s.caps.append((time.time()-s.t0,t)); time.sleep(hold)
    def stop(s,hold=2):
        time.sleep(hold); s.end=time.time()-s.t0; sh('pkill -INT screenrecord'); s.p.wait(timeout=15); time.sleep(.5)
        os.makedirs('raw',exist_ok=True)
        subprocess.run(ADB+['pull','/data/local/tmp/r.mp4',f'raw/{s.name}.mp4'],capture_output=True)
        json.dump(dict(name=s.name,app=s.app,accent=s.accent,caps=s.caps,end=s.end),open(f'raw/{s.name}.json','w'))
def wrap(d,t,f,w):
    out=[];cur=''
    for x in t.split():
        c=(cur+' '+x).strip()
        if d.textlength(c,font=f)<=w: cur=c
        else: out.append(cur);cur=x
    return out+[cur]
def compose(name,url,crf=22,src=None,box=None):
    m=json.load(open(f'raw/{name}.json')); os.makedirs('out',exist_ok=True); tmp=f'raw/_{name}'; os.makedirs(tmp,exist_ok=True)
    px,py,pw,ph=box or (PX,PY,PW,PH)
    bg=Image.new('RGBA',(W,H),(14,15,20,255)); d=ImageDraw.Draw(bg)
    d.rounded_rectangle((px-10,py-10,px+pw+10,py+ph+10),50,fill=(44,46,56,255))
    d.rounded_rectangle((px,py,px+pw,py+ph),40,fill=(0,0,0,0)); bg.save(tmp+'/bg.png')
    n=len(m['caps']); ins=[];fl=[]
    f1=ImageFont.truetype(FB,46); f2=ImageFont.truetype(FB,28)
    for i,(t,c) in enumerate(m['caps']):
        im=Image.new('RGBA',(W,py-12),(0,0,0,0)); d=ImageDraw.Draw(im)
        d.text((60,34),m['app'],font=f2,fill=m['accent']); s=f'{i+1} / {n}'; d.text((W-60-d.textlength(s,font=f2),34),s,font=f2,fill=(150,152,165))
        L=wrap(d,c,f1,W-120); assert len(L)<=3,(len(L),c)
        y=88+(3-len(L))*28
        for l in L: d.text((W/2-d.textlength(l,font=f1)/2,y),l,font=f1,fill=(245,245,250)); y+=60
        im.save(f'{tmp}/c{i}.png')
    end=Image.new('RGBA',(W,H),(14,15,20,255)); d=ImageDraw.Draw(end)
    fs=110
    while d.textlength(m['app'],font=ImageFont.truetype(FB,fs))>W-140: fs-=4
    for t,f,y,c in((m['app'],ImageFont.truetype(FB,fs),800,(245,245,250)),('Free and open source. No ads.',ImageFont.truetype(FR,42),950,(170,172,185)),(url,ImageFont.truetype(FB,44),1040,m['accent'])):
        d.text((W/2-d.textlength(t,font=f)/2,y),t,font=f,fill=c)
    end.save(tmp+'/end.png'); E=m['end']; T=E+2.5
    cmd=['ffmpeg','-loglevel','error','-y','-i',src or f'raw/{name}.mp4','-loop','1','-i',tmp+'/bg.png','-loop','1','-i',tmp+'/end.png']
    for i in range(n): cmd+=['-loop','1','-i',f'{tmp}/c{i}.png']
    g=f'[0:v]fps=30,scale={pw}:{ph},tpad=stop_mode=clone:stop_duration=60,pad={W}:{H}:{px}:{py}:black[v];[v][1:v]overlay[a0];'
    for i,(t,_) in enumerate(m['caps']):
        t1=m['caps'][i+1][0] if i+1<n else E
        g+=f"[a{i}][{i+3}:v]overlay=0:0:enable='between(t,{0 if i==0 else t:.2f},{t1-.01:.2f})'[a{i+1}];"
    g+=f"[a{n}][2:v]overlay=0:0:enable='gte(t,{E:.2f})',format=yuv420p[o]"
    subprocess.run(cmd+['-filter_complex',g,'-map','[o]','-t',f'{T:.2f}','-c:v','libx264','-preset','fast','-crf',str(crf),'-movflags','+faststart',f'out/{name}.mp4'],check=True)
    print(name,round(T,1),'s',os.path.getsize(f'out/{name}.mp4')//1024,'KB')
def swipe(x1,y1,x2,y2,ms=700,wait=.6): sh(f'input swipe {x1} {y1} {x2} {y2} {ms}'); time.sleep(wait)
def t(x,y,wait=1.0): sh(f'input tap {x} {y}'); time.sleep(wait)
def app(p,wait=2): sh(f'monkey -p {p} -c android.intent.category.LAUNCHER 1'); time.sleep(wait)
P='com.k1.pitcher'
def preset(song='Blue Lantern'):
    sh(f'am force-stop {P}'); app(P,3)
    for _ in range(10):
        if find('tuner',True) and find(song,True): break
        if find('Close',True) or find('Import',True): go(song,w=3)
        time.sleep(.5)
    wait('tuner')
    if find('Skip',True): go('Skip')
def center(n): return (n[1][0]+n[1][2])//2,(n[1][1]+n[1][3])//2
def hold(s,exact=True,ms=900,wait=1.2):
    n=find(s,exact)
    if not n: print('MISSING hold',s); return False
    x,y=center(n); swipe(x,y,x,y,ms,wait); return True
def drag(pts,steps=12,holdfirst=0,wait=.8):
    """finger drag through points with real touch events"""
    x0,y0=pts[0]; c=[f'input motionevent DOWN {x0} {y0}']
    if holdfirst: c.append(f'sleep {holdfirst}')
    for (a,b),(p,q) in zip(pts,pts[1:]):
        for i in range(1,steps+1): c.append(f'input motionevent MOVE {int(a+(p-a)*i/steps)} {int(b+(q-b)*i/steps)}')
    c.append(f'input motionevent UP {pts[-1][0]} {pts[-1][1]}'); sh('; '.join(c)); time.sleep(wait)
def typ(s,wait=.6): sh("input text '"+s.replace(' ','%s').replace("'","")+"'"); time.sleep(wait)
def sheet(name):
    subprocess.run(['ffmpeg','-loglevel','error','-y','-i',f'out/{name}.mp4','-vf','fps=1/2.5,scale=200:-1,tile=8x3','-frames:v','1',f'raw/sheet-{name}.png'])
