# Feature clip scripts

These film the clips in `videos/PLAN.md` (branch `feature-videos`) on k76, from `~/patreon-media`. They use `ui.py` from the folder above.

- `boot.sh`: starts the emulator clean (`-read-only`) and puts back the apps, the songs and the settings.
- `setup_p.py` and `map1.py`: import the demo songs into pitcher and open one. `boot.sh` runs both.
- `film.py`: records a clip and logs every touch. `python3 clips/film.py <id> ...` then writes the video, `taps.json`, README and a check sheet (`clips/raw/check-<id>.png`). Where the picture stands still for longer than about two seconds, it shortens the wait.
- `pitcher.py`: the nine pitcher clips, for example `python3 clips/pitcher.py loops speed`.

The scripts for the Metronome and ImgEdt clips are on the `video-sources` branches of those repos.
