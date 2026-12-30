from rec import *
from pit2 import clean
clean()
r=Rec('pitcher-3-tips','pitcher','#8ab4ff'); r.start()
r.cap('Tip 1: tap the number to type an exact value',1); t(540,690,1.2); t(540,1170,.8); sh('input keyevent 123; input keyevent 67; input keyevent 67; input keyevent 67'); typ('-150',1.2); 
n=find('Set',True); t(*center(n),1.8)
r.cap('Tip 2: tap the wave to jump, and bookmark a spot to come back to'); t(620,1540,1.2); t(156,1161,1.8)
r.cap('Tip 3: keep a pitch, then hold it for more options'); go('tap to keep',False,1.8); hold('-150c',True,900,2)
r.cap('You can rename it, share it or save it as a file'); time.sleep(.8); go('save file',True,2.2)
r.cap('Pick WAV, MP3, M4A or Opus, and save at your practice speed if you like',3)
sh('input keyevent 4'); time.sleep(1)
r.cap('Tip 4: share a whole song with its pitches, loops and bookmarks'); t(131,213,1.6); go('More',True,2.4)
r.stop(1.2); compose(r.name,'k1monfared.com/pitcher'); sheet(r.name)
sh('input keyevent 4')
