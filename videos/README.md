# Feature videos

Short narrated clips, one per feature, for the wiki and for Patreon posts. Each clip is
built from a silent screen recording and a small spec, so the words, the voice and the
captions can change without filming again.

| Path | What it is |
|---|---|
| `clips/<id>.json` | One clip: the recording it uses, and its beats. Each beat has a line to say (`say`), a short caption with the point it sits next to (`caption.near`, in the recording's pixels), and optionally where to hold the picture while the line is spoken (`hold_at`). |
| `sources/<id>/` | The silent recording (`.mp4`, no captions) and `taps.json`, every tap and drag with its time and position. |
| `tools/compose.py` | Builds a clip: speaks each line, holds the picture where a line is longer than the action, draws the captions next to the action and a ripple where each tap lands, and mixes the voice in. Writes `<id>.mp4`, `<id>.vtt` (the narration as subtitles) and `<id>.json` (timings). |
| `tools/narrate.py` | Text to speech with Kokoro-82M, cached by line. |
| `tools/assemble.py` | Joins a few clips into one Patreon video: fades through black between clips, a song underneath that fades in and out and dips by itself while the voice speaks, loudness at -14 LUFS, and one `.vtt` for the whole video. |
| `posts/<id>.json` | One assembled video: which clips, which song, where in the song to start and how loud. |
| `PLAN.md` | The list of clips for pitcher, Metronome and ImgEdt. |
| `../site/wiki/clips/` | Built clips (`.mp4`, `.vtt` subtitles, `.json` timings), shown on the guide pages. |
| `fonts/` | Inter SemiBold for the captions (SIL Open Font License, see `Inter-LICENSE.txt`). |

`sources/` comes from the `video-sources` branch, where `videos/recording/` holds the scripts
that drove the emulator and recorded the screen on k76.

## Voice

The narration uses [Kokoro-82M](https://github.com/hexgrad/kokoro), voice `af_bella` by default,
through [kokoro-onnx](https://github.com/thewh1teagle/kokoro-onnx). The model and its voices are
Apache-2.0, so the clips can be used anywhere, Patreon included. kokoro-onnx is MIT.
Other voices are a flag away: `--voice af_heart`, `--voice bf_emma`.

## Build a clip

Needs Python 3.10 or newer and ffmpeg.

```bash
python3 -m venv ~/.venvs/videos
~/.venvs/videos/bin/pip install kokoro-onnx soundfile pillow numpy
mkdir -p ~/.cache/kokoro && cd ~/.cache/kokoro
curl -LO https://github.com/thewh1teagle/kokoro-onnx/releases/download/model-files-v1.0/kokoro-v1.0.onnx
curl -LO https://github.com/thewh1teagle/kokoro-onnx/releases/download/model-files-v1.0/voices-v1.0.bin
cd -   # back to the repo root
~/.venvs/videos/bin/python videos/tools/compose.py videos/clips/pitcher-tuner.json --out site/wiki/clips
```

The clip lands in `videos/out/` (ignored by git). Set `KOKORO_DIR` to keep the model files
somewhere else. The first build of a line takes a second or two; later builds reuse
`videos/.cache/tts/`.

## Assemble a Patreon video

Put the song somewhere (for example `videos/music/`, which git ignores) and point a post at it:

```bash
~/.venvs/videos/bin/python videos/tools/assemble.py videos/posts/pitcher-tuner-demo.json --clips site/wiki/clips
```

The music has to be yours to use on Patreon: your own, or a track whose licence allows it.
Tested with a synthetic chord pad: the voice measured about -15 dB and the music about -22 dB
in a gap between lines, and the whole video came out at -14.1 LUFS.
