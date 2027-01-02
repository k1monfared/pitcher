# pitcher-keep

Keeping pitches: save the ones you like as pills, switch between them and the original, rename one and remove one.

`pitcher-keep.mp4`: pitcher for Android 2.6.6. 1080x2400, 30 fps, 35.3 s, no sound track and no captions.

| Time | On screen |
|---|---|
| 1.8 s | the pitch goes up a semitone |
| 2.8 s | and another: +200 cents, with a dashed "tap to keep" pill |
| 5.1 s | the pill turns solid: +200c is kept |
| 6.8 s | a different pitch: +100, ... |
| 8.3 s | ... down to -200 |
| 10.5 s | -200c is kept too |
| 12.2 s | back to the original pitch |
| 14.3 s | to +200 |
| 16.4 s | and to -200, one tap each |
| 18.5 s | holding a pill opens its menu |
| 21.7 s | rename is chosen |
| 24.5 s | a name is typed: Singer |
| 27.8 s | the pill now reads Singer, +200c |
| 30.0 s | the other pill is held |
| 33.1 s | and removed |

`taps.json` lists every touch in the video's own pixels. A drag has an event for its start and its end, and one for each turn. Times are read from the picture where the screen was still, and are within about 0.1 s. Typed text and the Back key are not touches, so they are not listed.
