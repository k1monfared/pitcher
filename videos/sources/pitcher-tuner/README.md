# pitcher-tuner

`pitcher-tuner.mp4`: the tuner feature of pitcher for Android 2.6.6. 1080x2400, 30 fps, 17.8 s, no sound track and no captions.

It is the first 17.8 s of the untouched screen recording behind `pitcher-2-features` (`~/patreon-media/raw/pitcher-2-features.mp4` on k76, filmed by `videos/recording/pit2.py`), re-encoded to a steady 30 fps. Times are the same as in the original.

| Time | On screen |
|---|---|
| 1.5 s | the tuner opens |
| 3.7 s | "detect at playhead" is tapped; by 5 s it shows A4+1, which is A4 plus 1 cent |
| 7.0 s | the target note is tapped and the keyboard opens |
| about 10 s | B4 appears and the keyboard closes; the interval reads 199.0 cents, up a major second |
| 12.0 s | the sheet is dragged up to show the button |
| 13.2 s | "Apply to slider" is tapped; by 13.5 s the song is at +199 cents |

`taps.json` lists every touch in the video's own pixels. The drag has two events, its start and its end. Times are read from the first frame that reacts, so the finger landed up to about 0.05 s earlier. "B4" was sent as text, not tapped on the keyboard, and the keyboard was closed with the Back key, so neither is in the list.

The song is paused at 0:00 throughout, so the change of pitch is seen here, not heard.
