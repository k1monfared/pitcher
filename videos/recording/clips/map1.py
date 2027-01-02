import sys; sys.path.insert(0,"clips"); from film import *
def go2(x,exact=True,w=1.4):
    n=find(x,exact)
    if n: sh(f"input tap {(n[1][0]+n[1][2])//2} {(n[1][1]+n[1][3])//2}"); time.sleep(w)
    else: print('missing',x)
go2('Blue Lantern',w=3)
for _ in range(9):
    if not find('Skip',True): break
    go2('Skip')
print([(q[0],q[1]) for q in nodes() if q[0]]); shot('clips/raw/p.png')
