"""pitcher's feature clips. python3 clips/pitcher.py shift snap ..."""
import sys; sys.path.insert(0,'clips')
from film import *
P='com.k1.pitcher'; APP='pitcher for Android 2.6.6'
PLAY=(344,1811); NUM=(540,690); REP=(964,1811); SPD=(768,1811); SNAP=(971,1161); MARK=(156,1161); LANE=1282; PINS=1366; WAVE=1540; ORIG=(183,2016)
UP100,UP10,UP1=(688,355),(520,355),(372,355); DN1,DN10,DN100=(380,1034),(520,1034),(680,1034)
def T(x,w=.8):
    p=x if isinstance(x,tuple) else None
    if not p:
        n=find(x,True)
        if not n: return False
        p=((n[1][0]+n[1][2])//2,(n[1][1]+n[1][3])//2)
    sh(f'input tap {p[0]} {p[1]}'); time.sleep(w); return True
def back(w=.9): sh('input keyevent 4'); time.sleep(w)
def names(): return [q[0] for q in nodes() if q[0]]
def reset(song='Blue Lantern'):
    """no loops, bookmarks or kept pitches; pitch 0, speed 1x, repeat and snap off, stopped at 0:00"""
    sh('am force-stop com.android.documentsui'); sh(f'am force-stop {P}'); sh(f'monkey -p {P} -c android.intent.category.LAUNCHER 1'); time.sleep(2.5)
    if not find('tuner',True) and not find('Import',True): sh(f'monkey -p {P} -c android.intent.category.LAUNCHER 1'); time.sleep(3)
    if not find('tuner',True): T(song,3)
    if not find(song,True): T('Library',1.2); T(song,3)
    T('loops & bookmarks',1.4)
    while T('delete',.6): pass
    back()
    for _ in range(6):
        k=[q for q in nodes() if q[1][1]>1940 and q[1][3]<2110 and (q[0].endswith('c') and q[0]!='+0c' and q[0][0] in '+-')]
        if not k: break
        x=(k[0][1][0]+k[0][1][2])//2; sh(f'input swipe {x} 2016 {x} 2016 900'); time.sleep(1); T('remove')
        if find('tap to keep',True): T(ORIG)
    T(ORIG); T(SPD)
    for _ in range(3):
        if find('Repeat off',True): break
        T(REP,.6)
    sh('input swipe 330 1600 42 1600 250'); time.sleep(.6); print('reset',names())
def relaunch(song='Blue Lantern'):
    sh('input keyevent 3; am force-stop com.android.documentsui'); sh(f'am force-stop {P}'); time.sleep(1); sh(f'monkey -p {P} -c android.intent.category.LAUNCHER 1'); time.sleep(4)
    if not find('tuner',True): print('on',names()[:8]); T(song,3)
def kept(*cents):
    for c in cents:
        T(ORIG); 
        for _ in range(abs(c)//100): T(UP100 if c>0 else DN100,.35)
        time.sleep(.4); T('tap to keep',1.2)
def loop(a,b): sh('; '.join([f'input motionevent DOWN {a} {LANE}','sleep .1']+[f'input motionevent MOVE {int(a+(b-a)*i/20)} {LANE}; sleep .02' for i in range(1,21)]+[f'input motionevent UP {b} {LANE}'])); time.sleep(.7)
def clear(c):
    """empty the text field that has the focus: cursor to its end with a tap, then delete"""
    f=[q for q in nodes() if q[3]=='EditText'][0][1]; x,y=f[2]-40,(f[1]+f[3])//2
    t=time.time(); sh(f'input tap {x} {y}'); c.log(t-c.t0,x,y,'tap the text field',None,False); time.sleep(.5)
    sh('input keyevent '+'67 '*30); c.last=time.time(); time.sleep(.3)
    left=[q for q in nodes() if q[3]=='EditText'][0]; print('field now',left[0:1])

def shift():
    reset(); c=Clip('pitcher-shift',APP,'Changing the pitch of a song while it plays: sliding, flicking, the step buttons and typing an exact number.'); c.start()
    c.tap(PLAY,'tap play','the song starts, at +0 cents')
    c.drag([(800,900),(800,660)],'slide up','a finger slides up and the pitch rises',steps=26,holdlast=.4)
    c.drag([(800,660),(800,900)],'slide down','it slides down and the pitch falls',steps=26,holdlast=.4)
    c.swipe((800,900),(800,680),'flick up','a quick flick: the number keeps going for a moment after the finger lifts',ms=110)
    c.tap(DN100,'tap -100','the step buttons: down 100 cents, one semitone',gap=4)
    c.tap(UP10,'tap +10','up 10 cents'); c.tap(UP1,'tap +1','up 1 cent')
    c.tap(NUM,'tap the number','the number is tapped and a box opens for an exact value'); time.sleep(1.2); clear(c); c.type('-150','-150 is typed',gap=.4)
    c.tap('Set','tap Set','the song moves to exactly -150 cents')
    c.double(NUM,'double-tap the number','a double tap on the number takes it back to +0',gap=2)
    c.stop()
def snap():
    reset(); c=Clip('pitcher-snap',APP,'Snap: the pitch moves in 20 cent steps and settles on whole semitones, with the interval named above the number.'); c.start()
    c.tap(PLAY,'tap play','the song starts, with snap off')
    c.drag([(800,900),(800,760)],'slide up with snap off','without snap the pitch moves one cent at a time',steps=20,holdlast=.4)
    c.tap(SNAP,'tap snap on','snap is turned on and the number jumps to the nearest step')
    c.drag([(880,960),(880,400)],'slide up with snap on','the number climbs in 20 cent steps and catches on whole semitones; the interval is named above it',steps=11,holdlast=.5)
    c.drag([(880,960),(880,400)],'slide up again','another slide, further up',steps=11,holdlast=.5)
    c.drag([(880,520),(880,1000)],'slide down with snap on','the same going down',steps=11,holdlast=.5)
    c.tap(SNAP,'tap snap off','snap is turned off')
    c.drag([(800,900),(800,820)],'slide up with snap off again','the pitch moves freely again',steps=20,holdlast=.4)
    c.stop()
def keep():
    reset(); c=Clip('pitcher-keep',APP,'Keeping pitches: save the ones you like as pills, switch between them and the original, rename one and remove one.'); c.start()
    c.tap(UP100,'tap +100','the pitch goes up a semitone'); c.tap(UP100,'tap +100 again','and another: +200 cents, with a dashed "tap to keep" pill',gap=1.1)
    c.tap('tap to keep','tap the dashed pill','the pill turns solid: +200c is kept')
    c.tap(DN100,'tap -100','a different pitch: +100, ...'); 
    for k in range(3): c.tap(DN100,'tap -100 again','... down to -200' if k==2 else None,gap=.5)
    c.tap('tap to keep','tap the dashed pill','-200c is kept too')
    c.tap('original','tap original','back to the original pitch'); c.tap('+200c','tap +200c','to +200'); c.tap('-200c','tap -200c','and to -200, one tap each')
    c.hold('+200c','hold +200c','holding a pill opens its menu',ms=1000)
    c.tap('rename','tap rename','rename is chosen'); c.tap('Name','tap the name field',None); c.type('Singer','a name is typed: Singer',gap=.7)
    c.tap('Save','tap Save','the pill now reads Singer, +200c')
    c.hold('-200c','hold -200c','the other pill is held',ms=1000); c.tap('remove','tap remove','and removed')
    c.stop()
def loops():
    reset(); c=Clip('pitcher-loops',APP,'Loops: drag above the wave to mark parts of a song, adjust an edge, and repeat all of them or just one.'); c.start()
    c.drag([(250,LANE),(340,LANE)],'drag above the wave','a finger drags along the lane above the wave and makes a loop',steps=22,dt=.02)
    c.drag([(340,LANE),(365,LANE)],'drag the edge of the loop','its right edge is dragged to make it longer',steps=16,dt=.02)
    c.drag([(600,LANE),(690,LANE)],'drag above the wave again','a second loop',steps=22,dt=.02)
    c.tap((305,LANE),'tap the first loop','a tap selects the first loop, which gets a white outline')
    c.tap(REP,'tap the repeat button','repeat is set to all loops')
    c.tap((252,WAVE),'tap the wave','the playhead jumps to the first loop')
    c.tap(PLAY,'tap play','the two loops play in turn, first one, then the other, and round again')
    c.tap(REP,'tap the repeat button again','repeat is set to one loop, and it plays over and over',gap=12)
    c.tap(PLAY,'tap pause','paused',gap=8)
    c.tap(REP,'tap the repeat button a third time','repeat is off')
    c.stop()
def bookmarks():
    reset(); loop(640,740); T((330,WAVE)); c=Clip('pitcher-bookmarks',APP,'Bookmarks: mark a spot, name it, jump back to it and move it. Then the "loops & bookmarks" list.'); c.start()
    c.tap(MARK,'tap bookmark','a gold pin appears at the playhead')
    c.hold((330,PINS),'hold the pin','holding the pin opens its menu',ms=900)
    c.tap('Rename','tap rename','rename is chosen')
    c.tap('Name','tap the name field',None); c.type('Solo','a name is typed: Solo',gap=.7); c.tap('Save','tap Save','the bookmark is named')
    c.tap((860,WAVE),'tap the wave','the playhead jumps somewhere else')
    c.tap((330,PINS),'tap the pin','a tap on the pin brings it back')
    c.drag([(330,PINS),(440,PINS)],'hold and drag the pin','the pin is held, then dragged to a new spot',steps=22,holdfirst=.7)
    c.tap('loops & bookmarks','tap loops & bookmarks','the list of loops and bookmarks opens')
    sw=[q for q in nodes() if q[1][0]>690 and q[1][2]<900 and q[1][3]-q[1][1]>50 and not q[0]]; y=(sw[-1][1][1]+sw[-1][1][3])//2; print('switch',sw)
    c.tap((794,y),'tap the loop switch','the loop is turned off')
    c.key(4,2.2); c.note('the sheet closes; the loop is grey on the lane'); c.stop()
def speed():
    reset(); kept(200); c=Clip('pitcher-speed',APP,'Playing slower or faster without changing the pitch, then slowing down a loop to practice.'); c.start()
    c.tap(PLAY,'tap play','the song plays at 1x, at +200 cents')
    c.drag([(768,1811),(768,2386)],'hold speed and slide down','speed is held and slid down to 0.5x; the pitch number stays at +200',steps=30,holdfirst=.5,holdlast=.9)
    c.drag([(768,1811),(768,661)],'hold speed and slide up','then up to 1.5x; still +200',steps=44,holdfirst=.5,holdlast=.9,gap=2.6)
    c.tap(SPD,'tap speed','a tap goes back to 1x',gap=2.6)
    c.tap(PLAY,'tap pause','paused')
    c.drag([(250,LANE),(350,LANE)],'drag above the wave','a loop is made',steps=22,dt=.02)
    c.tap(REP,'tap the repeat button','repeat is turned on'); c.tap((252,WAVE),'tap the wave','the playhead goes to the loop',gap=1.3)
    c.drag([(768,1811),(768,2156)],'hold speed and slide down','speed is set to 0.7x',steps=20,holdfirst=.5,holdlast=.6)
    c.tap(PLAY,'tap play','the loop plays slowly, over and over'); c.stop(9)
def save():
    reset(); kept(200); loop(250,420); sh('input swipe 768 1811 768 2041 500'); time.sleep(.8)
    c=Clip('pitcher-save',APP,'Saving a kept pitch as a file: name, format, folder, speed and loops, then sharing it.'); c.start()
    c.tap('+200c','tap the kept pitch','the pitch that is playing is tapped and "Save as a file" opens')
    e=[q for q in nodes() if q[3]=='EditText'][0][1]
    c.tap(((e[0]+e[2])//2,(e[1]+e[3])//2),'tap the file name','the file name is tapped'); time.sleep(.8); clear(c); c.type('Blue Lantern in B','a new name is typed',gap=.4,delay=.03)
    c.key(4,1); time.sleep(1); d=[q for q in nodes() if q[0] in('m4a','wav','mp3','opus')]; print('drum',[(q[0],q[1]) for q in d]); e=[q for q in nodes() if q[3]=='EditText'][0][1]; y=(e[1]+e[3])//2
    c.drag([(975,y),(975,y+90)],'roll the format knob','the format knob is rolled from m4a to mp3',steps=18)
    c.swipe((400,1370),(400,700),'pull the sheet up','the rest of the sheet',ms=500); time.sleep(.7)
    sp=[q[0] for q in names_nodes() if q[0].startswith('At the current speed')][0]
    c.tap(sp,'tap "At the current speed"','the file will keep the practice speed'); c.tap('Only the enabled loops','tap "Only the enabled loops"','and hold only the loop')
    c.tap('change','tap change','the folder can be changed: the system folder picker opens'); c.key(4,2.2); time.sleep(.8)
    for _ in range(4):
        if find('Save as a file',True): break
        sh('input keyevent 4'); time.sleep(.8)
    c.note('back to the sheet'); time.sleep(.5)
    c.tap('Save file','tap Save file','the file is saved, and the button reads Saved',gap=2)
    time.sleep(2.5); c.tap('Share','tap Share','Share offers the file to other apps'); c.stop(3)
def names_nodes(): return [q for q in nodes() if q[0]]
def library():
    reset(); kept(200); T('Library'); 
    if find('Quiet Morning',True):
        q=[n for n in nodes() if n[0]=='Quiet Morning'][0]; m=[n for n in nodes() if n[0]=='More' and abs(n[1][1]-q[1][1])<60][0]; T(((m[1][0]+m[1][2])//2,(m[1][1]+m[1][3])//2)); T('Delete'); T('Delete'); 
    T('Close',1.2); c=Clip('pitcher-library',APP,'The library: import a song, open it, share or save it as a package, and delete it safely.'); c.start()
    c.tap('Library','tap Library','the library opens'); c.tap('Import','tap Import','the system file picker opens'); time.sleep(1.5)
    if not find('Quiet Morning.mp3',True):
        c.tap('Show roots','open the picker menu','the picker menu'); c.tap('Android SDK built for x86_64','tap the phone storage','phone storage'); c.tap('Music','tap Music','the Music folder')
    time.sleep(.6); c.tap('Quiet Morning.mp3','tap the song file','a song file is picked and opens'); time.sleep(2.5)
    if find('Library',True) and not find('Import',True): c.tap('Library','tap Library','back in the library, the song is listed')
    c.tap('Blue Lantern','tap a song','a tap opens a song'); time.sleep(1); c.tap('Library','tap Library','the library again')
    def more():
        N=nodes(); q=[n for n in N if n[0]=='Blue Lantern'][0]; m=min((n for n in N if n[0]=='More'),key=lambda n:abs(n[1][1]-q[1][1])); return ((m[1][0]+m[1][2])//2,(m[1][1]+m[1][3])//2)
    c.tap(more(),'tap More','More opens the menu of a song'); c.tap('Share song package','tap Share song package','the song, with its pitches, loops and bookmarks, is offered to other apps'); time.sleep(1.5); c.key(4,2.2); c.note('back in the library')
    c.tap(more(),'tap More',None); c.tap('Save song package','tap Save song package','the same package can be saved as a file'); time.sleep(1.5); c.key(4,2); time.sleep(.6)
    if not find('Import',True): c.key(4,.3)
    c.note('back in the library'); c.tap(more(),'tap More',None); c.tap('Delete','tap Delete','Delete asks first'); c.tap('Keep','tap Keep','Keep leaves the song where it is',gap=2.2); c.stop()
def settings():
    reset(); T((983,212),1.5); print([(q[0][:40],q[1]) for q in nodes() if q[0]]); back()
    c=Clip('pitcher-settings',APP,'The settings: screen, vibration, storage, where files are saved, and the guided tour.'); c.start()
    c.tap((983,212),'tap the gear','the settings open')
    N=nodes(); 
    def row(s): n=[q for q in N if q[0]==s][0]; return (945,(n[1][1]+n[1][3])//2)
    c.tap(row('Keep screen on'),'tap Keep screen on','Keep screen on is switched'); c.tap(row('Keep screen on'),'tap Keep screen on again','and switched back',gap=1.3)
    c.tap(row('Haptics'),'tap Haptics','Haptics, the small vibrations, are switched off'); c.tap(row('Haptics'),'tap Haptics again','and on',gap=1.3)
    time.sleep(1); c.note('Storage, with the button that clears background renders (greyed out, see below)')
    c.swipe((540,1900),(540,900),'scroll down','Saves: the folder for saved files',ms=900); time.sleep(.6)
    c.tap('Choose default folder','tap Choose default folder','the folder picker opens'); time.sleep(1); c.key(4,2.2); time.sleep(.8)
    for _ in range(3):
        if find('Playback',True) or find('Saves',True): break
        sh('input keyevent 4'); time.sleep(.8)
    c.note('back in the settings')
    time.sleep(.6)
    if not find('Replay the tour',True): c.swipe((540,1900),(540,700),'scroll down','the guided tour',ms=900)
    c.tap('Replay the tour','tap Replay the tour','the tour starts again'); c.stop(3)
    x='clips/raw/pitcher-settings.json'; j=json.load(open(x)); j['extra']=['"Clear background renders" is not pressed. In pitcher 2.6.6 the Storage sizes always read 0 B, so the button stays greyed out: nothing in the app calls refreshStorage(), which measures them.']; json.dump(j,open(x,'w'))
if __name__=='__main__':
    for a in sys.argv[1:]:
        try: globals()[a]()
        except SystemExit as e: print('STOPPED',e); sh('pkill -INT screenrecord')
