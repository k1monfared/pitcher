from rec import *
I='com.imgedt.app'; X=(178,539,900); Y=(314,675,1036,1397,1758)
def L(n,mx=45): print('==',n,[(q[0][:34],q[1]) for q in nodes() if q[0]][:mx],flush=True); shot(f'raw/z_{n}.png')
def sk():
    for _ in range(6):
        n=find('Skip',True) or find('NOT NOW',True) or find('Not now',True)
        if not n: return
        t(*center(n),1)
sh('am force-stop com.k1.pitcher'); sh(f'am force-stop {I}'); app(I,3); sk(); go('All photos'); sk(); L('i0',12)
drag([(X[0],Y[2]),(X[1],Y[2]),(X[2],Y[2])],12,.8,1.4); L('i1'); t(503,2200,2.5); sk(); L('i2'); sh('input keyevent 4'); time.sleep(1)
sh(f'am force-stop {I}'); app(I,2.5); go('All photos'); t(X[2],Y[1],2); sk(); t(540,2175,2); sk(); L('i3'); t(802,2210,1.5); L('i4'); sh('input keyevent 4'); time.sleep(.8); t(540,2210,1.5); L('i5')
