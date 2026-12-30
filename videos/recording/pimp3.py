from rec import *
def L(n,mx=60): print('==',n,[(q[0][:44],q[1],q[3][:4]) for q in nodes() if q[0]][:mx],flush=True); shot(f'raw/z_{n}.png')
def tapn(s,exact=True,w=1.5):
    n=find(s,exact)
    if n: t(*center(n),w)
    return bool(n)
def tour():
    for _ in range(6):
        if not tapn('Skip',True,1.0): break
tapn('Library',w=1.5)
for k,f in ((1,'Blue Lantern'),):
    if not find(f,False):
        if not find('Show roots',True): print('import',tapn('Import',w=2))
        if not find(f,False):
            if not find('Open from',True): tapn('Show roots')
            print('storage',tapn('Android SDK built',False,1.8)); print('music',tapn('Music',True,1.8))
    if not find(f,False): L('f1',30); break
    print('pick',f,tapn(f,False,4)); tour(); L(f'g{k}',45)
    if k==0: sh('input keyevent 4'); time.sleep(1.2); L('lib',25)
t(1000,213,2); L('s1',60); swipe(540,1900,540,500,500,1.2); L('s2',60); swipe(540,1900,540,400,500,1.2); L('s3',60)
