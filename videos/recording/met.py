from rec import *
M='com.k1monfared.metronome'; C='#b8c4ff'; U='k1monfared.com/metronome'
def fresh():
    sh(f'am force-stop {M}'); sh(f'pm clear {M}'); sh(f'pm grant {M} android.permission.POST_NOTIFICATIONS'); app(M,3); wait('Tempo'); sh('cmd statusbar collapse')
def done(r): r.stop(1.2); compose(r.name,U); sheet(r.name)
def v1():
    fresh(); r=Rec('metronome-1-intro','Metronome',C); r.start()
    r.cap('Metronome: a full metronome for Android, free and with no ads',1.6); t(542,1529,1)
    r.cap('Press play. The beat keeps going while you use other apps'); t(540,2037,4)
    r.cap('Set any tempo from 2 to 500 BPM'); t(959,767,.7); t(959,767,.7); t(792,767,.7); t(624,767,1.6)
    r.cap('Choose 1 to 16 beats in a bar'); t(962,1030,.9); t(962,1030,1.8); t(118,1030,1); t(118,1030,1.6)
    r.cap('Tap a beat to make it accented, normal or silent'); t(598,1168,1.2); t(598,1168,2.4)
    r.cap('One tap stops it'); t(540,2037,1.5); done(r)
def v2():
    fresh(); r=Rec('metronome-2-features','Metronome',C); r.start()
    r.cap('Feel the beat your way: sound, vibration, circles, screen or light',1.6); t(542,1529,1.2); t(343,1529,1.8)
    r.cap('Each one shows its own options when you switch it on'); swipe(540,1700,540,1000,600,1.8)
    r.cap('Pick different sounds for the accent and the normal beat'); t(912,1390,1.8); t(840,1296,1.4); t(900,1510,2)
    shot('raw/snd.png'); sh('input keyevent 4'); time.sleep(.8)
    r.cap('Then play, and keep your eyes on the music'); t(540,2037,4); t(540,2037,.5)
    done(r)
def v4():
    fresh(); r=Rec('metronome-4-tips','Metronome',C); r.start()
    r.cap('Tip 1: tap the number to type an exact tempo',1); t(480,447,1.2); shot('raw/tp.png'); print([(q[0],q[1],q[3]) for q in nodes() if q[0]][:12]); 
    e=[n for n in nodes() if n[3]=='EditText']
    if e: t(*center(e[0]),.6); sh('input keyevent 123; '+'input keyevent 67;'*4); typ('132',1)
    for b in ('Set','OK','Done','Save'):
        if e and find(b,True): go(b); break
    r.cap('Tip 2: save your settings as a preset'); go('Save preset',True,1.4)
    e=[n for n in nodes() if n[3]=='EditText']; t(*center(e[0]),.6); sh('input keyevent 123; '+'input keyevent 67;'*16); typ('Warm up',.8); go('Save',True,1.5)
    r.cap('Your presets are one tap away, and you can export or share them'); t(540,191,2.5); print([(q[0],q[1]) for q in nodes() if q[0]]); shot('raw/pr.png'); t(180,191,1.2)
    r.cap('Tip 3: playing along to a song? Nudge the clicks until they fall on its beat'); t(540,2037,1.2); swipe(540,1700,540,700,600,1.2)
    t(918,1853,1.2); t(918,1853,1.8)
    t(540,2037,.8)
    r.cap('Tip 4: keep the screen on while you play, in Settings'); t(900,191,1.4); swipe(540,1500,540,900,500,2); print([(q[0],q[1]) for q in nodes() if q[0]]); done(r)
import sys
for a in sys.argv[1:]: globals()[a]()
