# pitcher-shift

Changing the pitch of a song while it plays: sliding, flicking, the step buttons and typing an exact number.

`pitcher-shift.mp4`: pitcher for Android 2.6.6. 1080x2400, 30 fps, 32.4 s, no sound track and no captions.

| Time | On screen |
|---|---|
| 1.7 s | the song starts, at +0 cents |
| 3.4 s | a finger slides up and the pitch rises |
| 7.1 s | it slides down and the pitch falls |
| 10.5 s | a quick flick: the number keeps going for a moment after the finger lifts |
| 14.7 s | the step buttons: down 100 cents, one semitone |
| 16.5 s | up 10 cents |
| 18.2 s | up 1 cent |
| 20.0 s | the number is tapped and a box opens for an exact value |
| 26.2 s | -150 is typed |
| 27.9 s | the song moves to exactly -150 cents |
| 30.0 s | a double tap on the number takes it back to +0 |

`taps.json` lists every touch in the video's own pixels. A drag has an event for its start and its end, and one for each turn. Times are read from the picture where the screen was still, and are within about 0.1 s. Typed text and the Back key are not touches, so they are not listed.
