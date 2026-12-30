import subprocess,numpy as np,re
R=22050
def au(n): return np.frombuffer(subprocess.run(['ffmpeg','-loglevel','error','-i',f'snd/{n}.mp4','-ac','1','-ar',str(R),'-f','f32le','-'],capture_output=True).stdout,np.float32)
def onsets(x,f):   # energy at a click tone, 3 ms steps
    h=int(.003*R); w=int(.012*R); t=np.arange(w)/R; k=np.exp(-2j*np.pi*f*t)*np.hanning(w)
    e=np.array([abs((x[i:i+w]*k).sum()) for i in range(0,len(x)-w,h)]); th=.35*e.max(); on=[]
    for i in range(1,len(e)):
        if e[i]>th and e[i-1]<=th and (not on or i*h/R-on[-1]>.15): on.append(i*h/R)
    return np.array(on)
