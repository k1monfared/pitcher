from watch import *
M='com.k1monfared.metronome'; C='#b8c4ff'
class DRec(Rec):
    """Phone and watch filmed together on one clock."""
    def start(s):
        Rec.start(s)
        s.w=subprocess.Popen(['ffmpeg','-loglevel','error','-y','-f','x11grab','-framerate','30','-video_size','712x918','-i',':9+0,28','-c:v','libx264','-preset','ultrafast','-crf','12',f'raw/{s.name}-w.mp4'],stdin=subprocess.PIPE)
        time.sleep(1); s.woff=time.time()-.8-s.t0
    def stop(s,hold=1.5):
        time.sleep(hold); s.end=time.time()-s.t0; s.w.stdin.write(b'q'); s.w.stdin.flush(); s.w.wait(timeout=15); e=s.end; Rec.stop(s,0)
        m=json.load(open(f'raw/{s.name}.json')); m['end']=e; m['woff']=s.woff; json.dump(m,open(f'raw/{s.name}.json','w'))
def compose2(name,url):
    m=json.load(open(f'raw/{name}.json')); tmp=f'raw/_{name}'; os.makedirs(tmp,exist_ok=True)
    a,b=(24,420,576,1280),(624,816,440,440)      # phone, watch
    bg=Image.new('RGBA',(W,H),(14,15,20,255)); d=ImageDraw.Draw(bg)
    for (x,y,w,h),r in ((a,40),(b,30)):
        d.rounded_rectangle((x-8,y-8,x+w+8,y+h+8),r+8,fill=(44,46,56,255)); d.rounded_rectangle((x,y,x+w,y+h),r,fill=(0,0,0,0))
    f3=ImageFont.truetype(FR,30)
    for (x,y,w,h),l in ((a,'phone'),(b,'watch')): d.text((x+w/2-d.textlength(l,font=f3)/2,y-54),l,font=f3,fill=(150,152,165))
    bg.save(tmp+'/bg.png'); n=len(m['caps']); f1=ImageFont.truetype(FB,46); f2=ImageFont.truetype(FB,28)
    for i,(t_,c) in enumerate(m['caps']):
        im=Image.new('RGBA',(W,330),(0,0,0,0)); d=ImageDraw.Draw(im)
        d.text((60,34),m['app'],font=f2,fill=m['accent']); q=f'{i+1} / {n}'; d.text((W-60-d.textlength(q,font=f2),34),q,font=f2,fill=(150,152,165))
        L=wrap(d,c,f1,W-120); assert len(L)<=3,(len(L),c); y=100+(3-len(L))*28
        for l in L: d.text((W/2-d.textlength(l,font=f1)/2,y),l,font=f1,fill=(245,245,250)); y+=60
        im.save(f'{tmp}/c{i}.png')
    e=Image.new('RGBA',(W,H),(14,15,20,255)); d=ImageDraw.Draw(e)
    for t_,f,y,c in((m['app'],ImageFont.truetype(FB,110),800,(245,245,250)),('Free and open source. No ads.',ImageFont.truetype(FR,42),950,(170,172,185)),(url,ImageFont.truetype(FB,44),1040,m['accent'])): d.text((W/2-d.textlength(t_,font=f)/2,y),t_,font=f,fill=c)
    e.save(tmp+'/end.png'); E=m['end']; T=E+2.5; o=m['woff']
    cmd=['ffmpeg','-loglevel','error','-y','-i',f'raw/{name}.mp4','-i',f'raw/{name}-w.mp4','-loop','1','-i',tmp+'/bg.png','-loop','1','-i',tmp+'/end.png']
    for i in range(n): cmd+=['-loop','1','-i',f'{tmp}/c{i}.png']
    g=(f'color=black:s={W}x{H}:r=30:d={T:.2f}[k];[0:v]fps=30,scale={a[2]}:{a[3]},tpad=stop_mode=clone:stop_duration=60[p];'
       f'[1:v]fps=30,crop=700:700:6:95,scale={b[2]}:{b[3]},tpad=start_mode=clone:start_duration={max(0,o):.3f}:stop_mode=clone:stop_duration=60[w];'
       f'[k][p]overlay={a[0]}:{a[1]}[q];[q][w]overlay={b[0]}:{b[1]}[r];[r][2:v]overlay[a0];')
    for i in range(n):
        t1=m['caps'][i+1][0] if i+1<n else E
        g+=f"[a{i}][{i+4}:v]overlay=0:0:enable='between(t,{0 if i==0 else m['caps'][i][0]:.2f},{t1-.01:.2f})'[a{i+1}];"
    g+=f"[a{n}][3:v]overlay=0:0:enable='gte(t,{E:.2f})',format=yuv420p[o]"
    subprocess.run(cmd+['-filter_complex',g,'-map','[o]','-t',f'{T:.2f}','-c:v','libx264','-preset','fast','-crf','22','-movflags','+faststart',f'out/{name}.mp4'],check=True); print(name,round(T,1),'s')
def connector():
    sh(f'am force-stop {M}'); sh(f'pm clear {M}'); sh(f'am force-stop {M}.garmin'); sh(f'pm grant {M} android.permission.POST_NOTIFICATIONS'); app(M,3.5)
    if find('Skip',True): go('Skip')
    t(540,1529,1); mv(900,1100)
    r=DRec('metronome-5-connector','Metronome',C); r.start()
    r.cap('Your phone can control the Garmin watch app',2.4)
    r.cap('Set a tempo on the phone, then tap Send. The watch changes to it'); t(959,767,.7); t(959,767,1); t(722,2190,3)
    r.cap('Start and stop the watch from the phone'); t(540,2037,5); t(540,2037,1.8)
    r.cap('Or play on both at once'); t(880,2037,5.5); t(880,2037,2)
    r.cap('In the Watch tab, turn on "Watch follows the phone"'); t(405,191,1.8); t(965,580,2)
    r.cap('Now every change goes to the watch by itself'); t(146,191,1.4); t(959,767,1.8); t(962,1030,1.8); t(118,1030,1.8)
    r.cap('Even while it plays'); t(540,2037,3.6); t(959,767,3.4); t(540,2037,1.5)
    r.stop(1); compose2(r.name,'k1monfared.com/metronome'); sheet(r.name)
if __name__=='__main__': connector()
