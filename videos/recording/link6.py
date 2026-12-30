from watch import *
def snap(n): subprocess.run(['import','-window','root','-crop','713x960+0+0',f'raw/{n}.png'])
def msg(): print([q[0] for q in nodes() if q[0]][-14:])
mv(640,159); time.sleep(.3); click(660,159,2); snap('k1')
t(722,2190,1); msg(); time.sleep(3); snap('k3'); msg(); shot('raw/k2.png')
t(540,2037,4); snap('k5'); shot('raw/k4.png'); t(540,2037,2)
print(subprocess.run(ADB+['shell','logcat -d -t 3000 | grep -E "metronome|IQ" | tail -15'],capture_output=True,text=True).stdout[:2500])
