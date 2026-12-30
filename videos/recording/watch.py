import os; os.environ['DISPLAY']=':9'
from rec import *
from Xlib import X,display
from Xlib.ext import xtest
D=display.Display(':9')
def mv(x,y): xtest.fake_input(D,X.MotionNotify,x=int(x),y=int(y)); D.sync()
def click(x,y,w=.9):
    mv(x,y); time.sleep(.25); xtest.fake_input(D,X.ButtonPress,1); D.sync(); time.sleep(.09); xtest.fake_input(D,X.ButtonRelease,1); D.sync(); time.sleep(w)
def wdrag(x1,y1,x2,y2,ms=900,w=1.2,rest=.3):
    mv(x1,y1); time.sleep(.2); xtest.fake_input(D,X.ButtonPress,1); D.sync()
    for i in range(1,31): mv(x1+(x2-x1)*i/30,y1+(y2-y1)*i/30); time.sleep(ms/30000)
    time.sleep(rest); xtest.fake_input(D,X.ButtonRelease,1); D.sync(); time.sleep(w)
class WRec(Rec):
    def start(s):
        s.p=subprocess.Popen(['ffmpeg','-loglevel','error','-y','-f','x11grab','-framerate','30','-video_size','712x918','-i',':9+0,28','-c:v','libx264','-preset','ultrafast','-crf','12',f'raw/{s.name}.mp4'],stdin=subprocess.PIPE)
        time.sleep(1); s.t0=time.time()-.8
    def stop(s,hold=2):
        time.sleep(hold); s.end=time.time()-s.t0; s.p.stdin.write(b'q'); s.p.stdin.flush(); s.p.wait(timeout=15)
        json.dump(dict(name=s.name,app=s.app,accent=s.accent,caps=s.caps,end=s.end),open(f'raw/{s.name}.json','w'))
BOX=(40,330,1000,1290)
if __name__=='__main__':
    def wins(): return subprocess.run('xwininfo -root -tree | grep -iE "0x[0-9a-f]+ \"" ',shell=True,capture_output=True,text=True).stdout
    k=lambda key:(xtest.fake_input(D,X.KeyPress,D.keysym_to_keycode(key)),xtest.fake_input(D,X.KeyRelease,D.keysym_to_keycode(key)),D.sync())
    SDK='/home/k1/.Garmin/ConnectIQ/Sdks/connectiq-sdk-lin-9.3.1-2026-12-07-7ab200325/bin/monkeydo'
    r=WRec('metronome-3-watch','Metronome for Garmin','#ff8a3d'); r.start()
    r.cap('Metronome on your wrist, for most Garmin watches',2.2)
    r.cap('Tap the screen or press START, and the ring follows the beat'); click(360,640,4.5); click(360,640,1)
    r.cap('Drag down to raise the tempo, drag up to lower it'); wdrag(360,430,360,600,900,1.4); wdrag(360,600,360,500,900,1.4)
    r.cap('Tap beside the beat count to add or remove a beat'); click(441,357,1); click(441,357,1.6); click(272,357,1); click(272,357,1.4)
    r.cap('Tap a dot to make it accented, normal or silent'); shot9='raw/w1.png'; subprocess.run(['import','-window','root',shot9]); click(329,553,1.6); click(329,553,1.8)
    r.cap('The menu sets beep, vibration, or both'); click(166,476,2.8); subprocess.run(['import','-window','root','raw/w2.png'])
    r.stop(1); compose(r.name,'k1monfared.com/metronome',box=BOX); sheet(r.name)
