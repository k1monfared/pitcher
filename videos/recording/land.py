from dual import *
from seven import prep
N1=int(sys.argv[1]) if len(sys.argv)>1 else 5
prep(); t(959,767,.5); t(722,2190,3); time.sleep(2)
r=DRec('metronome-10-land-on-the-beat','Metronome',C); r.ev=[]
def ev(k): r.ev.append((k,time.time()-r.t0))
r.start()
r.cap('Phone and watch playing together do not start exactly in step. Listen',1.2); ev('both'); t(880,2037,5.5)
r.cap('Scroll down to "Land on the beat"'); swipe(540,1700,540,700,600,2)
r.cap('Tap -20 ms to bring the phone clicks earlier, a little at a time',1)
for i in range(N1): ev('-20'); t(162,1853,1.3)
r.cap('Now they click together. Use 5 ms steps for the last bit',5); ev('stop'); t(880,2037,2.4)
r.cap('It also works with a song playing nearby. Set its tempo, here 92 BPM'); swipe(540,700,540,1700,400,1); t(480,447,1.2); t(540,1170,.5); sh('input keyevent 123; '+'input keyevent 67;'*4); typ('92',.6); n=find('Set',True); t(*center(n),1.2)
r.cap('Press play. The clicks fall beside the beat'); ev('play'); t(198,2037,5); swipe(540,1700,540,700,600,1)
r.cap('Move them earlier or later until they land on it',.8)
for i in range(4): ev('+20'); t(918,1853,1.35)
r.cap('And you are in time with the song',7); ev('stop2'); t(198,2037,1)
r.stop(.8); m=json.load(open(f'raw/{r.name}.json')); m['ev']=r.ev; json.dump(m,open(f'raw/{r.name}.json','w')); print(r.ev); compose2(r.name,'k1monfared.com/metronome'); sheet(r.name)
