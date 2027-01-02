# pitcher-speed

Playing slower or faster without changing the pitch, then slowing down a loop to practice.

`pitcher-speed.mp4`: pitcher for Android 2.6.6. 1080x2400, 30 fps, 37.5 s, no sound track and no captions.

| Time | On screen |
|---|---|
| 1.7 s | the song plays at 1x, at +200 cents |
| 3.4 s | speed is held and slid down to 0.5x; the pitch number stays at +200 |
| 9.0 s | then up to 1.5x; still +200 |
| 15.2 s | a tap goes back to 1x |
| 17.0 s | paused |
| 18.8 s | a loop is made |
| 21.9 s | repeat is turned on |
| 23.3 s | the playhead goes to the loop |
| 25.0 s | speed is set to 0.7x |
| 28.4 s | the loop plays slowly, over and over |

`taps.json` lists every touch in the video's own pixels. A drag has an event for its start and its end, and one for each turn. Times are read from the picture where the screen was still, and are within about 0.1 s. Typed text and the Back key are not touches, so they are not listed.
