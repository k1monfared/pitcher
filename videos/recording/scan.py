# Reads one frame at a time: prints play state and lit circles whenever they change.
import sys,subprocess,numpy as np
n=sys.argv[1]; watch='watch' in n
x,y,w,h=(60,400,900,850) if watch else (180,400,720,1300)
p=subprocess.Popen(['ffmpeg','-loglevel','error','-threads','2','-i',f'out/{n}.mp4','-vf',f'crop={w}:{h}:{x}:{y},scale={w//2}:{h//2}:flags=neighbor','-r','30','-f','rawvideo','-pix_fmt','rgb24','-'],stdout=subprocess.PIPE)
w//=2; h//=2; prev=None; i=0
while True:
    d=p.stdout.read(w*h*3)
    if len(d)<w*h*3: break
    a=np.frombuffer(d,np.uint8).reshape(h,w,3).astype(np.int16); r,g,b=a[...,0],a[...,1],a[...,2]
    stop=((r>110)&(g<50)&(b<50)).sum()
    if watch: ms=(('O',(r>220)&(g>60)&(g<130)&(b<60)),('W',(r>225)&(g>225)&(b>225)&(np.arange(h)[:,None]>150)&(np.arange(h)[:,None]<330)))
    else: ms=(('B',(r<70)&(g>120)&(g<175)&(b>215)),('O',(r>230)&(g>130)&(g<175)&(b<50)))
    s=[]
    for nm,m in ms:
        c=int(m.sum())
        if c>20: ys,xs=np.nonzero(m); s.append(f'{nm}{c//15*15}@{xs.mean():.0f},{ys.mean():.0f}')
    k=('P' if stop>1000 else '-')+' '.join(s)
    if k!=prev: print(f'{i/30:.2f} {k}',end=' | ')
    prev=k; i+=1
