from snd import *
def ringb(n, xs, y, hf, t0, t1):
    o = subprocess.run(['python3','ring.py',n,','.join(map(str,xs)),str(y),str(hf),str(t0),str(t1)],capture_output=True,text=True).stdout.split('\n')[1]
    return [(float(a.split(':')[0]), int(a.split(':')[1])) for a in o.split()]
def grid(t0, q, n, first=0, pat=(2,1,1,1)): return [(t0+k*q, (first+k)%len(pat), pat[(first+k)%len(pat)]) for k in range(n)]
def drive(buf, beats, fn, music=1.0):
    for k,(t,i,st) in enumerate(beats):
        if st: put(buf, t, fn(st==2))
def phone(ac): return click('beep' if ac else 'mid', ac)
def m5():
    c,E,b,T=load('metronome-5-connector')
    a=grid(10.10,.5,10); w=grid(17.57,.5,11); p=grid(17.67,.5,11); f=grid(37.73,60/130,9)+grid(41.83,60/140,7)
    put(b,0,pad(CH[0][1],10.3,.05)); bed(b[int(15.2*R):],[],2.2,.4,arp=False); beatmusic(b,a,clickfn=watchbeep)
    beatmusic(b,p,clickfn=phone); drive(b,w,lambda ac: watchbeep(ac)*.6)
    s=int(23.2*R); bed(b[s:],[x-23.2 for x in (c[4],c[5])],37.5-23.2,.5); beatmusic(b,f,clickfn=watchbeep); put(b,44.8,pad((57,60,64,69),T-44.8,.08)); finish('metronome-5-connector',b)
def m7():
    c,E,b,T=load('metronome-7-settings'); bed(b,c[:6],42.7,.5); beatmusic(b,grid(42.97,.6,11)); put(b,49.2,pad((57,60,64,69),T-49.2,.08)); finish('metronome-7-settings',b)
def m8():
    c,E,b,T=load('metronome-8-watch-setup'); bed(b,c+[E],T,1); finish('metronome-8-watch-setup',b,lufs=-20,fade=2)
S7=(2,0,0,1,0,1,0)
def riff(b, beats):
    """3+2+2: the bass and melody move on 1, 4 and 6; light eighths in between."""
    bar=-1
    for t,i,st in beats:
        if i==0 or bar<0: bar+=1
        root,c=CH[bar%4]
        if i==0: put(b,t,bass(root,.95,.34)); put(b,t,pad(c,7*60/210,.05))
        if i==3: put(b,t,bass(root+12,.6,.2))
        if i==5: put(b,t,bass(root+7,.6,.2))
        m=((c[0]+12,c[1]+12,c[2]+12),(c[2]+12,c[1]+12),(c[1]+12,c[0]+12)); seq=[x for g in m for x in g]
        put(b,t,pluck(seq[i],.8,.15 if i in (0,3,5) else .06))
def seven(tp,tw,np_,nw):
    c,E,b,T=load('metronome-6-seven-eight'); q=60/210; p=grid(tp,q,np_,0,S7); w=grid(tw,q,nw,0,S7)
    bed(b,c[:4]+[c[4]],tp-.2,.4,arp=False); riff(b,p); drive(b,p,phone); riff(b,w); drive(b,w,watchbeep)
    a=tp+np_*q; put(b,a,pad(CH[0][1],tw-a+.3,.05)); e=tw+nw*q; put(b,e,pad((57,60,64,69),T-e,.08)); finish('metronome-6-seven-eight',b)
if __name__=='__main__':
    for a in sys.argv[1:]: globals()[a]()
