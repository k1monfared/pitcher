# pitcher-loops

Loops: drag above the wave to mark parts of a song, adjust an edge, and repeat all of them or just one.

`pitcher-loops.mp4`: pitcher for Android 2.6.6. 1080x2400, 30 fps, 39.2 s, no sound track and no captions.

| Time | On screen |
|---|---|
| 1.7 s | a finger drags along the lane above the wave and makes a loop |
| 4.5 s | its right edge is dragged to make it longer |
| 7.1 s | a second loop |
| 9.9 s | a tap selects the first loop, which gets a white outline |
| 11.6 s | repeat is set to all loops |
| 13.3 s | the playhead jumps to the first loop |
| 15.1 s | the two loops play in turn, first one, then the other, and round again |
| 27.1 s | repeat is set to one loop, and it plays over and over |
| 35.2 s | paused |
| 37.0 s | repeat is off |

`taps.json` lists every touch in the video's own pixels. A drag has an event for its start and its end, and one for each turn. Times are read from the picture where the screen was still, and are within about 0.1 s. Typed text and the Back key are not touches, so they are not listed.
