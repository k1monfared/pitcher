from watch import *
def snap(n): subprocess.run(['import','-window','root','-crop','713x600+0+0',f'raw/{n}.png'])
print([q[0] for q in nodes() if q[0] and len(q[0])>25]); print(subprocess.run(ADB+['shell','logcat -d -t 4000 | grep -iE "ciq|garmin|connectiq|monkey" | tail -25'],capture_output=True,text=True).stdout[:3500])
click(69,14,1); snap('l0'); 
k=lambda key:(xtest.fake_input(D,X.KeyPress,D.keysym_to_keycode(key)),xtest.fake_input(D,X.KeyRelease,D.keysym_to_keycode(key)),D.sync())
