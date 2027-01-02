# pitcher-save

Saving a kept pitch as a file: name, format, folder, speed and loops, then sharing it.

`pitcher-save.mp4`: pitcher for Android 2.6.6. 1080x2400, 30 fps, 43.0 s, no sound track and no captions.

| Time | On screen |
|---|---|
| 3.7 s | the pitch that is playing is tapped and "Save as a file" opens |
| 6.0 s | the file name is tapped |
| 11.0 s | a new name is typed |
| 15.4 s | the format knob is rolled from m4a to mp3 |
| 18.2 s | the rest of the sheet |
| 22.5 s | the file will keep the practice speed |
| 24.7 s | and hold only the loop |
| 26.7 s | the folder can be changed: the system folder picker opens |
| 33.7 s | back to the sheet |
| 35.4 s | the file is saved, and the button reads Saved |
| 40.0 s | Share offers the file to other apps |

`taps.json` lists every touch in the video's own pixels. A drag has an event for its start and its end, and one for each turn. Times are read from the picture where the screen was still, and are within about 0.1 s. Typed text and the Back key are not touches, so they are not listed.
