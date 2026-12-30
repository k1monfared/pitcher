from watch import *
def s(n): subprocess.run(['import','-window','root','-crop','700x700+6+123',f'raw/{n}.png'])
r=WRec('metronome-9-watch-settings','Metronome for Garmin','#ff8a3d'); r.start()
r.cap('Tap the menu icon, or hold UP, for the settings on the watch',1); click(166,476,1.8)
r.cap('Feedback: beep, vibration, both, or silent with only the screen'); 
for i in range(4): click(330,473,1)
s('q1')
r.cap('Choose a tone for the accent and another for the normal beats'); wdrag(360,600,360,490,500,1); click(330,473,1); click(330,473,1); s('q2'); wdrag(360,600,360,490,500,1); click(330,473,1.2); s('q3')
r.cap('Set how strong the vibration is'); wdrag(360,600,360,490,500,1); click(330,473,.9); click(330,473,1.2); s('q4')
r.cap('Tempo step: how much each press of UP or DOWN changes the tempo'); wdrag(360,600,360,490,500,1); click(330,473,.9); click(330,473,1.2); s('q5')
r.cap('Water mode turns the touch screen off, so drops do not press anything'); click(330,595,2); s('q6')
r.cap('The buttons then do everything. Press START to play'); click(650,638,1.6); s('q7'); click(665,300,5); s('q8'); click(665,300,1.2)
r.stop(1); compose(r.name,'k1monfared.com/metronome',box=BOX,src=None); sheet(r.name)
subprocess.run('convert raw/q[1-8].png -resize 250x +append raw/q.png',shell=True)
