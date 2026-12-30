from rec import *
I='com.imgedt.app'
def st(n): print('==',n,[(q[0],q[1],q[3][:5]) for q in nodes() if q[0]]); shot(f'raw/{n}.png')
def gal(): sh(f'am force-stop {I}'); app(I,2.5); go('All photos')
gal(); drag([(178,1036),(539,1036),(900,1036)],8,.8,1); st('y3'); go('Move',True,1.5); st('y4')
if find('New album',False): go('New album',False,1.2); st('y5')
gal(); t(178,1397,2); go('More'); go('Metadata',w=1.5); st('y6')
gal(); t(539,1036,2); go('More'); print([(q[0]) for q in nodes() if q[0]]); go('Copy edits',w=1.2); st('y7')
