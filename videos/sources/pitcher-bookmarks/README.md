# pitcher-bookmarks

Bookmarks: mark a spot, name it, jump back to it and move it. Then the "loops & bookmarks" list.

`pitcher-bookmarks.mp4`: pitcher for Android 2.6.6. 1080x2400, 30 fps, 26.8 s, no sound track and no captions.

| Time | On screen |
|---|---|
| 1.7 s | a gold pin appears at the playhead |
| 3.5 s | holding the pin opens its menu |
| 6.6 s | rename is chosen |
| 9.5 s | a name is typed: Solo |
| 12.1 s | the bookmark is named |
| 13.9 s | the playhead jumps somewhere else |
| 15.7 s | a tap on the pin brings it back |
| 17.4 s | the pin is held, then dragged to a new spot |
| 20.6 s | the list of loops and bookmarks opens |
| 22.8 s | the loop is turned off |
| 24.6 s | the sheet closes; the loop is grey on the lane |

`taps.json` lists every touch in the video's own pixels. A drag has an event for its start and its end, and one for each turn. Times are read from the picture where the screen was still, and are within about 0.1 s. Typed text and the Back key are not touches, so they are not listed.
