from rec import *
def L(n,mx=60): print('==',n,[(q[0][:38],q[1],q[3][:4]) for q in nodes() if q[0]][:mx],flush=True); shot(f'raw/z_{n}.png')
def skip():
    for _ in range(6):
        n=find('Skip',True) or find('Not now',True) or find('NOT NOW',True)
        if not n: return
        t(*center(n),1.2)
for f in ('Blue Lantern','Evening Study'): subprocess.run(ADB+['push',f'raw/{f}.mp3','/sdcard/Music/'],capture_output=True)
sh('content call --uri content://media --method scan_volume --arg external_primary'); time.sleep(2)
sh(f'am force-stop {P}'); app(P,3); skip()
for k,f in enumerate(('Evening Study','Blue Lantern')):
    n=find('Import',True) or find('Library',True); t(*center(n),2)
    if not find('Audio',True): n=find('Import',True); t(*center(n),2)
    n=find('Audio',True)
    if n: t(*center(n),1.8)
    if k==0: L('c1',20)
    n=find(f,False)
    if not n: print('no file'); break
    t(*center(n),4); L(f'c2{k}',30); skip()
    if k==0 and not find('Import',True) and find('Library',True): go('Library')
L('c3')
n=find('Library',True); L('c4')
n=[q for q in nodes() if q[1][0]>940 and q[1][1]<300]; print('gear',n); t(1000,213,2); L('c5'); swipe(540,1800,540,500,500,1.2); L('c6'); sh('input keyevent 4')
I='com.imgedt.app'; sh(f'am force-stop {I}'); app(I,3); skip(); go('All photos'); t(539,675,2.5); skip(); sh('input keyevent 4'); time.sleep(1); drag([(178,1036),(539,1036),(900,1036)],8,.8,1); t(503,2200,2.5); L('j1'); skip(); L('j2')
