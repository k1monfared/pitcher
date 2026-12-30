from watch import *
M='com.k1monfared.metronome'
def snap(n): subprocess.run(['import','-window','root',f'raw/{n}.png'])
def lab(): print([(q[0],q[1]) for q in nodes() if q[0]])
sh('cmd uimode night yes'); sh(f'am force-stop {M}'); app(M,3)
t(405,191,2); lab(); shot('raw/k0.png')
t(146,191,1); t(959,767,.6); t(959,767,.6)
t(722,2190,4); snap('k1'); shot('raw/k2.png')
t(540,2037,4); snap('k3'); shot('raw/k4.png'); t(540,2037,3); snap('k5')
