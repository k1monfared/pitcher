from watch import *
def snap(n): subprocess.run(['import','-window','root','-crop','713x400+0+0',f'raw/{n}.png'])
click(120,105,.8); snap('l0'); mv(340,105); time.sleep(.3); click(350,105,.8); snap('l1')
