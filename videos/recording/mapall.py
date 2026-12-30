from rec import *
def L(n,mx=60): print('==',n,[(q[0][:46],q[1],q[3][:4]) for q in nodes() if q[0]][:mx]); shot(f'raw/z_{n}.png')
M='com.k1monfared.metronome'
sh(f'am force-stop {M}'); app(M,2.5); t(945,191,1.5); L('mset1'); swipe(540,1700,540,500,500,1.2); L('mset2'); swipe(540,1700,540,500,500,1.2); L('mset3')
P='com.k1.pitcher'; sh('pm list packages | grep -E "pitcher|imgedt"'); print(sh('ls /sdcard/Music /sdcard/Download'))
preset(); t(1000,213,2); L('pset1'); swipe(540,1800,540,600,500,1.2); L('pset2')
