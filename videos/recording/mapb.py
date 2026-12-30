from rec import *
def L(n,mx=70): print('==',n,[(q[0][:40],q[1],q[3][:4]) for q in nodes() if q[0]][:mx],flush=True); shot(f'raw/z_{n}.png')
for f in ('Blue Lantern','Evening Study'):
    subprocess.run(ADB+['push',f'raw/{f}.mp3','/sdcard/Music/'],capture_output=True)
sh('am broadcast -a android.intent.action.MEDIA_SCANNER_SCAN_FILE -d file:///sdcard/Music'); 
sh(f'am force-stop {P}'); app(P,3); L('p0'); 
n=find('Open Library',True) or find('Library',True)
if n: t(*center(n),1.5)
L('p1'); n=find('Import',True)
if n: t(*center(n),2.5); L('p2')
I='com.imgedt.app'; sh(f'am force-stop {I}'); app(I,3); L('i0',30)
