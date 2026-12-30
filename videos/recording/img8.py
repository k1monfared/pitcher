from ie import *
from pinch import pinch
sh('appops set com.imgedt.app MANAGE_MEDIA deny'); gal(); 
st=lambda: sh('appops get com.imgedt.app MANAGE_MEDIA').strip()
print('before',st()); assert 'allow' not in st()
gal(); r=Rec('imgedt-8-settings','ImgEdt',C); r.start()
r.cap('Pinch the gallery for bigger or smaller photos',.8); pinch((440,1000),(200,1000),(640,1000),(880,1000),20); time.sleep(.6); pinch((200,1000),(500,1000),(880,1000),(580,1000),20); pinch((200,1000),(500,1000),(880,1000),(580,1000),20); time.sleep(1); pinch((440,1000),(200,1000),(640,1000),(880,1000),20)
r.cap('Open Settings at the bottom',.8); t(810,2200,1.8)
r.cap('Tired of Android asking before every save? Turn that off once, here',.8); t(540,605,2.4); print('mm',[(q[0][:50],q[1]) for q in nodes() if q[0]][:12]); shot('raw/z_w0.png')
n=find('Allow'); 
if n: t(960,center(n)[1],1.8)
shot('raw/z_w1.png'); back(1.4); print('now',st())
r.cap('Export backup keeps your edit history and captions in one file'); t(540,776,2.4); print('ex',[(q[0][:50],q[1]) for q in nodes() if q[0]][:20]); shot('raw/z_w2.png'); n=find('EXPORT',True); t(*center(n),2.6); print('save',[(q[0][:40],q[1]) for q in nodes() if q[0]][-8:]); n=find('SAVE',True) or find('Save',True)
if n: t(*center(n),2.6)
shot('raw/z_w4.png'); print('after',bool(find('Import backup',True)))
r.cap('Moving to a new phone? Import backup puts them back',3.2)
r.cap('Replay the tour if you want to see the tools again'); t(540,1118,3); shot('raw/z_w3.png'); n=find('Next',True)
if n: t(*center(n),1.6)
n=find('Skip',True)
if n: t(*center(n),1)
r.cap('No account, no ads, no tracking. The app cannot go online',2.4); done(r)
