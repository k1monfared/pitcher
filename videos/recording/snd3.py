from snd2 import *
def m6():
    # least-squares starts from the ring times: phone 1,4,6 lit; watch every eighth
    q=60/210; tw=np.mean([t-k*q for k,t in enumerate((43.20,43.50,43.77,44.03,44.37,44.63,44.90,45.20,45.50,45.80,46.07,46.37,46.63,46.90,47.20))])
    tp=np.mean([t-k*q for t,k in ((22.57,0),(23.37,3),(23.97,5),(24.53,7),(25.40,10),(25.97,12),(26.53,14),(27.37,17),(27.97,19),(28.53,21))]); print('phone',tp,'watch',tw)
    k0=int(sys.argv[2]) if len(sys.argv)>2 else 0
    seven(tp-7*q,tw,64,32)
def m10():
    c,E,b,T=load('metronome-10-land-on-the-beat'); ev=json.load(open('raw/metronome-10-land-on-the-beat.json'))['ev']
    p=60/110; w0=2.865; wat=grid(w0,p,40); minus=[t for k,t in ev if k=='-20']
    put(b,0,pad(CH[0][1],w0+.3,.05))
    for k,(t,i,st) in enumerate(wat):
        put(b,t,watchbeep(st==2)*.8); u=t+.1-.02*sum(1 for x in minus if x<t); put(b,u,phone(st==2))
        if i==0: put(b,t,bass(CH[k//4%4][0],1.6,.12))
    put(b,24.7,pad(CH[0][1],10.6,.06))
    q=60/92; g0=35.495; plus=[t for k,t in ev if k=='+20']; n=31; song0=g0+.08
    beatmusic(b,[(song0+k*q,k%4,0) for k in range(n)],music=1.5)          # the "song playing nearby"
    for k in range(n):
        t=g0+k*q+.02*sum(1 for x in plus if x<g0+k*q); put(b,t,phone(k%4==0))
    put(b,song0+n*q,pad((57,60,64,69),max(1,T-song0-n*q),.08)); finish('metronome-10-land-on-the-beat',b)
def m9():
    c,E,b,T=load('metronome-9-watch-settings'); g=36.56; bed(b,c[:6]+[c[6]],g-.3,.5); beatmusic(b,grid(g,60/110,11),clickfn=watchbeep); put(b,g+11*60/110,pad((57,60,64,69),T-g-6,.08)); finish('metronome-9-watch-settings',b)
if __name__=='__main__': globals()[sys.argv[1]]()
