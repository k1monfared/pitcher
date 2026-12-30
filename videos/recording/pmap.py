from rec import *
def L(n,mx=60): print('==',n,[(q[0][:44],q[1],q[3][:4]) for q in nodes() if q[0]][:mx],flush=True); shot(f'raw/z_{n}.png')
def skip():
    for _ in range(6):
        n=find('Skip',True)
        if not n: return
        t(*center(n),1.2)
sh(f'am force-stop {P}'); app(P,3); L('d0'); skip(); L('d1')
