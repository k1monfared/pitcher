from rec import *
preset()
r=Rec('pitcher-1-intro','pitcher','#8ab4ff'); r.start()
r.cap('pitcher changes the key of any song and keeps the tempo',1); t(344,1811,3)
r.cap('Slide up or down to change the pitch while the song plays'); swipe(900,900,900,560,420,1.4); swipe(900,560,900,900,420,1.4)
r.cap('Tap "original" to go back to where you started'); time.sleep(.4); 
k=find('original',True); x,y=center(k) if k else (183,2016); t(x,y,1.6)
r.cap('Or go by exact steps: +100 is one semitone, so this is a whole step up'); t(688,355,1); t(688,355,1.8)
r.cap('The dashed pill holds your new pitch. Tap it to keep it'); time.sleep(.8); t(477,2016,2.4)
r.cap('Then switch between the original and your version'); t(183,2016,2.4); t(477,2016,2.4)
r.stop(1.5); shot('raw/pitcher-1-shot.png'); compose(r.name,'k1monfared.com/pitcher'); sheet(r.name)
