import sys,subprocess,numpy as np
n,t0,t1=sys.argv[1],float(sys.argv[2]),float(sys.argv[3])
p=subprocess.run(["ffmpeg","-loglevel","error","-threads","2","-ss",str(t0),"-i",f"out/{n}.mp4","-t",str(t1-t0),"-vf","crop=700:40:190:1240","-r","30","-f","rawvideo","-pix_fmt","gray","-"],capture_output=True).stdout
a=np.frombuffer(p,np.uint8).reshape(-1,40,700); prev=None
for i,f in enumerate(a):
    m=np.median(f,axis=0); x=int(m.argmax()); s=(x+190-180-28)/664*41.7
    if i%12==0 or (prev is not None and abs(x-prev)>5): print(f"{t0+i/30:.2f}:{s:.1f}({int(m[x])})",end=" ")
    prev=x
print()
