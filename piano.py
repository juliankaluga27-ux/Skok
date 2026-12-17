"""Synthesise the eight piano notes (C4-C5) used by the music course.

    python piano.py        # needs numpy and FFmpeg, writes audio/piano-0.mp3 ... piano-7.mp3

Additive model of a struck string: slightly inharmonic partials, faster decay of
the higher ones, a two-stage decay (prompt and after-sound) with a little beating
between detuned strings, and a short felt-hammer thump. The MP3 files are committed.
"""
import subprocess
import tempfile
import wave
from pathlib import Path

import numpy as np

RATE = 44100
LENGTH = 2.2
NOTES = [261.63, 293.66, 329.63, 349.23, 392.00, 440.00, 493.88, 523.25]


def note(freq, seed):
    rng = np.random.default_rng(seed)
    t = np.arange(int(RATE * LENGTH)) / RATE
    out = np.zeros_like(t)
    b = 0.00035  # string stiffness
    for n in range(1, 16):
        f = n * freq * np.sqrt(1 + b * n * n)
        if f > RATE / 2.2:
            break
        amp = (1 / n ** 1.15) * np.exp(-((n - 2.2) ** 2) / 60)
        fast, slow = 2.2 + 0.9 * n, 0.55 + 0.18 * n
        env = 0.7 * np.exp(-fast * t) + 0.3 * np.exp(-slow * t)
        detune = 1 + rng.uniform(0.0004, 0.0011)
        phase = rng.uniform(0, 2 * np.pi)
        out += amp * env * (np.sin(2 * np.pi * f * t + phase) + 0.6 * np.sin(2 * np.pi * f * detune * t + phase))
    thump = rng.standard_normal(len(t)) * np.exp(-t * 90)
    thump = np.convolve(thump, np.ones(24) / 24, mode='same')
    out += 0.25 * thump
    attack = np.minimum(1, t / 0.004)
    release = np.clip((LENGTH - t) / 0.25, 0, 1)
    out *= attack * release
    return out / np.max(np.abs(out)) * 0.85


def main():
    Path('audio').mkdir(exist_ok=True)
    for i, freq in enumerate(NOTES):
        samples = (note(freq, i) * 32767).astype('<i2')
        with tempfile.NamedTemporaryFile(suffix='.wav') as tmp:
            with wave.open(tmp.name, 'wb') as w:
                w.setnchannels(1)
                w.setsampwidth(2)
                w.setframerate(RATE)
                w.writeframes(samples.tobytes())
            subprocess.run(['ffmpeg', '-nostdin', '-v', 'error', '-y', '-i', tmp.name, '-ar', '44100',
                            '-ac', '1', '-b:a', '64k', f'audio/piano-{i}.mp3'], check=True)
        print(f'audio/piano-{i}.mp3')


if __name__ == '__main__':
    main()
