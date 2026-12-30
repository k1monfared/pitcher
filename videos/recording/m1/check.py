import subprocess,numpy as np,re
R=22050
def au(n): return np.frombuffer(subprocess.run(['ffmpeg','-loglevel','error','-i',f'snd/{n}.mp4','-ac','1','-ar',str(R),'-f','f32le','-'],capture_output=True).stdout,np.float32)
def onsets(x,f):   # energy at a click tone, 3 ms steps
    h=int(.003*R); w=int(.012*R); t=np.arange(w)/R; k=np.exp(-2j*np.pi*f*t)*np.hanning(w)
    e=np.array([abs((x[i:i+w]*k).sum()) for i in range(0,len(x)-w,h)]); th=.35*e.max(); on=[]
    for i in range(1,len(e)):
        if e[i]>th and e[i-1]<=th and (not on or i*h/R-on[-1]>.15): on.append(i*h/R)
    return np.array(on)
def cmp(n,vis,fs):
    x=au(n); o=np.sort(np.concatenate([onsets(x,f) for f in fs])); d=[(o[np.abs(o-v).argmin()]-v)*1000 for v in vis]
    print(n,'beats seen',len(vis),'| audio minus picture ms: median %.0f, worst %.0f'%(np.median(d),max(d,key=abs)))
def vis(n,c='P[BO]',gap=.4):
    out=[]
    for a in re.findall(r'(\d+\.\d+) P[BO]\d+@',open(f'raw/scan-{n}.txt').read()):
        a=float(a)
        if not out or a-out[-1]>gap: out.append(a)
    return out
if __name__=="__main__": cmp('metronome-1-intro',vis('1-intro'),(1000,1250)); cmp('metronome-2-features',vis('2-features'),(900,1250))
if __name__=="__main__": cmp('metronome-5-connector',[37.73,38.17,38.63,39.10,39.57,40.03,40.50,40.93,41.40,41.83,42.27,42.70,43.13,43.57,43.97,44.40],(2700,2100))
# pitcher: compare the soundtrack with the untouched song, find the shift in cents
import wave,sys
if __name__!="__main__": sys.modules[__name__].__dict__["_s"]=1
w=wave.open('raw/song2.wav'); s=np.frombuffer(w.readframes(w.getnframes()),np.int16)[::2]/32768
def shift(y,z):
    n=1<<17; f=np.fft.rfftfreq(n,1/R); g=np.geomspace(200,1400,24000); L=lambda v: np.interp(g,f,np.abs(np.fft.rfft(v*np.hanning(len(v)),n)))
    a,b=L(z),L(y); st=1200*np.log2(g[1]/g[0]); c=[(np.dot(a[max(0,-k):len(a)-max(0,k)],b[max(0,k):len(b)-max(0,-k)]),k*st) for k in range(-2000,2001,4)]; return max(c)[1]
x=au('pitcher-1-intro')
for t,want in ((3.2,0),(6.45,72),(9.5,-6),(13,0),(14.75,100),(18,200),(23,0),(26,200)):
    d=.7 if t in(6.45,14.75) else 1.4; y=x[int(t*R):int((t+d)*R)]; p=t-1.6; print(f'pitcher-1 at {t}s: screen {want:+d}, sound {shift(y,s[int(p*R):int((p+d)*R)]):+.0f} cents')
