from rec import *
preset(); drag([(420,1282),(720,1282)],20,.7); shot('raw/b1.png'); go('loops & bookmarks'); print([q[0] for q in nodes() if q[0]]); sh('input keyevent 4'); time.sleep(.8)
drag([(768,1820),(768,1950)],14,.6); print('speed',[q[0] for q in nodes() if q[0].endswith('x')]); shot('raw/b2.png')
go('tuner'); go('detect at playhead',w=2.5); 
e=[n for n in nodes() if n[3]=='EditText'][1]; t(*center(e),1.2); typ('B4'); shot('raw/b3.png'); print([(q[0],q[1]) for q in nodes() if q[0]]); 
sh('input keyevent 4'); time.sleep(1); print('after back',[q[0] for q in nodes() if q[0]][:12]); shot('raw/b4.png')
