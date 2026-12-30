from watch import *
def snap(n): subprocess.run(['import','-window','root','-crop','713x960+0+0',f'raw/{n}.png'])
mv(120,105); time.sleep(.8); snap('l0')
