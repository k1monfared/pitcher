import math,struct,wave,random
R=44100; bpm=92; b=60/bpm
def f(m): return 440*2**((m-69)/12)
N=int(R*b*64); buf=[0.0]*N
def note(t,d,m,v,k='p'):
    s=int(t*R); n=int(min(d+0.5,3)*R); w=2*math.pi*f(m)/R
    for i in range(n):
        if s+i>=N: break
        x=i/R; e=min(1,x/0.008)*math.exp(-x*(2.2 if k=='p' else 1.4))*(1 if x<d else max(0,1-(x-d)/0.5))
        y=math.sin(w*i)+(0.45*math.sin(2*w*i)+0.2*math.sin(3*w*i)+0.08*math.sin(4*w*i) if k=='p' else 0.3*math.sin(2*w*i))
        buf[s+i]+=v*e*y
ch=[(45,[57,60,64]),(41,[57,60,65]),(48,[55,60,64]),(43,[55,59,62])]
mel=[[69,69,72,74],[69,72,None,74],[76,79,76,None],[74,None,71,None]]
mel2=[[81,79,76,None],[77,76,72,None],[79,None,76,74],[74,71,74,None]]
for bar in range(16):
    r,c=ch[bar%4]; t=bar*4*b
    v=1 if 4<=bar<8 or bar>=12 else .7
    if bar<2:
        for j,m in enumerate(mel[bar]):
            if m: note(t+j*b,b*.95,m,.3)
        continue
    note(t,2*b,r,.30*v,'b'); note(t+2*b,2*b,r,.24*v,'b')
    for j,k in enumerate([0,1,2,1,0,1,2,1]): note(t+j*b/2,b/2,c[k],.13*v)
    if bar>=2:
        for j,m in enumerate((mel2 if (bar//4)%2 else mel)[bar%4]):
            if m: note(t+j*b,b*.95,m,.26*v)
p=max(map(abs,buf))
w=wave.open('/home/k1/patreon-media/raw/song2.wav','wb'); w.setparams((1,2,R,0,'NONE','')); w.writeframes(b''.join(struct.pack('<h',int(x/p*29000)) for x in buf)); w.close()
