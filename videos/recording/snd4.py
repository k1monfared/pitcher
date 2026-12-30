from snd2 import *
def p5():
    c,E,b,T=load('pitcher-5-library-settings'); bed(b,c+[E],T,1); finish('pitcher-5-library-settings',b,lufs=-20,fade=2)
def p4():
    c,E,b,T=load('pitcher-4-loops'); f=f'raw/qm{R}.wav'
    subprocess.run(['ffmpeg','-loglevel','error','-y','-i','raw/Quiet Morning.mp3','-ac','1','-ar',str(R),'-c:a','pcm_s16le',f],check=True)
    k=float(subprocess.run(['ffprobe','-v','error','-show_entries','format=duration','-of','csv=p=0',f],capture_output=True,text=True).stdout)/41.7; print('scale',k)
    bed(b,c[:6],48.2,.35,arp=False)
    for t,e,pos in ((48.57,51.07,10.6*k),(51.07,56.13,23.3*k),(56.13,60.30,8.7*k),(60.30,65.17,8.7*k),(65.17,69.35,8.7*k)): put(b,t,song(e-t,lambda x:0,pos=pos,path=f)*.9)
    put(b,69.4,pad((57,60,64,69),T-69.4,.06)); finish('pitcher-4-loops',b,fade=1)
if __name__=='__main__': globals()[sys.argv[1]]()
