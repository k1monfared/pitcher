from dual import *
U='k1monfared.com/metronome'
def fresh():
    sh(f'am force-stop {M}'); sh(f'pm clear {M}'); sh(f'pm grant {M} android.permission.POST_NOTIFICATIONS'); app(M,3); wait('Tempo')
def fin(r): r.stop(1.2); compose(r.name,U); sheet(r.name)
def tapn(s,w=1.2,exact=True):
    n=find(s,exact)
    if not n: print('MISSING',s); return
    t(*center(n),w)
def settings():
    fresh(); t(540,1529,.6); r=Rec('metronome-7-settings','Metronome',C); r.start()
    r.cap('Open the Settings tab'); t(945,191,1.6)
    r.cap('Cannot feel the vibration? Try another method, then test it'); tapn('Media',1); tapn('Alarm',1); tapn('Test vibration',1.4)
    r.cap('Vibration help lists what to check on your phone'); tapn('Vibration help',2.8); sh('input keyevent 4'); time.sleep(1)
    r.cap('Keep the screen on while playing, and dim it to save power'); swipe(540,1500,540,1000,500,1); tapn('Only when playing',1.2); tapn('Dimmed',1.4)
    r.cap('Pick your own colors for the beats'); swipe(540,1600,540,900,500,1.2); a=[n for n in nodes() if n[0]=='Purple']; b=[n for n in nodes() if n[0]=='Green']
    if len(a)>1: t(*center(a[0]),1); t(*center(b[1]),1.4)
    else: print('COLORS',a,b)
    r.cap('Save your settings to a file, to load them on another phone'); swipe(540,1700,540,700,600,2)
    r.cap('Play, and the circles light up in your colors'); t(146,191,1.6); t(198,2037,6); t(198,2037,1); fin(r)
def setup():
    A=ADB; subprocess.run(A+['uninstall',M+'.garmin'],capture_output=True); fresh(); r=Rec('metronome-8-watch-setup','Metronome',C); r.start()
    r.cap('Use the phone with a Garmin watch: open Settings and scroll to the end',1); t(900,191,1.4); swipe(540,1800,540,500,400,.6); swipe(540,1800,540,500,400,.6); swipe(540,1800,540,500,400,1.4)
    r.cap('First, get the add-on. It is a small free app that talks to the watch',1); print([(n[0][:70],n[1]) for n in nodes() if n[0]]); shot('raw/su1.png'); time.sleep(1)
    r.cap('Next, the watch app: install it from the Connect IQ Store, or find your model here'); e=[n for n in nodes() if n[3]=='EditText']
    if e: t(*center(e[0]),1); typ('fenix 8',1.6); sh('input keyevent 4'); time.sleep(1); print([(n[0][:70],n[1]) for n in nodes() if n[0]]); shot('raw/su2.png')
    r.cap('With the add-on installed, come back to the app'); sh('input keyevent 3'); time.sleep(.8)
    subprocess.run(A+['install','-r','-g','build/android/addon/build/outputs/apk/debug/metronome-watch-addon-debug.apk'],capture_output=True); app(M,3)
    r.cap('There is a new Watch tab, and new buttons to send and play'); t(146,191,2); t(405,191,2.6)
    r.cap('Here you choose the sound and vibration on the watch'); swipe(540,1700,540,1000,600,2); fin(r)
def smap():
    def s(n): subprocess.run(['import','-window','root','-crop','700x700+6+123',f'raw/{n}.png'])
    click(166,476,1.5); s('s0'); wdrag(360,600,360,420,500,1.2); s('s1'); wdrag(360,600,360,420,500,1.2); s('s2'); wdrag(360,600,360,420,500,1.2); s('s3')
    subprocess.run('convert raw/s0.png raw/s1.png raw/s2.png raw/s3.png +append -resize 1600x raw/s.png',shell=True)
for a in sys.argv[1:]: globals()[a]()
