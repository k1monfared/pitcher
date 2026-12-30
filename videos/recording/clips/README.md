# Feature clip scripts

These film the clips in `videos/PLAN.md` (branch `feature-videos`) on k76, from `~/patreon-media`. They use `ui.py` from the folder above.

- `film.py`: records a clip and logs every touch. `python3 clips/film.py <id> ...` then writes the video, `taps.json`, README and a check sheet (`clips/raw/check-<id>.png`).
- `setup_p.py`: imports the demo songs into pitcher.
- `pitcher.py`: the nine pitcher clips, for example `python3 clips/pitcher.py loops speed`.

The emulator runs with `-read-only`, so each boot starts clean:
1. `emulator -avd imgedt_docs -read-only -no-window -no-audio -no-boot-anim -port 5580 -memory 3072`
2. Uninstall the old ImgEdt, then install the three files in `apk/`.
3. Push the three songs in `raw/` to `/sdcard/Music`, scan the media, and set `cmd uimode night yes`.
4. `pm grant com.k1.pitcher android.permission.POST_NOTIFICATIONS`, or the first tap on play is covered by a prompt.
5. Run `setup_p.py`.

## State on 2026-12-30

- `pitcher-keep`: done.
- `pitcher-shift`: film again. The exact value box is not cleared before typing, so -150 becomes -150122 and the app goes to -1200. The rest of the take is good.
- `pitcher-snap`: film again. The slides are too slow to get past 20 cents; use faster or repeated slides that reach a semitone.
- loops, bookmarks, speed, save, library, settings: written in `pitcher.py`, never run.
- Metronome and ImgEdt: not started.
