import subprocess,os,signal
K=('img8.py','img67.py','imap','screenrecord --bit-rate'); me=os.getpid()
for l in subprocess.run(['ps','-u',str(os.getuid()),'-o','pid=,args='],capture_output=True,text=True).stdout.splitlines():
    p,a=l.strip().split(None,1)
    if any(k in a for k in K) and int(p)!=me and 'stopmine' not in a:
        try: os.kill(int(p),signal.SIGTERM); print('stopped',p,a[:70])
        except ProcessLookupError: pass
