from rec import *
app('com.k1.pitcher'); time.sleep(.5)
def stopplay():
    if find('Pause',True): tap('Pause',True)
stopplay()
n=find('+20c',True)
if n:
    x,y=(n[1][0]+n[1][2])//2,(n[1][1]+n[1][3])//2; swipe(x,y,x,y,900,1.2); dump(); tap('Remove') or tap('Delete')
tap('original',True); 
sh('input tap 971 1161') if False else None
swipe(200,1450,60,1450,200,.5)
t(105,1812,.4);t(105,1812,.4);t(105,1812,.4);t(105,1812,.4);t(105,1812,.4);t(105,1812,.4)
sh('input tap 540 690; input tap 540 690'); time.sleep(1); t(971,1161,.8)
shot('raw/pre.png')
r=Rec('pitcher-1-intro','pitcher','#8ab4ff'); r.start()
r.cap('pitcher changes the key of any song and keeps the tempo',1); t(344,1811,3)
r.cap('Slide up or down to change the pitch while the song plays'); swipe(900,900,900,560,420,1.6); swipe(900,560,900,900,420,1.6); swipe(900,560,900,900,500,1.4)
r.cap('Double-tap the number to go back to the original pitch'); sh('input tap 540 690; input tap 540 690'); time.sleep(1.8)
r.cap('Each +100 is one semitone. Two taps is a whole step up'); t(688,355,1); t(688,355,1.8)
r.cap('The dashed pill holds your new pitch. Tap it to keep it'); time.sleep(.8); t(477,2016,2.4)
r.cap('Then switch between the original and your version'); t(183,2016,2.4); t(477,2016,2.4)
r.stop(1.5); shot('raw/p1end.png'); compose(r.name,'k1monfared.com/pitcher'); stopplay()
print('--tuner'); tap('tuner',True); tap('detect at playhead',True,wait=3); dump()
sh('input keyevent 4'); time.sleep(1)
print('--pill again'); tap('+200c',True,wait=1.5) ; dump(); shot('raw/save.png'); sh('input keyevent 4'); time.sleep(1)
print('--hold'); n=find('+200c',True); x,y=(n[1][0]+n[1][2])//2,(n[1][1]+n[1][3])//2; swipe(x,y,x,y,900,1.2); dump(); shot('raw/hold.png')
