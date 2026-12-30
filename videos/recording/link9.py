from watch import *
M='com.k1monfared.metronome'
def snap(n): subprocess.run(['import','-window','root','-crop','713x960+0+0',f'raw/{n}.png'])
sh('cmd uimode night yes'); sh(f'am force-stop {M}'); sh(f'am force-stop {M}.garmin'); app(M,3)
snap('k1'); t(722,2190,2); snap('k3'); shot('raw/k2.png'); t(540,2037,3); snap('k5'); shot('raw/k4.png'); t(540,2037,1)
