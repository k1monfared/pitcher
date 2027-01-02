# pitcher-snap

Snap: the pitch moves in 20 cent steps and settles on whole semitones, with the interval named above the number.

`pitcher-snap.mp4`: pitcher for Android 2.6.6. 1080x2400, 30 fps, 22.8 s, no sound track and no captions.

| Time | On screen |
|---|---|
| 1.7 s | the song starts, with snap off |
| 3.4 s | without snap the pitch moves one cent at a time |
| 6.7 s | snap is turned on and the number jumps to the nearest step |
| 8.5 s | the number climbs in 20 cent steps and catches on whole semitones; the interval is named above it |
| 11.4 s | another slide, further up |
| 14.4 s | the same going down |
| 17.2 s | snap is turned off |
| 19.0 s | the pitch moves freely again |

`taps.json` lists every touch in the video's own pixels. A drag has an event for its start and its end, and one for each turn. Times are read from the picture where the screen was still, and are within about 0.1 s. Typed text and the Back key are not touches, so they are not listed.
