import subprocess,os,signal
for l in subprocess.run(['ps','-eo','pid,args'],capture_output=True,text=True).stdout.splitlines():
    p,a=l.strip().split(None,1)
    if any(k in a for k in('-u seven.py','-u land.py','python3 -u wset.py','python3 -u pit4','python3 -u img4')) and 'stopq' not in a and 'ssh' not in a: os.kill(int(p),signal.SIGTERM); print('stopped',p,a[:60])
