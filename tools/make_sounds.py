#!/usr/bin/env python3
"""Generate the droid's sound files from scratch.

Every sound is synthesized here: short tones with fast pitch slides, grouped
into "words". The output is original, so it ships under the repo's license.

    pip install numpy lameenc
    python tools/make_sounds.py            # writes sounds/*.mp3
    python tools/make_sounds.py --wav      # also writes .wav files to preview

A fixed seed per slot keeps the output the same on every run. Change a seed
to get a new take of that sound.
"""

import argparse
import wave
from dataclasses import dataclass
from pathlib import Path

import lameenc
import numpy as np

RATE = 44100
FADE_S = 0.006  # per-note fade in/out, long enough to avoid clicks


@dataclass
class Mood:
    """How a slot's chatter sounds."""

    lo: float                  # pitch range in Hz
    hi: float
    note_ms: tuple             # note length range
    gap_ms: tuple              # gap between notes in a word
    notes: tuple               # notes per word
    word_gap_ms: tuple         # gap between words
    slide: str                 # "up", "down" or "any"
    slide_amount: tuple        # pitch change across one note, as a ratio
    warble_hz: tuple = (0, 0)  # vibrato rate; 0 means none
    warble_depth: float = 0.0  # vibrato depth, as a fraction of pitch
    buzz: float = 0.15         # 0 is a pure sine, higher is brighter
    seconds: float = 1.0       # target length


MOODS = {
    "chatter": Mood(1000, 3200, (45, 120), (10, 35), (3, 7), (90, 180),
                    "any", (1.2, 1.9), (0, 22), 0.03),
    "acknowledged": Mood(1600, 3000, (50, 90), (15, 30), (3, 4), (120, 160),
                         "up", (1.3, 1.8), seconds=0.6),
    "excited": Mood(1800, 4000, (35, 70), (6, 18), (5, 8), (50, 90),
                    "up", (1.3, 2.2), (18, 30), 0.06, 0.2),
    "worried": Mood(900, 2200, (100, 170), (25, 50), (3, 5), (140, 220),
                    "down", (1.4, 2.0), (6, 9), 0.035, 0.1),
    "shout": Mood(1200, 3600, (60, 140), (8, 20), (4, 6), (60, 100),
                  "down", (1.8, 2.8), (0, 12), 0.02, 0.35),
    "screaming": Mood(2200, 4200, (180, 320), (10, 25), (3, 5), (30, 60),
                      "any", (1.6, 2.5), (22, 32), 0.09, 0.3),
}

# Slot numbers match the files on the sound board, so the play order is kept.
SLOTS = [
    ("001_droid_screaming", "screaming", 1.6, 101),
    ("002_droid", "chatter", 1.0, 102),
    ("004", "chatter", 0.9, 104),
    ("007_droid", "chatter", 1.15, 107),
    ("008_droid_excited", "excited", 1.0, 108),
    ("009_droid_shout", "shout", 1.6, 109),
    ("010_droid_worried", "worried", 1.15, 110),
    ("011_droid", "chatter", 3.0, 111),
    ("012_droid", "chatter", 0.6, 112),
    ("013_droid", "chatter", 1.3, 113),
    ("014_droid", "chatter", 4.2, 114),
    ("015_droid_acknowledged", "acknowledged", 1.3, 115),
]


def silence(ms):
    return np.zeros(int(RATE * ms / 1000))


def note(rng, mood):
    """One tone that slides between two pitches, with optional warble."""
    dur = rng.uniform(*mood.note_ms) / 1000
    n = int(RATE * dur)
    start = rng.uniform(mood.lo, mood.hi)
    ratio = rng.uniform(*mood.slide_amount)
    direction = mood.slide if mood.slide != "any" else rng.choice(["up", "down"])
    end = start * ratio if direction == "up" else start / ratio
    end = float(np.clip(end, mood.lo * 0.7, mood.hi * 1.2))

    # Exponential glide sounds more natural than linear for pitch.
    t = np.linspace(0, 1, n)
    curve = rng.uniform(0.6, 1.8)
    freq = start * (end / start) ** (t ** curve)
    if mood.warble_hz[1] > 0:
        rate = rng.uniform(*mood.warble_hz)
        freq *= 1 + mood.warble_depth * np.sin(2 * np.pi * rate * t * dur)

    phase = 2 * np.pi * np.cumsum(freq) / RATE
    tone = np.sin(phase) + mood.buzz * np.sin(2 * phase) + mood.buzz * 0.5 * np.sin(3 * phase)

    fade = min(int(RATE * FADE_S), n // 2)
    env = np.ones(n)
    ramp = 0.5 - 0.5 * np.cos(np.linspace(0, np.pi, fade))
    env[:fade], env[-fade:] = ramp, ramp[::-1]
    return tone * env * rng.uniform(0.75, 1.0)


def word(rng, mood):
    parts = []
    for _ in range(rng.integers(mood.notes[0], mood.notes[1] + 1)):
        parts += [note(rng, mood), silence(rng.uniform(*mood.gap_ms))]
    return np.concatenate(parts[:-1])


def phrase(rng, mood):
    """Words separated by pauses until the target length is reached."""
    target = int(RATE * mood.seconds)
    parts, length = [silence(20)], 0
    for _ in range(50):
        w = word(rng, mood)
        if length and length + len(w) > target:
            continue  # too long to fit; try a shorter word
        gap = silence(rng.uniform(*mood.word_gap_ms))
        parts += [w, gap]
        length += len(w) + len(gap)
        if length > target * 0.85:
            break
    audio = np.concatenate(parts[:-1] + [silence(40)])
    return 0.89 * audio / np.max(np.abs(audio))  # peak at about -1 dBFS


def to_pcm(audio):
    return (audio * 32767).astype("<i2").tobytes()


def write_mp3(path, pcm):
    enc = lameenc.Encoder()
    enc.set_bit_rate(96)
    enc.set_in_sample_rate(RATE)
    enc.set_channels(1)
    enc.set_quality(2)
    path.write_bytes(enc.encode(pcm) + enc.flush())


def write_wav(path, pcm):
    with wave.open(str(path), "wb") as w:
        w.setnchannels(1)
        w.setsampwidth(2)
        w.setframerate(RATE)
        w.writeframes(pcm)


def main():
    parser = argparse.ArgumentParser(description=__doc__.splitlines()[0])
    default_out = Path(__file__).resolve().parent.parent / "sounds"
    parser.add_argument("--out", type=Path, default=default_out)
    parser.add_argument("--wav", action="store_true", help="also write .wav previews")
    args = parser.parse_args()
    args.out.mkdir(parents=True, exist_ok=True)

    for name, mood_name, seconds, seed in SLOTS:
        mood = Mood(**{**MOODS[mood_name].__dict__, "seconds": seconds})
        pcm = to_pcm(phrase(np.random.default_rng(seed), mood))
        write_mp3(args.out / f"{name}.mp3", pcm)
        if args.wav:
            write_wav(args.out / f"{name}.wav", pcm)
        print(f"{name}.mp3  {mood_name:<12} {len(pcm) / 2 / RATE:.2f} s")


if __name__ == "__main__":
    main()
