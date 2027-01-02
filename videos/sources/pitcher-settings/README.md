# pitcher-settings

The settings: screen, vibration, storage, where files are saved, and the guided tour.

`pitcher-settings.mp4`: pitcher for Android 2.6.6. 1080x2400, 30 fps, 25.4 s, no sound track and no captions.

| Time | On screen |
|---|---|
| 1.6 s | the settings open |
| 4.1 s | Keep screen on is switched |
| 5.5 s | and switched back |
| 7.1 s | Haptics, the small vibrations, are switched off |
| 8.5 s | and on |
| 9.5 s | Storage, with the button that clears background renders (greyed out, see below) |
| 10.2 s | Saves: the folder for saved files |
| 13.8 s | the folder picker opens |
| 20.7 s | back in the settings |
| 22.4 s | the tour starts again |

`taps.json` lists every touch in the video's own pixels. A drag has an event for its start and its end, and one for each turn. Times are read from the picture where the screen was still, and are within about 0.1 s. Typed text and the Back key are not touches, so they are not listed.

"Clear background renders" is not pressed. In pitcher 2.6.6 the Storage sizes always read 0 B, so the button stays greyed out: nothing in the app calls refreshStorage(), which measures them.
