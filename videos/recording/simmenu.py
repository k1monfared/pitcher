import subprocess,sys
from watch import *
def snap(n): subprocess.run(['import','-window','root',f'raw/{n}.png'])
click(355,538,.8); click(69,14,1); snap('m1')
