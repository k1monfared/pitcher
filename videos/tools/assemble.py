#!/usr/bin/env python3
"""Joins a few narrated feature clips into one video with music behind the voice.

    python videos/tools/assemble.py videos/posts/<post>.json [--out DIR]

A post spec names the clips (built by compose.py, found in --clips) and a music file:

    {"id": "pitcher-practice", "clips": ["pitcher-tuner", "pitcher-loops"],
     "music": "path/to/song.mp3", "music_start": 0, "music_level": -20}

The clips are joined with a short fade through black. The music starts at music_start
seconds into the song, fades in and out, sits at music_level (dB, loudness of the song
before mixing, -20 is soft) and dips by itself whenever the narration speaks, so the
words always stay clear. The result is loudness normalised to -14 LUFS, a common level
for social video. Writes DIR/<id>.mp4, DIR/<id>.vtt with the narration of every clip, and
DIR/<id>.credits.md, the music credit for the text of the page the video goes on
(taken from credits.json next to the song). The credit never goes on the video itself.
"""
import argparse
import json
import pathlib
import subprocess

ROOT = pathlib.Path(__file__).resolve().parents[2]
GAP = 0.5            # seconds of fade through black between clips


def run(cmd):
    subprocess.run(cmd, check=True)


def duration(path):
    out = subprocess.run(["ffprobe", "-v", "error", "-show_entries", "format=duration", "-of", "csv=p=0", str(path)],
                         check=True, capture_output=True, text=True).stdout
    return float(out)


def size(path):
    out = subprocess.run(["ffprobe", "-v", "error", "-select_streams", "v:0", "-show_entries", "stream=width,height",
                          "-of", "csv=p=0", str(path)], check=True, capture_output=True, text=True).stdout
    return [int(v) for v in out.strip().split(",")]


def vtt_time(t):
    h, rest = divmod(t, 3600)
    m, s = divmod(rest, 60)
    return f"{int(h):02d}:{int(m):02d}:{s:06.3f}"


def build(spec_path, clips_dir, out_dir):
    spec = json.loads(pathlib.Path(spec_path).read_text())
    clips = [pathlib.Path(clips_dir) / f"{c}.mp4" for c in spec["clips"]]
    missing = [str(c) for c in clips if not c.exists()]
    if missing:
        raise SystemExit("Build these clips first with compose.py: " + ", ".join(missing))
    music = pathlib.Path(spec["music"]).expanduser()
    if not music.is_absolute():
        music = ROOT / music
    out_dir = pathlib.Path(out_dir)
    out_dir.mkdir(parents=True, exist_ok=True)
    lengths = [duration(c) for c in clips]

    # Video: every clip is fitted, with dark bars where the shape differs, into the size of
    # the first clip (or the spec's "size"), fades in from and out to black, then they are
    # joined end to end.
    w, h = spec.get("size") or size(clips[0])
    inputs, parts = [], []
    for i, (clip, length) in enumerate(zip(clips, lengths)):
        inputs += ["-i", str(clip)]
        half = GAP / 2
        parts.append(f"[{i}:v]scale={w}:{h}:force_original_aspect_ratio=decrease:flags=lanczos,"
                     f"pad={w}:{h}:(ow-iw)/2:(oh-ih)/2:color=0x101422,fade=t=in:st=0:d={half},fade=t=out:st={length - half:.3f}:d={half},setsar=1[v{i}]")
        parts.append(f"[{i}:a]aresample=48000,aformat=channel_layouts=mono[a{i}]")
    n = len(clips)
    total = sum(lengths)
    parts.append("".join(f"[v{i}][a{i}]" for i in range(n)) + f"concat=n={n}:v=1:a=1[v][voice]")

    # Music: from music_start, looped if it is too short, faded, and ducked under the voice.
    level = spec.get("music_level", -20)
    start = spec.get("music_start", 0)
    inputs += ["-stream_loop", "-1", "-ss", str(start), "-i", str(music)]
    m = n
    parts.append("[voice]asplit=2[voice_mix][voice_key]")
    parts.append(
        f"[{m}:a]aresample=48000,aformat=channel_layouts=stereo,atrim=0:{total:.3f},"
        f"loudnorm=I={level}:TP=-6:LRA=11,"
        f"afade=t=in:st=0:d=1.5,afade=t=out:st={max(0, total - 3):.3f}:d=3[music]")
    parts.append("[music][voice_key]sidechaincompress=threshold=0.03:ratio=6:attack=40:release=500:makeup=1[bed]")
    parts.append("[voice_mix]aformat=channel_layouts=stereo[voice_st]")
    parts.append("[voice_st][bed]amix=inputs=2:duration=first:normalize=0,loudnorm=I=-14:TP=-1.5:LRA=11,aresample=48000[a]")

    out = out_dir / f"{spec['id']}.mp4"
    run(["ffmpeg", "-nostdin", "-loglevel", "error", "-y", *inputs, "-filter_complex", ";".join(parts),
         "-map", "[v]", "-map", "[a]", "-c:v", "libx264", "-preset", "slow", "-crf", "22", "-pix_fmt", "yuv420p",
         "-c:a", "aac", "-b:a", "160k", "-movflags", "+faststart", str(out)])

    cues, offset = [], 0.0
    for clip, length in zip(clips, lengths):
        timing = clip.with_suffix(".json")
        if timing.exists():
            for c in json.loads(timing.read_text())["narration"]:
                cues.append((offset + c["from"], offset + c["to"], c["text"]))
        offset += length
    (out_dir / f"{spec['id']}.vtt").write_text(
        "WEBVTT\n\n" + "\n\n".join(f"{vtt_time(a)} --> {vtt_time(b)}\n{t}" for a, b, t in cues) + "\n")
    credits = music.parent / "credits.json"
    info = json.loads(credits.read_text()).get(music.name) if credits.exists() else None
    if info:
        line = (f"Music: \"{info['title']}\" by {info['artist']}, from {info['album']} ({info['source']}), "
                f"{info['licence']} ({info['licence_url']}).")
    else:
        line = f"Music: {music.name}. Add its title, artist and licence to {credits} to credit it."
    (out_dir / f"{spec['id']}.credits.md").write_text(line + "\n")
    print(f"{out}: {total:.1f} s from {n} clips, music {music.name} at {level} dB before ducking")
    print(line)
    return out


def main():
    p = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    p.add_argument("posts", nargs="+")
    p.add_argument("--clips", default=str(ROOT / "site" / "wiki" / "clips"))
    p.add_argument("--out", default=str(ROOT / "videos" / "out"))
    args = p.parse_args()
    for post in args.posts:
        build(post, args.clips, args.out)


if __name__ == "__main__":
    main()
