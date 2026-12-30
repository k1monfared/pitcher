from rec import *
I='com.imgedt.app'
def st(n): print('==',n,[(q[0],q[1]) for q in nodes() if q[0]]); shot(f'raw/{n}.png')
sh(f'am force-stop {I}'); app(I,3); go('All photos'); t(900,1040,2.5); st('x1')
if find('Skip',True): go('Skip')
go('Adjust',w=1.5); st('x2')
if find('Skip',True): go('Skip'); st('x2b')
sh('input keyevent 4'); time.sleep(1.2); go('Crop and rotate',w=2); st('x3')
if find('Skip',True): go('Skip'); st('x3b')
sh('input keyevent 4'); time.sleep(1.2); go('Draw',w=2); st('x4')
if find('Skip',True): go('Skip'); st('x4b')
sh('input keyevent 4'); time.sleep(1.2); go('More',w=1.2); st('x5')
