from rec import *
I='com.imgedt.app'
def st(n): print('==',n,[(q[0],q[1]) for q in nodes() if q[0]]); shot(f'raw/{n}.png')
def gal(): sh(f'am force-stop {I}'); app(I,2.5); go('All photos')
gal(); t(539,1036,2); go('Adjust'); go('Blur',w=1.2); st('y1')
if find('Radial'): go('Radial',False,1.2); st('y1b')
go('Curves',w=1.2); st('y2')
gal(); swipe(178,1036,178,1036,900,1); st('y3'); t(539,1036,.8); n=find('Move'); go('Move',False,1.5); st('y4')
if find('New album',False): go('New album',False,1.2); st('y5')
gal(); t(178,1397,2); go('More'); go('Metadata',w=1.5); st('y6')
