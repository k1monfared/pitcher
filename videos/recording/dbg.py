from rec import *
T0=time.time()
def st(n):
    x=[(q[0][:30],q[1]) for q in nodes() if q[0]][:9]; shot(f'raw/z_{n}.png'); print(f'{time.time()-T0:.0f}s',n,sh("dumpsys activity activities | grep -m1 -i resumed").strip()[-90:],x,flush=True)
st('k0'); sh('input keyevent 4'); time.sleep(1); st('k1')
sh(f'am force-stop {P}'); sh('am force-stop com.google.android.documentsui'); sh('am force-stop com.android.documentsui'); app(P,3); st('k2')
