from rec import *
def L(n,mx=60): print('==',n,[(q[0][:44],q[1],q[3][:4]) for q in nodes() if q[0]][:mx],flush=True); shot(f'raw/z_{n}.png')
def tapn(s,exact=True,w=1.5):
    n=find(s,exact)
    if n: t(*center(n),w)
    return bool(n)
for k,f in enumerate(('Evening Study','Blue Lantern')):
    if not find(f,False):
        if not find('Show roots',True): print('import',tapn('Import',w=2.2))
        tapn('Show roots'); 
        if k==0: L('f0',20)
        ns=[q for q in nodes() if q[0].startswith('Audio') and q[1][1]>300 or q[0].startswith('Music')]
        print('roots',[(q[0],q[1]) for q in ns])
        if ns: t(*center(ns[0]),1.8)
    for step in ('Unknown artist','<unknown>','Unknown','Music'):
        if find(f,False): break
        if tapn(step,False,1.6): print('opened',step)
    if not find(f,False): L('f1',25); break
    print('pick',f,tapn(f,False,4))
    for _ in range(6):
        if not tapn('Skip',True,1.2): break
    L(f'g{k}',45)
    if k==0: sh('input keyevent 4'); time.sleep(1.2); L('lib',25)
