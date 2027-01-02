#!/usr/bin/env python3
"""Builds one narrated feature clip from a silent screen recording and a clip spec.

    python videos/tools/compose.py videos/clips/pitcher-tuner.json [--voice af_heart] [--out DIR]

A spec (see videos/clips/*.json) splits the recording into beats. Each beat has a line
of narration, and a short caption that is drawn next to the thing it talks about, not at
the top of the screen. When a line is longer than its part of the recording, the video
holds still on one frame (by default the beat's last frame, or `hold_at`) until the
line is done, so nothing is rushed. Every tap in the taps file gets a ripple where the
finger landed, moved in time with any holds. A spec can also leave parts of the
recording out with "cuts", for instance a screen that only an emulator shows.

Writes DIR/<id>.mp4, DIR/<id>.vtt (the narration as subtitles) and DIR/<id>.json (the
timings, used by assemble.py).
"""
import argparse
import json
import pathlib
import subprocess
import sys

import numpy as np
import soundfile as sf
from PIL import Image, ImageDraw, ImageFont

sys.path.insert(0, str(pathlib.Path(__file__).resolve().parent))
import narrate  # noqa: E402

ROOT = pathlib.Path(__file__).resolve().parents[2]
FONT = ROOT / "videos" / "fonts" / "Inter-SemiBold.otf"
FPS = 30
LEAD = 0.25          # seconds of picture before a line starts
TAIL = 0.45          # seconds after a line before the next beat
WIDTH = 720          # output width unless the spec sets "width"; height keeps the recording's shape
ACCENT = (122, 162, 255)
PANEL = (16, 20, 34, 235)
RIPPLE = 0.6         # seconds a tap ripple lasts
MOVES = ("drag", "scroll", "slide", "flick")  # touches drawn as a moving dot, from "... start" to "... end"


def load(spec_path):
    spec = json.loads(pathlib.Path(spec_path).read_text())
    taps = json.loads((ROOT / spec["taps"]).read_text()) if spec.get("taps") else {"events": []}
    return spec, taps


def apply_cuts(spec, taps, source, duration):
    """Leaves out the spec's "cuts", [[from, to], ...] in the recording's seconds (to may be
    past the end). Beats, holds and taps stay written in the recording's own times: they
    are moved here, and taps inside a cut are dropped. Returns the trimmed recording."""
    cuts = sorted((a, min(b, duration)) for a, b in spec.get("cuts", []))
    if not cuts:
        return spec, taps, source, duration

    def moved(t):
        shift = 0.0
        for a, b in cuts:
            if t >= b:
                shift += b - a
            elif t > a:
                return a - shift
        return t - shift

    inside = lambda t: any(a < t < b for a, b in cuts)
    spec = json.loads(json.dumps(spec))
    for beat in spec["beats"]:
        beat["at"] = moved(beat["at"])
        if "hold_at" in beat:
            beat["hold_at"] = moved(beat["hold_at"])
    taps = {**taps, "events": [{**e, "t": moved(e["t"])} for e in taps["events"] if not inside(e["t"])]}
    keep = "+".join(f"between(t,{a:.3f},{b:.3f})" for a, b in cuts)
    cache = ROOT / "videos" / ".cache" / "cuts"
    cache.mkdir(parents=True, exist_ok=True)
    out = cache / f"{spec['id']}.mp4"
    subprocess.run(["ffmpeg", "-nostdin", "-loglevel", "error", "-y", "-i", str(source), "-an", "-vf",
                    f"fps={FPS},select='not({keep})',setpts=N/{FPS}/TB", "-c:v", "libx264", "-crf", "12",
                    "-preset", "fast", str(out)], check=True)
    return spec, taps, out, probe(out)[2]


def probe(path):
    out = subprocess.run(
        ["ffprobe", "-v", "error", "-select_streams", "v:0", "-show_entries",
         "stream=width,height:format=duration", "-of", "json", str(path)],
        check=True, capture_output=True, text=True).stdout
    info = json.loads(out)
    s = info["streams"][0]
    return s["width"], s["height"], float(info["format"]["duration"])


def plan(spec, lines, duration):
    """The output timeline: for each beat, where it starts in the output, and its hold."""
    beats = spec["beats"]
    segments, t = [], 0.0
    for i, beat in enumerate(beats):
        a = beat["at"]
        b = beats[i + 1]["at"] if i + 1 < len(beats) else duration
        need = LEAD + len(lines[i]) / narrate.RATE + TAIL
        extra = max(0.0, need - (b - a))
        hold = min(max(beat.get("hold_at", b - 1.0 / FPS), a), b)
        segments.append({"a": a, "b": b, "hold": hold, "extra": extra, "start": t})
        t += (b - a) + extra
    return segments, t


def to_source(segments, t_out):
    """The recording's time shown at output time t_out."""
    for s in segments:
        length = (s["b"] - s["a"]) + s["extra"]
        if t_out < s["start"] + length or s is segments[-1]:
            local = t_out - s["start"]
            before = s["hold"] - s["a"]
            if local <= before:
                return s["a"] + local
            if local <= before + s["extra"]:
                return s["hold"]
            return min(s["b"], s["hold"] + local - before - s["extra"])
    return segments[-1]["b"]


def to_output(segments, t_src):
    """When the recording's moment t_src is shown in the output (its first showing)."""
    for s in segments:
        if t_src < s["b"] or s is segments[-1]:
            shift = s["extra"] if t_src > s["hold"] else 0.0
            return s["start"] + (t_src - s["a"]) + shift
    return 0.0


def caption_image(text, u):
    """u is the output width over 720, so captions are the same size on every clip."""
    font = ImageFont.truetype(str(FONT), round(44 * u))
    box = font.getbbox(text)
    pad_x, pad_y = round(30 * u), round(20 * u)
    w, h = box[2] - box[0] + 2 * pad_x, box[3] - box[1] + 2 * pad_y
    img = Image.new("RGBA", (w, h), (0, 0, 0, 0))
    d = ImageDraw.Draw(img)
    d.rounded_rectangle([0, 0, w - 1, h - 1], radius=h // 2, fill=PANEL, outline=ACCENT + (255,), width=max(2, round(2 * u)))
    d.text((pad_x - box[0], pad_y - box[1]), text, font=font, fill=(255, 255, 255, 255))
    return img


def place(img, anchor, size, where, gap):
    """Top-left corner for a caption next to anchor, above it unless there is no room or asked."""
    w, h = img.size
    width, height = size
    x = min(max(anchor[0] - w // 2, 16), width - w - 16)
    above = anchor[1] - gap - h
    below = anchor[1] + gap
    if where == "below" or (where != "above" and above < 60):
        y, side = below, "below"
    else:
        y, side = above, "above"
    y = min(max(y, 16), height - h - 16)
    return (x, y), side


def draw_pointer(d, anchor, pos, img, side, alpha):
    """A small triangle from the caption toward the anchor."""
    w, h = img.size
    cx = min(max(anchor[0], pos[0] + h // 2), pos[0] + w - h // 2)
    s = h // 4
    if side == "above":
        y = pos[1] + h - 2
        pts = [(cx - s, y), (cx + s, y), (cx, y + s)]
    else:
        y = pos[1] + 2
        pts = [(cx - s, y), (cx + s, y), (cx, y - s)]
    d.polygon(pts, fill=ACCENT + (int(255 * alpha),))


def fade(t, start, end, edge=0.2):
    if t < start or t > end:
        return 0.0
    return min(1.0, (t - start) / edge, (end - t) / edge)


def overlay(frame, t, captions, ripples, drags, u):
    layer = Image.new("RGBA", frame.size, (0, 0, 0, 0))
    d = ImageDraw.Draw(layer)
    for c in captions:
        a = fade(t, c["from"], c["to"])
        if a <= 0:
            continue
        img = c["img"]
        if a < 1:
            img = img.copy()
            img.putalpha(img.getchannel("A").point(lambda v: int(v * a)))
        draw_pointer(d, c["anchor"], c["pos"], img, c["side"], a)
        layer.alpha_composite(img, c["pos"])
    for r in ripples:
        k = (t - r["t"]) / RIPPLE
        if not 0 <= k <= 1:
            continue
        x, y = r["xy"]
        rad = (18 + 52 * k) * u
        a = int(230 * (1 - k))
        d.ellipse([x - rad, y - rad, x + rad, y + rad], outline=(255, 255, 255, a), width=max(3, round(3.3 * u)))
        dot = 14 * u
        d.ellipse([x - dot, y - dot, x + dot, y + dot], fill=(255, 255, 255, int(170 * (1 - k))))
    for g in drags:
        if not g["from"] - 0.15 <= t <= g["to"] + 0.3:
            continue
        k = min(1.0, max(0.0, (t - g["from"]) / max(g["to"] - g["from"], 1e-3)))
        x = g["a"][0] + (g["b"][0] - g["a"][0]) * k
        y = g["a"][1] + (g["b"][1] - g["a"][1]) * k
        dot = 16 * u
        d.line([g["a"], (x, y)], fill=(255, 255, 255, 90), width=max(4, round(5.3 * u)))
        d.ellipse([x - dot, y - dot, x + dot, y + dot], fill=(255, 255, 255, 200))
    return Image.alpha_composite(frame.convert("RGBA"), layer).convert("RGB")


def vtt_time(t):
    h, rest = divmod(t, 3600)
    m, s = divmod(rest, 60)
    return f"{int(h):02d}:{int(m):02d}:{s:06.3f}"


def build(spec_path, voice, speed, out_dir):
    spec, taps = load(spec_path)
    source = ROOT / spec["source"]
    src_w, src_h, duration = probe(source)
    spec, taps, source, duration = apply_cuts(spec, taps, source, duration)
    width = spec.get("width", WIDTH)
    scale = width / src_w
    height = round(src_h * scale / 2) * 2
    u = spec.get("ui", width / 720)  # caption and ripple size; "ui" overrides it
    cache = ROOT / "videos" / ".cache" / "tts"
    lines = [narrate.speak(b["say"], voice, speed, cache) for b in spec["beats"]]
    segments, total = plan(spec, lines, duration)

    captions = []
    for beat, seg in zip(spec["beats"], segments):
        c = beat.get("caption")
        if not c:
            continue
        img = caption_image(c["text"], u)
        anchor = (round(c["near"][0] * scale), round(c["near"][1] * scale))
        pos, side = place(img, anchor, (width, height), c.get("place"), round(40 * u))
        start = seg["start"] + c.get("delay", 0.0)
        end = seg["start"] + (seg["b"] - seg["a"]) + seg["extra"] - 0.05
        captions.append({"img": img, "anchor": anchor, "pos": pos, "side": side, "from": start, "to": end})
    ripples, drags = [], []
    events = taps["events"]
    for i, e in enumerate(events):
        at, xy = to_output(segments, e["t"]), (e["x"] * scale, e["y"] * scale)
        moving = any(w in e.get("what", "") for w in MOVES)
        if moving and e.get("what", "").endswith("end"):
            continue
        if moving and i + 1 < len(events):
            end = events[i + 1]
            drags.append({"from": at, "to": to_output(segments, end["t"]), "a": xy, "b": (end["x"] * scale, end["y"] * scale)})
        else:
            ripples.append({"t": at, "xy": xy})

    out_dir = pathlib.Path(out_dir)
    out_dir.mkdir(parents=True, exist_ok=True)
    video_tmp = out_dir / f"{spec['id']}.video.mp4"
    audio_tmp = out_dir / f"{spec['id']}.voice.wav"

    decoder = subprocess.Popen(
        ["ffmpeg", "-nostdin", "-loglevel", "error", "-i", str(source), "-vf",
         f"fps={FPS},scale={width}:{height}:flags=lanczos", "-f", "rawvideo", "-pix_fmt", "rgb24", "-"],
        stdout=subprocess.PIPE)
    encoder = subprocess.Popen(
        ["ffmpeg", "-nostdin", "-loglevel", "error", "-y", "-f", "rawvideo", "-pix_fmt", "rgb24",
         "-s", f"{width}x{height}", "-r", str(FPS), "-i", "-", "-c:v", "libx264", "-preset", "slow",
         "-crf", "22", "-pix_fmt", "yuv420p", "-movflags", "+faststart", str(video_tmp)],
        stdin=subprocess.PIPE)
    frame_bytes = width * height * 3
    current, index = None, -1
    frames = round(total * FPS)
    for n in range(frames):
        want = min(int(round(to_source(segments, n / FPS) * FPS)), round(duration * FPS) - 1)
        while index < want:
            raw = decoder.stdout.read(frame_bytes)
            if len(raw) < frame_bytes:
                break
            current, index = raw, index + 1
        frame = Image.frombytes("RGB", (width, height), current)
        encoder.stdin.write(overlay(frame, n / FPS, captions, ripples, drags, u).tobytes())
    encoder.stdin.close()
    encoder.wait()
    decoder.stdout.close()
    decoder.wait()

    voice_track = np.zeros(int(total * narrate.RATE) + narrate.RATE, dtype="float32")
    cues = []
    for beat, seg, line in zip(spec["beats"], segments, lines):
        at = seg["start"] + LEAD
        i = int(at * narrate.RATE)
        voice_track[i:i + len(line)] += line
        cues.append({"from": at, "to": at + len(line) / narrate.RATE, "text": beat["say"]})
    sf.write(audio_tmp, voice_track[:int(total * narrate.RATE)], narrate.RATE)

    out = out_dir / f"{spec['id']}.mp4"
    subprocess.run(
        ["ffmpeg", "-nostdin", "-loglevel", "error", "-y", "-i", str(video_tmp), "-i", str(audio_tmp),
         "-map", "0:v", "-map", "1:a", "-c:v", "copy", "-af", "loudnorm=I=-16:TP=-1.5:LRA=11,aresample=48000",
         "-c:a", "aac", "-b:a", "128k", "-shortest", "-movflags", "+faststart", str(out)],
        check=True)
    video_tmp.unlink()
    audio_tmp.unlink()

    (out_dir / f"{spec['id']}.vtt").write_text(
        "WEBVTT\n\n" + "\n\n".join(f"{vtt_time(c['from'])} --> {vtt_time(c['to'])}\n{c['text']}" for c in cues) + "\n")
    (out_dir / f"{spec['id']}.json").write_text(json.dumps({
        "id": spec["id"], "title": spec["title"], "summary": spec.get("summary", ""),
        "voice": voice, "speed": speed, "duration": round(total, 3), "size": [width, height],
        "narration": [{k: round(v, 3) if isinstance(v, float) else v for k, v in c.items()} for c in cues],
    }, indent=2) + "\n")
    print(f"{out.relative_to(ROOT) if out.is_relative_to(ROOT) else out}: {total:.1f} s, {width}x{height}, voice {voice}")
    return out


def main():
    p = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    p.add_argument("specs", nargs="+")
    p.add_argument("--voice", default="af_bella")
    p.add_argument("--speed", type=float, default=0.95)
    p.add_argument("--out", default=str(ROOT / "videos" / "out"))
    args = p.parse_args()
    for s in args.specs:
        build(s, args.voice, args.speed, args.out)


if __name__ == "__main__":
    main()
