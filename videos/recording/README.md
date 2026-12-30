# Recording scripts

The scripts that filmed the app videos for pitcher, Metronome and ImgEdt on 29 December 2026. They are kept as they were used, as a reference: paths are fixed, screen positions are for one emulator, and many files are one-off probes.

## Machines

- **k76** (Linux) ran everything in this folder, from `~/patreon-media`. It had the Android emulator, the Garmin simulator and ffmpeg.
- **m1** (Mac) was where the scripts were written and copied from. `m1/` holds the files that were only there, or differed there.

Setup on k76:
- Android emulator 36.4.10, device `imgedt_docs`, Android 35, 1080x2400, reached by adb as `emulator-5580`.
- Apps: `pitcher-android-v2.6.6.apk`, `ImgEdt-v0.6.0.apk` and `metronome-release.apk`, plus a patched Metronome for the watch videos (see `patch2.py`).
- Garmin: Connect IQ SDK 9.3.1, simulating a `fenix847mm`, on the X display `:9`.
- Python 3.12 with Pillow, numpy and python-xlib, and ImageMagick.

## How a video is made

1. A filming script imports `rec.py`, starts `screenrecord` in the emulator, taps through the app, and notes when each caption starts. This gives `raw/<name>.mp4`, with no captions or sound, and `raw/<name>.json`.
2. `compose()` in `rec.py` draws the frame, captions and end card into `out/<name>.mp4`.
3. The `snd*.py` scripts make a sound track from the timings and write `snd/<name>.mp4`.
4. `st.py` or `stills.py` saves stills, and `m1/pics.sh` copies the chosen ones to the Mac.

For footage without captions, take `raw/<name>.mp4` from step 1. `videos/sources/` has clips made that way.

## Shared code

| File | What it does |
|---|---|
| `ui.py` | adb helpers: read the screen, find text, tap, wait, screenshot |
| `rec.py` | records the screen, notes caption times, composes the captioned video; swipe, drag, hold and type helpers |
| `watch.py` | the same for the Garmin simulator: mouse clicks and drags on display `:9`, and recording it; run by itself, it films `metronome-3-watch` |
| `dual.py` | films phone and watch together on one clock; makes `metronome-5-connector` |
| `pinch.py` | two-finger pinch in the emulator |

## Filming

| File | What it does |
|---|---|
| `song.py` | synthesizes the demo song, `song2.wav` |
| `pit1.py`, `pit2.py`, `pit3.py` | `pitcher-1-intro`, `pitcher-2-features` (with the tuner), `pitcher-3-tips` |
| `pitcher1.py` | first version of `pit1.py` |
| `pit45.py`, `pit4b.py` | `pitcher-4-loops` and `pitcher-5-library-settings`; `pit4b.py` is the later version |
| `met.py`, `met2.py` | Metronome phone videos: the early ones, then settings and watch setup |
| `seven.py` | `metronome-6-seven-eight` |
| `land.py` | `metronome-10-land-on-the-beat` |
| `wset.py` | `metronome-9-watch-settings` |
| `ie.py` | ImgEdt videos 1 to 5, and helpers for the later ones |
| `img67.py` | `imgedt-6-together` and `imgedt-7-text-stickers` |
| `img8.py` | `imgedt-8-settings` |
| `q.sh`, `q2.sh`, `q3.sh` | run the last ImgEdt scripts one at a time, with a lock on the emulator |
| `stopq.py`, `stopmine.py` | stop filming scripts that are still running |

## Phone and watch link

| File | What it does |
|---|---|
| `relay.py` | passes messages between the phone app in the emulator and the watch app in the simulator |
| `RelayLink.kt` | the phone side of that link, put into the Metronome add-on for filming only |
| `patch.py`, `patch2.py` | edit a copy of the Metronome source: extra logging, then the relay link on both sides |
| `link1.py` to `link9.py`, `fix1.py` | step by step attempts at connecting the two simulators |
| `simstart.sh`, `wreset.sh` | start the Garmin simulator with the watch app; restart only the watch app |
| `simmenu.py`, `simmenu2.py` | click through the simulator's menus |
| `water.py` | try out Water mode on the watch |

## Sound

| File | What it does |
|---|---|
| `snd.py` | the instruments, the app's clicks and the mixing; adds the sound to a video |
| `snd1.py` | sound for the first set of videos |
| `snd2.py`, `snd3.py` | sound for the later Metronome videos, lined up with the beats on screen |
| `snd4.py` | sound for `pitcher-4-loops` and `pitcher-5-library-settings` |
| `snd5.py` | background music for any one video, by name |

## Checks and stills

| File | What it does |
|---|---|
| `scan.py`, `ring.py` | find when beats light up, frame by frame |
| `head.py`, `ph.py` | follow pitcher's playhead and pitch number, frame by frame |
| `chk.py`, `check.py`, `check2.py`, `chkp.py` | compare the sound with the picture: beat times, pitch shift, song position |
| `st.py`, `stills.py` | save a still at each caption |

## Probes

These find where things are on screen, or put the app in a known state. They made no video.

| File | App |
|---|---|
| `pit_a.py`, `pit_b.py`, `map2.py`, `pmap.py`, `pset.py`, `pr.py`, `dbg.py` | pitcher |
| `pimp.py`, `pimp2.py`, `pimp3.py` | pitcher, importing the demo songs |
| `met_map.py` | Metronome |
| `ie_map.py`, `ie_map2.py`, `ie_map3.py`, `imap.py`, `imap2.py` | ImgEdt |
| `mapall.py` | Metronome and pitcher settings, for the later videos |
| `mapb.py`, `mapc.py` | pitcher and ImgEdt, for the later videos |

## Other folders

- `raw/`: caption times of each recording (`.json`) and measurements from the checks (`.txt`)
- `logs/`: output of the runs on k76
- `m1/`:
  - `pics.sh` copies chosen stills from k76
  - `preh.py` is a pitcher probe for loops and renaming
  - `check.py` is `check.py` changed so it can be imported
  - `done.txt` lists the later videos, and `sums.txt` has the length and checksum of each finished one

## Left out

- All video, image and sound files, the apps and other builds.
- `simkey.der`, the signing key for the watch build. Make your own to rebuild it.
- `log.py` from m1, which only updated private notes for the posts.
- Empty files, and lock and process id files.
