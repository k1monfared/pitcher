from snd import *
def met1():
    c,E,b,T=load('metronome-1-intro')
    raw=[(3.90,0),(4.33,1),(4.93,2),(5.57,3),(6.13,0),(6.77,1),(7.37,2),(7.93,3),(8.53,0),(9.07,1),(9.63,2),(10.13,3),(10.60,0),(11.10,1),(11.60,2),(12.07,3),(12.53,0),(13.00,1),(13.47,2),(13.97,3),(14.47,4),(14.90,5),(15.40,0),(15.87,1),(16.37,2),(16.83,3),(17.33,0),(17.77,1),(18.27,2),(18.73,3),(19.20,0),(19.70,1),(20.17,2),(20.63,3),(21.10,0),(21.60,1),(22.07,2),(22.53,3),(23.00,0)]
    ts=[t for t,_ in raw]; g=fit(ts[1:8],.6); h=fit(ts[11:],60/126); ts=[g[0]-.6]+g+ts[8:11]+h
    print('   steps',np.round(np.diff(ts[:14]),3))
    acc=lambda t,i: 2 if i==0 or (i==2 and t>21.9) else 1
    beatmusic(b,[(t,i,acc(t,i)) for t,(_,i) in zip(ts,raw)]); put(b,0,pad(CH[0][1],ts[0]+.3,.06)); put(b,23.2,pad((57,60,64,69),T-23.2,.08)); finish('metronome-1-intro',b)
def met2():
    c,E,b,T=load('metronome-2-features')
    ts=fit([15.83,16.33,16.93,17.57,18.13,18.73,19.33],.6); bed(b,c[:3],15.5,.5)
    beatmusic(b,[(t,k%4,2 if k%4==0 else 1) for k,t in enumerate(ts)],('wood','mid')); put(b,19.9,pad((57,60,64,69),T-19.9,.08)); finish('metronome-2-features',b)
def met4():
    c,E,b,T=load('metronome-4-tips'); q=60/132
    raw=[33.03,33.37,33.83,34.27,34.77,35.23,35.63,36.13,36.57,37.03,37.50,37.93,38.40,38.90,39.30,39.83,40.27,40.70,41.17]
    ts=fit(raw,q); bed(b,c[:3],32.7,.5); beatmusic(b,[(t,k%4,2 if k%4==0 else 1) for k,t in enumerate(ts)]); bed(b[int(41.5*R):],[c[4]-41.5],T-41.5,.5); finish('metronome-4-tips',b)
def met3():
    c,E,b,T=load('metronome-3-watch')
    ts=fit([4.13,4.73,5.30,5.90,6.50,7.13,7.73,8.30,8.93],.6); put(b,0,pad(CH[0][1],4.4,.06))
    beatmusic(b,[(t,k%4,2 if k%4==0 else 1) for k,t in enumerate(ts)],clickfn=watchbeep); bed(b[int(9.6*R):],[x-9.6 for x in c[2:]],T-9.6,.5); finish('metronome-3-watch',b)
def pit1():
    c,E,b,T=load('pitcher-1-intro'); s=1.6
    up=[5,27,46,49,58,62,67,68,70,71]; dn=[67,56,36,32,20,9,8,0,-1,-3,-5]
    p=[(0,0)]+[(5.4+k*.1,v) for k,v in enumerate(up)]+[(6.4,72)]+[(7.2+k*.1,v) for k,v in enumerate(dn)]+[(8.3,-6),(12.37,0),(14.70,100),(15.67,200),(22.07,0),(24.53,200)]
    f=steps(p); y=song(28.6-s,lambda t:f(t+s)); put(b,s,y*.9); finish('pitcher-1-intro',b,fade=.3)
def pit2():
    c,E,b,T=load('pitcher-2-features'); bed(b,c[:6],24.0,.35,arp=False)
    put(b,4.2,pluck(69,1.8,.35,2)); put(b,10.0,pluck(71,1.8,.35,2)); put(b,13.35,pluck(69,1.2,.3,2.5)); put(b,13.95,pluck(71,1.8,.35,2))
    put(b,24.8,song(29.75-24.8,lambda t:199,speed=.8)*.9); finish('pitcher-2-features',b,fade=.3)
def pit3():
    c,E,b,T=load('pitcher-3-tips'); f=steps([(0,0),(7.3,-150)]); put(b,.3,song(T-.6,f)*.5); finish('pitcher-3-tips',b,lufs=-20,fade=2)
def img():
    for n in ('imgedt-1-intro','imgedt-2-adjust','imgedt-3-crop-draw','imgedt-4-albums','imgedt-5-tips'):
        c,E,b,T=load(n); bed(b,c+[E],T); finish(n,b,lufs=-20,fade=2)
for a in sys.argv[1:]: globals()[a]()
