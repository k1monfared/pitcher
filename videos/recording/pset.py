from rec import *
def L(n,mx=60): print('==',n,[(q[0][:70],q[1]) for q in nodes() if q[0]][:mx],flush=True); shot(f'raw/z_{n}.png')
sh('am force-stop com.android.documentsui'); sh(f'am force-stop {P}'); app(P,2.5); t(166,441,3)
for _ in range(5):
    n=find('Skip',True)
    if not n: break
    t(*center(n),1)
t(131,1161,.8); t(540,2190,2); L('s1'); sh('input keyevent 4'); time.sleep(1)
t(983,212,2); L('s2'); swipe(540,1900,540,600,500,1); L('s3'); swipe(540,1900,540,400,500,1); L('s4')
