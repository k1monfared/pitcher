from rec import *
I='com.imgedt.app'; X=(178,539,900); Y=(314,675,1036,1397,1758)
def L(n,mx=60): print('==',n,[(q[0][:30],q[1]) for q in nodes() if q[0] and q[0]!='Color' and q[0]!='Photo'][:mx],flush=True); shot(f'raw/z_{n}.png')
def bk(w=.9): sh('input keyevent 4'); time.sleep(w)
def sk():
    n=find('Skip',True)
    if n: t(*center(n),1)
w=sys.argv[1]
sh(f'am force-stop {I}'); app(I,2.5); go('All photos')
if w=='a':
    t(X[2],Y[1],2); t(540,2175,1.6); t(802,2210,1.2); typ('First snow',.6); n=find('DONE',True); t(*center(n),1.5); L('j0'); t(540,2210,1.5); L('j1'); bk(); t(1004,2084,1.2); L('j2')
else:
    t(X[0],Y[0],2); sk(); t(372,2175,1.8); sk(); n=find('Corners'); print(n); t(*(center(n) if n else (727,1838)),1.6); L('j3')
    bk(); bk(); sh(f'am force-stop {I}'); app(I,2.2); t(810,2200,1.8); L('j4'); swipe(540,1800,540,500,500,1); L('j5')
