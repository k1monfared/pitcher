from rec import *
def L(n,mx=60): print('==',n,[(q[0][:44],q[1],q[3][:4]) for q in nodes() if q[0]][:mx],flush=True); shot(f'raw/z_{n}.png')
def skip():
    for _ in range(6):
        n=find('Skip',True)
        if not n: return
        t(*center(n),1.2)
print(subprocess.run('ls -la raw/*.mp3',shell=True,capture_output=True,text=True).stdout)
for f in ('Blue Lantern','Evening Study'):
    r=subprocess.run(ADB+['push',f'raw/{f}.mp3',f'/sdcard/Music/{f}.mp3'],capture_output=True,text=True); print(r.stdout[-120:],r.stderr[-200:])
print(subprocess.run(ADB+['shell','ls -la /sdcard/Music; content call --uri content://media --method scan_volume --arg external_primary; content query --uri content://media/external/audio/media --projection _id:title:_data'],capture_output=True,text=True).stdout)
time.sleep(2)
sh('input keyevent 4'); time.sleep(1); sh(f'am force-stop {P}'); app(P,3); L('e0',15); 
n=find('Import',True)
if n: t(*center(n),2.2)
n=find('Audio',True)
if n: t(*center(n),2)
L('e1',25)
