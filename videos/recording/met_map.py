from rec import *
M='com.k1monfared.metronome'
def st(n): print('==',n,[(q[0],q[1]) for q in nodes() if q[0]]); shot(f'raw/{n}.png')
sh(f'am force-stop {M}'); app(M,2.5); wait('Tempo')
go('Circles',w=1); t(540,2037,2); st('g1'); swipe(540,1700,540,900,500,1); st('g2'); 
n=find('Stop') or find('Play Phone'); print(n); t(540,2037,1); swipe(540,900,540,1800,300,1)
go('Save preset',w=1.5); st('g3')
