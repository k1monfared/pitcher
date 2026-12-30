from watch import *
M='com.k1monfared.metronome'
def snap(n): subprocess.run(['import','-window','root',f'raw/{n}.png'])
app(M,2.5)
click(322,14,1); snap('l0'); click(322,40,2.5); snap('l1')
sh(f'am force-stop {M}'); app(M,5)
print([(q[0],q[1]) for q in nodes() if q[0]]); shot('raw/l2.png')
