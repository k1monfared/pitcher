from watch import *
def s(n): subprocess.run(['import','-window','root','-crop','700x700+6+123',f'raw/{n}.png'])
mv(32,480); time.sleep(.2); xtest.fake_input(D,X.ButtonPress,1); D.sync(); time.sleep(1.3); xtest.fake_input(D,X.ButtonRelease,1); D.sync(); time.sleep(1.2); s('w0')
for _ in range(5): wdrag(360,600,360,400,500,1)
s('w1'); click(330,595,1.5); s("w2"); click(650,638,1.4); s('w3')
subprocess.run('convert raw/w[0-3].png -resize 400x +append raw/w.png',shell=True)
