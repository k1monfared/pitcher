# Which beat circle has the ring, per frame. args: name xs(comma) y half t0 t1
import sys,subprocess,numpy as np
n=sys.argv[1]; xs=[int(v) for v in sys.argv[2].split(',')]; yc=int(sys.argv[3]); hf=int(sys.argv[4]); t0=float(sys.argv[5]); t1=float(sys.argv[6])
x0=xs[0]-hf-8; w=xs[-1]+hf+8-x0; h=2*hf+16; w+=w%2; h+=h%2; y0=yc-hf-8
p=subprocess.run(['ffmpeg','-loglevel','error','-threads','2','-ss',str(t0),'-i',f'out/{n}.mp4','-t',str(t1-t0),'-vf',f'crop={w}:{h}:{x0}:{y0}','-r','30','-f','rawvideo','-pix_fmt','gray','-'],capture_output=True).stdout
a=np.frombuffer(p,np.uint8).reshape(-1,h,w)
c=np.array([[ (f[:,max(0,x-x0-hf):x-x0+hf]>90).sum() for x in xs] for f in a]); base=np.percentile(c,15,axis=0); d=c-base; prev=None
print('base',base,'max',d.max(0))
for i,r in enumerate(d):
    k=int(r.argmax()) if r.max()>.5*d.max() else -1
    if k!=prev: print(f'{t0+i/30:.2f}:{k}',end=' ')
    prev=k
print()
