from rec import *
C='#8ab4ff'
def prep():
    sh('am force-stop com.android.documentsui'); sh(f'am force-stop {P}'); app(P,2.5); t(166,441,3)
    for _ in range(4):
        n=find('Skip',True)
        if not n: break
        t(*center(n),1)
def clear():
    t(540,2190,1.6)
    for _ in range(8):
        n=find('delete',True)
        if not n: break
        t(*center(n),.8)
    sh('input keyevent 4'); time.sleep(.8)
def rep(want):
    for _ in range(3):
        if find(want,True): return
        t(964,1811,.7)
EV=[]
def closed():
    for _ in range(4):
        if not find('Close sheet'): return
        sh('input keyevent 4'); time.sleep(.7)
    print('SHEET STILL OPEN')
def four():
    prep(); clear(); rep('Repeat off'); drag([(330,1600),(42,1600)],6,0,.5); t(44,1600,.6)
    r=Rec('pitcher-4-loops','pitcher',C)
    def ev(k): EV.append((k,time.time()-r.t0))
    r.start()
    r.cap('Practicing a song? Hold and drag above the wave to loop a part',.8); drag([(250,1282),(345,1282)],18,.7,1)
    r.cap('Add as many loops as you need'); drag([(600,1282),(700,1282)],18,.7,1.2)
    r.cap('Tap the wave, then "bookmark", to mark a spot'); t(860,1540,.8); t(156,1161,1.4)
    r.cap('Open "loops & bookmarks" to give them names'); t(540,2190,1.6); n=find('loop 1',True); t(*center(n),.8); typ('Verse',.5)
    n=find('loop 2',True); 
    if n: t(*center(n),.7); typ('Chorus',.7)
    sh('input keyevent 4'); time.sleep(.8); n=find('rename',True); t(*center(n),1); n=find('Name',True); t(*center(n),.6); typ('Solo',.5); n=find('Save',True); t(*center(n),1.5); shot('raw/z_b0.png')
    r.cap('Turn a loop off to skip it, and on again'); sw=[q for q in nodes() if q[3] in('Switch','CheckBox','View') and q[1][0]>690 and q[1][2]<900 and q[1][3]-q[1][1]>50]; print('switch',sw[:4]); y=1595 if not sw else center(sw[0])[1]; t(806,y,1); t(806,y,.8); closed()
    r.cap('Tap the repeat button once to play all your loops in a row'); rep('Repeat all loops'); t(296,1600,.7); print('rep',find('Repeat all loops',True)); ev('play'); t(344,1811,11)
    r.cap('Tap it again to repeat just one, until you have it'); ev('one'); t(964,1811,9); ev('stop'); t(344,1811,.4)
    r.stop(1.2); d=json.load(open(f'raw/{r.name}.json')); d['ev']=EV; json.dump(d,open(f'raw/{r.name}.json','w')); print(EV); compose(r.name,'k1monfared.com/pitcher'); sheet(r.name)
def five():
    subprocess.run('ffmpeg -loglevel error -y -i raw/song.wav -af asetrate=44100*0.84,aresample=44100 -metadata title="Quiet Morning" "raw/Quiet Morning.mp3"',shell=True)
    subprocess.run(ADB+['push','raw/Quiet Morning.mp3','/sdcard/Music/Quiet Morning.mp3'],capture_output=True); sh('content call --uri content://media --method scan_volume --arg external_primary')
    prep(); t(131,213,1.5)
    r=Rec('pitcher-5-library-settings','pitcher',C); r.start()
    r.cap('Your songs live in the Library. Tap Import to add one',1.2); n=find('Import',True); t(*center(n),2)
    r.cap('Pick any audio or video file on your phone'); 
    if not find('Quiet Morning',False): n=find('Show roots',True); t(*center(n),1); n=find('Android SDK built'); t(*center(n),1.2); n=find('Music',True); t(*center(n),1.2)
    n=find('Quiet Morning'); t(*center(n),3)
    r.cap('Everything you set for a song is kept with it'); n=find('Blue Lantern',True)
    if not n: t(131,213,1.4); n=find('Blue Lantern',True)
    t(*center(n),2.4)
    r.cap('Keep a pitch, then hold it to save it as a file'); n=find('+100',True); t(*center(n),1); n=find('tap to keep') ; t(*center(n),1.5); hold('+100c',True,900,1.6); print('menu',[q[0] for q in nodes() if q[0]][-14:]); go('save file',True,1.8); print('save',[(q[0][:40],q[1]) for q in nodes() if q[0]]); shot('raw/z_b1.png')
    r.cap('Save the whole song, or only your loops',2.6); sh('input keyevent 4'); time.sleep(.9)
    if not find('tuner',True): sh('input keyevent 4'); time.sleep(.9)
    r.cap('In Settings: keep the screen on, and turn vibration off if you like'); t(983,212,2)
    r.cap('Free up space, and choose where your files are saved',2.6)
    r.cap('Replay the tour any time. pitcher works fully offline'); swipe(540,1900,540,600,900,3)
    r.stop(1); compose(r.name,'k1monfared.com/pitcher'); sheet(r.name)
if __name__=='__main__': globals()[sys.argv[1]]()
