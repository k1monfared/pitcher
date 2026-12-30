# Feature clip plan, all three apps

One clip per feature, 20 to 45 seconds once narrated. Each needs a **source**: a silent,
caption-free screen recording of just that feature, plus `taps.json` (every tap and drag:
`{"t", "x", "y", "what"}` in the video's own pixels, with `width` and `height`), and a short
README with a "time: what is on screen" table like `sources/pitcher-tuner/README.md`.
Sources go to the `video-sources` branch of each app's repo, under `videos/sources/<id>/`.
Cut them from the existing raw recordings where a clean stretch exists; film only what is
missing. Leave a second or so of stillness before each tap, so narration can lead it.

Narration, captions and assembly happen afterwards from `clips/<id>.json` (see README.md).

## pitcher (Android 2.6.6)

| id | Shows | Variations to include |
|---|---|---|
| pitcher-shift | Slide the pitch up and down while the song plays; a flick coasts; step buttons +1/+10/+100 and -1/-10/-100 | Tap the number and type a value; double-tap to go back to 0 |
| pitcher-snap | Snap on: 20-cent steps pulling to semitones; the interval named above the number | Snap off again |
| pitcher-tuner | Done (`sources/pitcher-tuner/`) | |
| pitcher-keep | Shift, tap the dashed "tap to keep" pill, switch between kept pitches and original | Hold a pitch: rename, then remove |
| pitcher-loops | Drag the lane above the wave to make a loop, drag an edge, tap to select, repeat button off / all loops / this loop | Two loops playing in turn |
| pitcher-bookmarks | Tap bookmark at the playhead, name it, tap the pin to jump, drag a pin | Open "loops & bookmarks" and turn a loop off |
| pitcher-speed | Hold speed and slide to 0.5x, then 1.5x; tap to go back to 1x; pitch number unchanged | Slow a loop down |
| pitcher-save | Tap the playing kept pitch, file sheet: name, format knob, folder, "At the current speed", "Only the enabled loops", Save, "Saved" | Share from the sheet |
| pitcher-library | Library: Import a file, open it; More menu: Share song package / Save song package | Delete asks first ("Keep") |
| pitcher-settings | Settings: Keep screen on, Haptics, Storage and Clear background renders, Saves folder, Replay the tour | |

## Metronome (phone app, add-on, Garmin watch)

| id | Shows | Variations |
|---|---|---|
| metronome-tempo | Slider, -10/-5/-1/+1/+5/+10, tap the number to type an exact tempo | |
| metronome-beats | Minus/plus beats, tap circles: accent, normal, silent; nine or more beats wrap to two rows | 7/8 as 3+2+2 (accents on 1, 4, 6), playing |
| metronome-sound-vibrate | Sound on, pick accent and normal tones (preview plays on close), Vibrate on with 25/50/75/100% | Sound off, vibration only |
| metronome-lights | Circles, Screen and Light buttons while playing; Light cycles off, all beats, accent | |
| metronome-land-on-the-beat | While playing, the four -20/-5/+5/+20 ms buttons, ideally against a song | |
| metronome-presets | Save from the bottom bar, Presets tab, More: load, share, rename, delete; Import/Export/Share | |
| metronome-settings | Vibration method and Test vibration, Vibration help, Keep the screen on, Dimmed, Lights colors and flash length, Backup | Garmin watch section without the add-on (model search) |
| metronome-watch | Watch app on a touch watch: tap to start/stop, drag tempo with a flick, tap beat-count halves, tap dots | A button-only watch: focus box with UP/DOWN/START |
| metronome-watch-settings | Feedback, primary and secondary beep, vibration strength, tempo step, Water mode | |
| metronome-together | With the add-on: Watch tab, Watch follows the phone, Send, Phone / Watch / Phone and watch play buttons | |

## ImgEdt (0.6.0)

| id | Shows | Variations |
|---|---|---|
| imgedt-gallery | The three views (Browse, Albums, All photos), pinch for 2 to 6 across, the date handle, the marks on thumbnails | |
| imgedt-several | Pick several photos, action bar, move and delete | Picking inside the editor |
| imgedt-together | Edit several photos together; copy and paste edits | |
| imgedt-adjust | Sliders (exposure, contrast, warmth...), hold to compare, reset the tab | Shadow and highlight tints |
| imgedt-curves | Curves for all channels, then red only | |
| imgedt-blur | Radial blur: place, pinch, then linear: twist | |
| imgedt-crop | Crop, rotate, turn and flip | Straighten with Auto |
| imgedt-perspective | Fix perspective of a page photographed at an angle, corners | |
| imgedt-draw | Draw with a few colors and sizes, undo | |
| imgedt-text-stickers | Text, stickers and shapes; move and resize them | |
| imgedt-history | Undo and redo across sessions, original kept, save a copy | |
| imgedt-captions | Add a caption, where it shows | |
| imgedt-metadata | One photo's metadata, then several; delete or scramble location | |
| imgedt-backup | Settings: backup export and import, Media management, replay the tour | |

Patreon videos are then assembled from three to five of these per post, with music behind
the narration (`tools/assemble.py`, still to come).
