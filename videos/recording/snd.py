"""Builds a soundtrack for each video from the timings seen on screen, then muxes it in."""
import numpy as np, subprocess, json, ctypes, sys, wave, os
R = 44100

# ---------- the phone app's own clicks, ported from ClickSynth.kt ----------
SPECS = dict(
    beep=([(1000, 1)], 90, 45, 0, 1), high=([(1500, 1)], 90, 45, 0, 1), low=([(700, 1)], 90, 45, 0, 1),
    mid=([(1250, 1)], 90, 45, 0, 1), wood=([(900, 1), (1800, .3)], 70, 70, 0, .8),
)
def click(tone, accent):
    parts, decay, ms, noise, drop = SPECS[tone]; n = R * ms // 1000; i = np.arange(n); t = i / R
    glide = 1 + (drop - 1) * i / n
    y = sum(np.sin(np.cumsum(2 * np.pi * hz * glide / R)) * w for hz, w in parts) / sum(w for _, w in parts)
    return y * np.minimum(1, i / (R * .002)) * np.exp(-t * decay) * (.9 if accent else .6)
def watchbeep(accent):  # stands in for the watch's own tone, which cannot be recorded here
    n = int(R * .07); t = np.arange(n) / R; f = 2700 if accent else 2100
    return (np.sin(2*np.pi*f*t) + .25*np.sin(6*np.pi*f*t)) * np.minimum(1, t/.002) * np.minimum(1, (n/R-t)/.01) * (.5 if accent else .3)

# ---------- small instruments ----------
hz = lambda m: 440 * 2 ** ((m - 69) / 12)
def pluck(m, d=1.2, v=.2, dec=3.2):
    n = int(R * d); t = np.arange(n) / R; f = hz(m)
    y = np.sin(2*np.pi*f*t) + .4*np.sin(4*np.pi*f*t)*np.exp(-t*3) + .15*np.sin(6*np.pi*f*t)*np.exp(-t*6)
    return v * y * np.minimum(1, t/.004) * np.exp(-t*dec) * np.minimum(1, (d-t)/.05)
def bass(m, d=.9, v=.25):
    n = int(R * d); t = np.arange(n) / R; f = hz(m)
    return v * (np.sin(2*np.pi*f*t) + .25*np.sin(4*np.pi*f*t)) * np.minimum(1, t/.008) * np.exp(-t*2.2) * np.minimum(1, (d-t)/.05)
def pad(ms, d, v=.05):
    n = int(R * d); t = np.arange(n) / R; y = np.zeros(n)
    for m in ms:
        for det in (-.04, .04): y += np.sin(2*np.pi*hz(m+det)*t + m) + .2*np.sin(4*np.pi*hz(m+det)*t)
    a = min(.5, d/3); return v * y/len(ms) * np.minimum(1, t/a) * np.minimum(1, (d-t)/a)
def put(buf, t, y):
    s = max(0, int(round(t * R))); e = min(len(buf), s + len(y))
    if e > s: buf[s:e] += y[:e-s]

CH = [(45, (57, 60, 64)), (41, (57, 60, 65)), (48, (55, 60, 64)), (43, (55, 59, 62))]

def beatmusic(buf, beats, tones=('beep', 'mid'), clickfn=None, music=1.0):
    """beats: (time, index in bar, state 2/1/0). Click on every sounding beat, a chord for every bar, a pluck for every beat."""
    bar = -1
    for k, (t, i, st) in enumerate(beats):
        gap = (beats[k+1][0] - t) if k+1 < len(beats) else .6
        if i == 0 or bar < 0: bar += 1
        root, c = CH[bar % 4]
        if i == 0:
            put(buf, t, music * bass(root, 1.6, .26))
        put(buf, t, music * pluck((c[0]+12, c[1]+12, c[2]+12, c[1]+12)[i % 4], .9, .10))
        if st: put(buf, t, clickfn(st == 2) if clickfn else click(tones[0] if st == 2 else tones[1], st == 2))

def bed(buf, cuts, end, vol=1.0, beat=.62, arp=True):
    """Quiet music whose chord changes land exactly on the caption changes: beats stretch a little to fit each caption."""
    cuts = [0.0] + [c for c in cuts if c > .8] + [end]; k = 0
    for a, b in zip(cuts, cuts[1:]):
        n = max(2, round((b-a)/beat)); q = (b-a)/n; j = 0
        while j < n:
            m = min(4, n-j) if n-j != 5 else 3
            root, c = CH[k % 4]; t = a + j*q; k += 1
            put(buf, t, vol*pad(c, m*q+.4, .07)); put(buf, t, vol*bass(root, min(2, m*q), .16))
            if arp:
                for e in range(m*2): put(buf, t+e*q/2, vol*pluck((c[0], c[1], c[2], c[1]+12, c[2], c[1])[e % 6]+12, .8, .05 if e else .08))
            j += m
        put(buf, a, vol*pluck(84, 1.5, .04))

# ---------- pitcher: the demo song through Sonic, the engine family the app plays with ----------
_s = ctypes.CDLL('libsonic.so.0'); _s.sonicCreateStream.restype = ctypes.c_void_p
for f, a in (('sonicSetPitch', ctypes.c_float), ('sonicSetSpeed', ctypes.c_float)): getattr(_s, f).argtypes = [ctypes.c_void_p, a]
_s.sonicWriteShortToStream.argtypes = [ctypes.c_void_p, ctypes.c_void_p, ctypes.c_int]
_s.sonicReadShortFromStream.argtypes = [ctypes.c_void_p, ctypes.c_void_p, ctypes.c_int]
_s.sonicFlushStream.argtypes = [ctypes.c_void_p]; _s.sonicDestroyStream.argtypes = [ctypes.c_void_p]
def song(dur, cents, pos=0.0, speed=1.0, path='raw/song2.wav'):
    """cents(t): pitch at output time t, as on screen. Feeds 20 ms blocks so the pitch can move while it plays."""
    w = wave.open(path); assert w.getframerate() == R and w.getnchannels() == 1
    x = np.frombuffer(w.readframes(w.getnframes()), np.int16)[int(pos*R):]
    st = _s.sonicCreateStream(R, 1); _s.sonicSetSpeed(st, speed); out = []; tmp = np.zeros(R, np.int16); got = 0; B = 882; i = 0
    while got < dur*R and i < len(x):
        _s.sonicSetPitch(st, 2 ** (cents(i/R/speed)/1200)); blk = np.ascontiguousarray(x[i:i+B]); i += B
        _s.sonicWriteShortToStream(st, blk.ctypes.data, len(blk))
        while (n := _s.sonicReadShortFromStream(st, tmp.ctypes.data, len(tmp))) > 0: out.append(tmp[:n].copy()); got += n
    _s.sonicDestroyStream(st); y = np.concatenate(out)[:int(dur*R)] / 32768
    f = int(.03*R); y[:f] *= np.linspace(0, 1, f); y[-f:] *= np.linspace(1, 0, f); return y
def steps(points):
    ts, cs = zip(*points); return lambda t: cs[max(0, np.searchsorted(ts, t, side='right')-1)]

def finish(name, buf, lufs=-17, fade=1.2):
    n = len(buf); f = int(fade*R); buf[-f:] *= np.linspace(1, 0, f)
    p = np.abs(buf).max(); buf = buf / p * .7 if p else buf
    wav = f'raw/{name}-sound.wav'; w = wave.open(wav, 'wb'); w.setparams((1, 2, R, 0, 'NONE', '')); w.writeframes((buf*32767).astype('<i2').tobytes()); w.close()
    os.makedirs('snd', exist_ok=True)
    m = subprocess.run(['ffmpeg', '-hide_banner', '-i', wav, '-af', 'loudnorm=print_format=json', '-f', 'null', '-'], capture_output=True, text=True).stderr
    L = json.loads(m[m.rindex('{'):m.rindex('}')+1]); g = lufs-float(L['input_i'])
    subprocess.run(['ffmpeg', '-loglevel', 'error', '-y', '-i', f'out/{name}.mp4', '-i', wav, '-map', '0:v', '-map', '1:a', '-c:v', 'copy', '-af', f'volume={g:.2f}dB,alimiter=limit=0.70:attack=1:release=40:level=disabled', '-ar', '48000', '-ac', '2', '-c:a', 'aac', '-b:a', '160k', '-movflags', '+faststart', f'snd/{name}.mp4'], check=True)
    m = subprocess.run(['ffmpeg', '-hide_banner', '-i', f'snd/{name}.mp4', '-map', '0:a', '-af', 'loudnorm=print_format=json', '-f', 'null', '-'], capture_output=True, text=True).stderr
    L = json.loads(m[m.rindex('{'):m.rindex('}')+1]); print(name, f"{n/R:.1f}s loudness {L['input_i']} LUFS, true peak {L['input_tp']} dB")
def load(name):
    d = json.load(open(f'raw/{name}.json'))
    T = float(subprocess.run(['ffprobe', '-v', 'error', '-show_entries', 'format=duration', '-of', 'csv=p=0', f'out/{name}.mp4'], capture_output=True, text=True).stdout)
    return [c[0] for c in d['caps']], d['end'], np.zeros(int(T*R)), T
def fit(ts, period):
    """Puts steady beats on an exact grid, keeping them within a video frame of what is seen."""
    k = np.arange(len(ts)); off = np.median(np.array(ts) - k*period); g = off + k*period
    print('   grid error max %.0f ms' % (1000*np.abs(g-np.array(ts)).max())); return list(g)
