from rec import *
def ev(*l): subprocess.run(ADB+['emu','event','send']+list(l),capture_output=True,text=True)
def ab(x,y): return int(x/1080*32767),int(y/2400*32767)
def pinch(a0,a1,b0,b1,n=14,dt=.03):
    """two fingers: a0->a1 and b0->b1"""
    for i in range(n+1):
        k=i/n; p=ab(a0[0]+(a1[0]-a0[0])*k,a0[1]+(a1[1]-a0[1])*k); q=ab(b0[0]+(b1[0]-b0[0])*k,b0[1]+(b1[1]-b0[1])*k); L=[]
        for s,(x,y) in((0,p),(1,q)):
            L+=[f'3:47:{s}']+([f'3:57:{s+10}'] if i==0 else [])+[f'3:53:{x}',f'3:54:{y}','3:58:50']
        if i==0: L.append('1:330:1')
        ev(*L,'0:0:0'); time.sleep(dt)
    ev('3:47:0','3:57:-1','3:47:1','3:57:-1','1:330:0','0:0:0'); time.sleep(1)
if __name__=='__main__':
    I='com.imgedt.app'; w=lambda: [q[1] for q in nodes() if q[0]=='Photo'][:3]
    sh(f'am force-stop {I}'); app(I,2.5); go('All photos'); print(w())
    pinch((440,1000),(200,1000),(640,1000),(880,1000)); print('out',w()); pinch((200,1000),(500,1000),(880,1000),(580,1000)); print('in',w()); shot('raw/z_p.png')
