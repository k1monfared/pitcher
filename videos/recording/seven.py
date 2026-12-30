from dual import *
TAPS=1
def beatpos():
    v=[n for n in nodes() if n[0].startswith('Beat ') and 'Tap to change' in n[0]]
    return {int(n[0].split()[1].rstrip(',')):center(n) for n in v},{int(n[0].split()[1].rstrip(',')):n[0].split(',')[1].split('.')[0].strip() for n in v}
def prep():
    sh(f'am force-stop {M}'); sh(f'pm clear {M}'); sh(f'am force-stop {M}.garmin'); sh(f'pm grant {M} android.permission.POST_NOTIFICATIONS'); app(M,3.5)
    t(540,1529,1); mv(900,1100)
if __name__=='__main__':
    prep()
    for _ in range(3): t(962,1030,.4)          # learn where seven circles sit, off camera
    time.sleep(1); pos,_=beatpos(); print(pos); prep(); t(722,2190,3); time.sleep(2.5)   # watch back to 100 BPM, 4 beats
    r=DRec('metronome-6-seven-eight','Metronome',C); r.start()
    r.cap('How to set up 7/8 as 3 + 2 + 2'  ,1.8)
    r.cap('Set 7 beats in the bar. Each beat is an eighth note'); [t(962,1030,.7) for _ in range(3)]; time.sleep(.8)
    r.cap('Tap a beat to change it. Silence 2, 3, 5 and 7, so that 1, 4 and 6 are left')
    for b in (2,3,5,7):
        for _ in range(2 if False else TAPS): t(*pos[b],.45)
        time.sleep(.25)
    time.sleep(.8)
    r.cap('Beat 1 is the accent, 4 and 6 are normal beats: ONE two three FOUR five SIX seven',2.4)
    r.cap('Set the eighth notes to 210 BPM and press play'); 
    t(480,447,1.2); t(540,1170,.5); sh('input keyevent 123; '+'input keyevent 67;'*4); typ('210',.6); n=find('Set',True); t(*center(n),1.2); t(198,2037,9.5)
    r.cap('Count it: 1 2 3, 1 2, 1 2',9); t(198,2037,1)
    r.cap('Send it to the watch and play it there'); t(722,2190,2.4); t(540,2037,9); t(540,2037,1.5)
    print(beatpos()[1])
    r.stop(.5); compose2(r.name,'k1monfared.com/metronome'); sheet(r.name)
