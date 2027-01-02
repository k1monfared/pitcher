"""Text to speech for the feature clips, with Kokoro-82M (Apache-2.0) through kokoro-onnx.

Each line is cached by its text, voice and speed, so a clip can be rebuilt without
speaking every line again. The model files are not in the repo: see videos/README.md.
"""
import hashlib
import json
import os
import pathlib

import numpy as np
import soundfile as sf

MODEL_DIR = pathlib.Path(os.environ.get("KOKORO_DIR", pathlib.Path.home() / ".cache" / "kokoro"))
MODEL = MODEL_DIR / "kokoro-v1.0.onnx"
VOICES = MODEL_DIR / "voices-v1.0.bin"
RATE = 24000

_engine = None


def engine():
    global _engine
    if _engine is None:
        from kokoro_onnx import Kokoro
        if not MODEL.exists() or not VOICES.exists():
            raise SystemExit(f"Kokoro model files not found in {MODEL_DIR}. See videos/README.md.")
        _engine = Kokoro(str(MODEL), str(VOICES))
    return _engine


def speak(text, voice, speed, cache_dir):
    """Mono float32 samples at RATE for one line, from the cache when it has them."""
    key = hashlib.sha1(json.dumps([text, voice, speed]).encode()).hexdigest()[:16]
    cache = pathlib.Path(cache_dir) / f"{voice}-{key}.wav"
    if cache.exists():
        samples, rate = sf.read(cache, dtype="float32")
        assert rate == RATE
        return samples
    lang = "en-gb" if voice.startswith("b") else "en-us"
    samples, rate = engine().create(text, voice=voice, speed=speed, lang=lang)
    assert rate == RATE
    samples = trim(np.asarray(samples, dtype="float32"))
    cache.parent.mkdir(parents=True, exist_ok=True)
    sf.write(cache, samples, RATE)
    return samples


def trim(samples, floor=0.004):
    """Cut the near silence the model leaves before and after a line."""
    loud = np.flatnonzero(np.abs(samples) > floor)
    if not len(loud):
        return samples
    pad = int(0.03 * RATE)
    return samples[max(0, loud[0] - pad):loud[-1] + pad]
