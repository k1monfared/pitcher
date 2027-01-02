"""Films one feature in the emulator without captions, and logs every touch.

c = Clip('pitcher-shift', 'pitcher for Android 2.6.6', 'one line about the clip')
c.start(); c.tap('Play', 'tap play', 'the song plays'); c.stop()

stop() pulls the recording, lines the touches up with the picture and writes clips/<id>/:
<id>.mp4 (steady 30 fps, no sound), taps.json, README.md, and check.png for reviewing.
"""
import json, os, re, subprocess, sys, time
sys.path.insert(0, os.path.expanduser('~/patreon-media'))
os.chdir(os.path.expanduser('~/patreon-media'))
from ui import *
FPS = 30

def packets(f):
    o = subprocess.run(['ffprobe','-v','error','-select_streams','v','-show_entries','packet=pts_time','-of','csv=p=0',f],capture_output=True,text=True).stdout
    return sorted(float(x.strip(',')) for x in o.split() if x.strip(','))

class Clip:
    def __init__(s, id, app, about, gap=1.7):
        s.id, s.app, s.about, s.gap = id, app, about, gap; s.ev = []; s.notes = []; s.out = 'clips/'+id; s.last = 0; s.w, s.h = 1080, 2400
    def start(s, lead=1.6):
        os.makedirs(s.out, exist_ok=True); sh('rm -f /data/local/tmp/c.mp4')
        s.p = subprocess.Popen(ADB+['shell','screenrecord --bit-rate 12000000 --time-limit 175 /data/local/tmp/c.mp4'])
        for _ in range(60):
            if sh('ls /data/local/tmp/c.mp4 2>/dev/null').strip(): break
            time.sleep(.05)
        s.t0 = time.time(); time.sleep(lead); s.last = 0
    def quiet(s, gap=None):
        d = s.last + (s.gap if gap is None else gap) - time.time()
        if d > 0: time.sleep(d)
    def at(s, x, y=None, exact=True, idx=0):
        if y is not None: return x, y
        if isinstance(x, tuple): return x
        n = find(x, exact, idx)
        if not n: raise SystemExit(f'{s.id}: MISSING {x!r} in {[q[0] for q in nodes() if q[0]][:40]}')
        return (n[1][0]+n[1][2])//2, (n[1][1]+n[1][3])//2
    def log(s, t, x, y, what, see=None, react=True):
        s.ev.append(dict(t=t, x=int(x), y=int(y), what=what, react=react, see=see))
    def note(s, see):                       # something to put in the README that is not a touch
        s.ev.append(dict(t=time.time()-s.t0, note=True, see=see))
    def tap(s, x, what, see=None, gap=None, exact=True, idx=0):
        p = s.at(x, exact=exact, idx=idx); s.quiet(gap); t = time.time(); sh(f'input tap {p[0]} {p[1]}'); s.last = time.time(); s.log(t-s.t0, *p, what, see); return p
    def double(s, x, what, see=None, gap=None):
        p = s.at(x); s.quiet(gap); t = time.time(); sh(f'input tap {p[0]} {p[1]} & sleep 0.11; input tap {p[0]} {p[1]}; wait'); s.last = time.time()
        s.log(t-s.t0, *p, what, see); s.log(t-s.t0+.14, *p, what+', second tap', None, False)
    def hold(s, x, what, see=None, ms=900, gap=None, exact=True):
        p = s.at(x, exact=exact); s.quiet(gap); t = time.time(); sh(f'input swipe {p[0]} {p[1]} {p[0]} {p[1]} {ms}'); s.last = time.time(); s.log(t-s.t0, *p, what, see, False)
    def swipe(s, a, b, what, see=None, ms=600, gap=None):
        s.quiet(gap); t = time.time(); sh(f'input swipe {a[0]} {a[1]} {b[0]} {b[1]} {ms}'); s.last = time.time()
        s.log(t-s.t0, *a, what+', start', see); s.log(t-s.t0+ms/1000, *b, what+', end', None, False)
    def drag(s, pts, what, see=None, steps=16, holdfirst=0, holdlast=.25, gap=None, dt=0):
        """a finger dragged through pts with real touch events; the device times each corner"""
        s.quiet(gap); x0, y0 = pts[0]; c = ['T(){ date +%s.%N; }', 'T', f'input motionevent DOWN {x0} {y0}']
        if holdfirst: c.append(f'sleep {holdfirst}')
        for (a,b),(p,q) in zip(pts, pts[1:]):
            n = steps
            for i in range(1, n+1):
                c.append(f'input motionevent MOVE {int(a+(p-a)*i/n)} {int(b+(q-b)*i/n)}')
                if dt: c.append(f'sleep {dt}')
            c.append('T')
            if holdlast: c.append(f'sleep {holdlast}')
        c += [f'input motionevent UP {pts[-1][0]} {pts[-1][1]}']
        t = time.time(); T = [float(v) for v in sh('; '.join(c)).split()]; s.last = time.time()
        for i, (p, d) in enumerate(zip(pts, T)):
            s.log(t-s.t0+d-T[0], *p, what+(', start' if i == 0 else ', end' if i == len(pts)-1 else f', turn {i}'), see if i == 0 else None, i == 0 and not holdfirst)
    def key(s, k, wait=0): s.quiet(wait); sh(f'input keyevent {k}'); s.last = time.time()
    def type(s, txt, see=None, gap=1.0, delay=.12):
        s.quiet(gap); 
        if see: s.note(see)
        sh('; '.join(f"input text '{'%s' if ch==' ' else ch}'; sleep {delay}" for ch in txt)); s.last = time.time()
    def wait(s, sec): time.sleep(sec)
    def stop(s, hold=2.2):
        s.quiet(hold); s.end = time.time()-s.t0; sh('pkill -INT screenrecord'); s.p.wait(timeout=15); time.sleep(.5)
        os.makedirs('clips/raw', exist_ok=True); raw = f'clips/raw/{s.id}.mp4'
        subprocess.run(ADB+['pull','/data/local/tmp/c.mp4',raw],capture_output=True)
        json.dump(dict(id=s.id, app=s.app, about=s.about, ev=s.ev, end=s.end), open(f'clips/raw/{s.id}.json','w'), indent=1)
        print(f'{s.id}: filmed {s.end:.0f} s', flush=True)

def finish(id, w=1080, h=2400, crf=16):
    """Match touches to the picture, then write the clip and its files. Can be run again on its own."""
    d = json.load(open(f'clips/raw/{id}.json')); raw = f'clips/raw/{id}.mp4'; P = packets(raw); off = []; w, h = d.get('w', w), d.get('h', h)
    for e in d['ev']:                       # a touch on a still screen: the next frame is its reaction
        if e.get('note') or not e.get('react'): continue
        before = [p for p in P if p < e['t']-.12]; after = [p for p in P if p >= e['t']-.12]
        if after and (not before or after[0]-before[-1] > .45) and after[0]-e['t'] < .45: e['hit'] = after[0]; off.append(after[0]-e['t'])
    off.sort(); m = d.get('offset', off[len(off)//2] if off else .05)
    spread = (off[-1]-off[0]) if off else None
    for e in d['ev']: e['tv'] = max(0, e.get('hit', e['t']+m))
    a = d.get('cut_from', 0); b = d.get('cut_to', d['end']+m)
    # Where the picture stays still for long, keep 0.5 s after it settles and 1.2 s before it moves again. Nothing visible is lost.
    o = subprocess.run(['nice','ffmpeg','-nostdin','-hide_banner','-i',raw,'-vf',f'tpad=stop_mode=clone:stop_duration=5,fps={FPS},scale=540:-2,freezedetect=n=0.0004:d=2','-f','null','-'],capture_output=True,text=True).stderr
    v = [float(x) for x in re.findall(r'freeze_(?:start|end): ([\d.]+)', o)]; still = []
    for p, q in zip(v[::2], v[1::2]):
        K = [p, *sorted(e['tv'] for e in d['ev'] if p < e['tv'] < q), q]
        still += [(x+.5, y-1.2) for x, y in zip(K, K[1:]) if y-x > 2.2 and a < x and y < b]
    if not d.get('squeeze', True): still = []
    squash = lambda t: t - sum(max(0, min(t, v)-u) for u, v in still)
    for e in d['ev']: e['tv'] = squash(e['tv'])
    sel = '+'.join(f'between(t,{u-a:.3f},{v-a-1/FPS:.3f})' for u, v in still) or '0'
    out = f'clips/{id}'; os.makedirs(out, exist_ok=True)
    subprocess.run(['nice','ffmpeg','-nostdin','-loglevel','error','-y','-i',raw,'-map','0:v:0','-an','-vf',f'tpad=stop_mode=clone:stop_duration=5,fps={FPS},trim={a:.3f}:{b:.3f},setpts=PTS-STARTPTS,select=\'not({sel})\',setpts=N/{FPS}/TB,format=yuv420p','-c:v','libx264','-preset','veryfast','-crf',str(crf),'-map_metadata','-1','-movflags','+faststart',f'{out}/{id}.mp4'],check=True)
    b = a + squash(b) - squash(a); a = squash(a)
    T = sorted((e for e in d['ev'] if not e.get('note') and a <= e['tv'] <= b), key=lambda e: e['tv'])
    with open(f'{out}/taps.json','w') as f:
        f.write(f'{{"width":{w},"height":{h},"events":[\n'+',\n'.join(json.dumps(dict(t=round(e['tv']-a,2),x=e['x'],y=e['y'],what=e['what']),separators=(',',':')) for e in T)+'\n]}\n')
    R = [e for e in sorted(d['ev'], key=lambda e: e['tv']) if e.get('see') and a <= e['tv'] < b]
    L = [f'# {id}', '', d['about'], '', f'`{id}.mp4`: {d["app"]}. {w}x{h}, {FPS} fps, {b-a:.1f} s, no sound track and no captions.', '', '| Time | On screen |', '|---|---|']
    L += [f'| {e["tv"]-a:.1f} s | {e["see"]} |' for e in R]
    L += ['', d.get('tail') or '`taps.json` lists every touch in the video\'s own pixels. A drag has an event for its start and its end, and one for each turn. Times are read from the picture where the screen was still, and are within about 0.1 s. Typed text and the Back key are not touches, so they are not listed.']
    for x in d.get('extra', []): L += ['', x]
    open(f'{out}/README.md','w').write('\n'.join(L)+'\n')
    check(id, T, a)
    print(f'{id}: {b-a:.1f} s, {len(T)} touches, {len(off)} matched on screen, offset {m:.2f} spread {spread}', os.path.getsize(f'{out}/{id}.mp4')//1024, 'KB')

def check(id, T, a, cols=10):
    """Each touch: the frame just before it with a cross, and the frame 0.5 s after."""
    from concurrent.futures import ThreadPoolExecutor
    tmp = f'clips/raw/chk-{id}'; os.makedirs(tmp, exist_ok=True); f = f'clips/{id}/{id}.mp4'; J = []
    for old in os.listdir(tmp): os.remove(f'{tmp}/{old}')
    for i, e in enumerate(T):
        for k, dt in ((0, -.07), (1, .5)): J.append((f'{tmp}/{i:02d}{k}.png', max(0, e['tv']-a+dt), e, k))
    def g(j):
        o, t, e, k = j; x, y = e['x'], e['y']; c = 'red' if k == 0 else 'lime'
        subprocess.run(['nice','ffmpeg','-nostdin','-loglevel','error','-y','-ss',f'{t:.3f}','-i',f,'-frames:v','1','-vf',f'drawbox={x-50}:{y-4}:100:8:{c}:fill,drawbox={x-4}:{y-50}:8:100:{c}:fill,scale=216:-1,drawtext=text={t:.2f}:fontsize=20:fontcolor=yellow:box=1:boxcolor=black:x=2:y=2',o])
    with ThreadPoolExecutor(4) as p: list(p.map(g, J))
    subprocess.run(['montage']+[j[0] for j in J if os.path.exists(j[0])]+['-tile',f'{cols}x','-geometry','+3+3','-background','#446',f'clips/raw/check-{id}.png'])

if __name__ == '__main__':
    from concurrent.futures import ProcessPoolExecutor
    with ProcessPoolExecutor(4) as p: list(p.map(finish, sys.argv[1:]))
