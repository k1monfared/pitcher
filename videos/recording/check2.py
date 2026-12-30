from chk import au,onsets
import numpy as np
def c(n,f,vis):
    o=onsets(au(n),f); d=[(o[np.abs(o-v).argmin()]-v)*1000 for v in vis]; print(n,f,'beats',len(vis),'median %.0f worst %.0f ms'%(np.median(d),max(d,key=abs)))
c('metronome-6-seven-eight',1000,[22.57,24.53,26.53,28.53,30.50,32.53,34.53,36.53,38.53]); c('metronome-6-seven-eight',1250,[23.37,23.97,25.40,25.97,27.37,27.97,29.37,29.97,33.37,33.97])
c('metronome-6-seven-eight',2700,[43.20,45.20,47.20,49.17,51.17]); c('metronome-6-seven-eight',2100,[44.03,44.63,46.07,46.63,48.07,48.63,50.03,50.60])
c('metronome-9-watch-settings',2700,[36.57,38.73,40.90]); c('metronome-10-land-on-the-beat',2700,[2.87,5.03,7.2,9.4,11.57,13.77,15.93,18.1,20.3,22.5])
c('metronome-10-land-on-the-beat',1000,[5.17,7.33]+[38.07,46.0,48.63,51.27,53.83])
