import numpy as np, wave, subprocess
from chk import au,R
subprocess.run(['ffmpeg','-loglevel','error','-y','-i','raw/Quiet Morning.mp3','-ac','1','-ar',str(R),'-c:a','pcm_s16le','raw/qmc.wav']); w=wave.open('raw/qmc.wav'); s=np.frombuffer(w.readframes(w.getnframes()),np.int16)/32768; x=au('pitcher-4-loops'); k=len(s)/R/41.7
for t,v in ((49.4,11.2),(53,24.9),(55,26.6),(58.2,10.4),(62.2,10.2),(66.6,9.8)):
    y=x[int(t*R):int((t+1)*R)]; n=1<<21; c=np.fft.irfft(np.fft.rfft(s,n)*np.conj(np.fft.rfft(y,n))); p=c[:len(s)].argmax()/R; print(f'at {t}s: playhead {v*k:.2f}, sound {p:.2f}')
