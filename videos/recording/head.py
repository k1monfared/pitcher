# Playhead (white vertical line in the waveform) and pitch-number changes per frame.
import sys,subprocess,numpy as np
n=sys.argv[1]
def rd(c,w,h):
    p=subprocess.run(['ffmpeg','-loglevel','error','-threads','2','-i',f'out/{n}.mp4','-vf',f'crop={w}:{h}:{c[0]}:{c[1]}','-r','30','-f','rawvideo','-pix_fmt','gray','-'],capture_output=True).stdout
    return np.frombuffer(p,np.uint8).reshape(-1,h,w)
top=rd((190,1228),700,24)
print('PLAYHEAD',end=' ')
pv=None
for i,f in enumerate(top):
    m=np.median(f,axis=0).astype(int); x=int(m.argmax()); v=int(m[x])
    if i%6==0 or (pv is not None and abs(x-pv)>4): print(f'{i/30:.2f}:{x if v>120 else None}',end=' ')
    pv=x
num=rd((330,680),420,140); print('\nNUM',end=' ')
pv=None
for i,f in enumerate(num):
    if pv is None or np.abs(f.astype(int)-pv).mean()>1.2: print(f'{i/30:.2f}',end=' '); pv=f.astype(int)
print()
