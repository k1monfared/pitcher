from rec import *
def L(n,mx=60): print('==',n,[(q[0][:70],q[1]) for q in nodes() if q[0]][:mx],flush=True); shot(f'raw/z_{n}.png')
sh('am force-stop com.android.documentsui'); sh(f'am force-stop {P}'); app(P,2.5); t(166,441,3)
for _ in range(5):
    n=find('Skip',True)
    if not n: break
    t(*center(n),1)
drag([(250,1282),(420,1282)],14,.7,1); drag([(560,1282),(760,1282)],14,.7,1); t(964,1811,1); print('repeat',[q[0] for q in nodes() if q[0].startswith('Rep') or 'oop' in q[0]])
t(964,1811,1); print('repeat',[q[0] for q in nodes() if q[0].startswith('Rep') or 'oop' in q[0]]); shot('raw/z_a0.png')
t(540,2190,1.8); L('a1')
n=find('rename',True); t(*center(n),1.5); L('a2')
