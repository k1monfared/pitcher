from watch import *
M='com.k1monfared.metronome'
def snap(n): subprocess.run(['import','-window','root','-crop','713x960+0+0',f'raw/{n}.png'])
sh('logcat -c')
click(355,523,.8); sh(f'am force-stop {M}'); sh('am force-stop com.k1monfared.metronome.garmin'); app(M,2.5)
click(322,14,.8); click(330,40,3); snap('k1')
t(722,2190,3); snap('k3'); shot('raw/k2.png'); t(540,2037,3); snap('k5'); shot('raw/k4.png')
print(sh('logcat -d -s WLINK')[:3000])
