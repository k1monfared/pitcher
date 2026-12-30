from watch import *
M='com.k1monfared.metronome'
def snap(n): subprocess.run(['import','-window','root','-crop','713x960+0+0',f'raw/{n}.png'])
sh('logcat -c'); sh(f'am force-stop {M}'); app(M,3.5)
t(959,767,.5); t(722,2190,3); snap('k1'); t(540,2037,3); snap('k3'); shot('raw/k2.png'); t(540,2037,2); snap('k5'); shot('raw/k4.png')
print(sh('logcat -d -s WLINK')[:3000])
