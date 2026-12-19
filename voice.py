"""Record the English sentences with the Kokoro neural voice (Apache 2.0, offline).

    pip install kokoro-onnx soundfile
    python voice.py MODEL_DIR        # MODEL_DIR holds kokoro-v1.0.onnx and voices-v1.0.bin

Files are named by a hash of the sentence, so only new or changed sentences are
recorded again. The MP3 files are committed, the build does not need the model.
Two speakers take turns inside each lesson, like in a recorded course.
"""
import hashlib
import subprocess
import sys
import tempfile
from pathlib import Path

VOICES = ['af_heart', 'am_michael']
SPEED = 0.92
# Krótkie zwroty, które pierwszy głos czytał niewyraźnie (sprawdzone przez Whisper), czyta drugi
RETAKE = {'It is red', 'three books', 'a big school bag', 'Do you like cake?'}
AUDIO = Path('audio')


def sentences():
    """English sentences in course order, each with the lesson position that picks its speaker."""
    out = {}
    for row in open('en.txt', encoding='utf-8'):
        row = row.strip()
        if not row or row.startswith('#'):
            continue
        for k, pair in enumerate(row.split('|')[1:]):
            out.setdefault(pair.split('=')[0], k)
    return out


def filename(sentence):
    return AUDIO / ('en-%s.mp3' % hashlib.sha1(sentence.encode()).hexdigest()[:12])


def main(model_dir):
    from kokoro_onnx import Kokoro
    import soundfile
    model = Path(model_dir)
    tts = Kokoro(str(model / 'kokoro-v1.0.onnx'), str(model / 'voices-v1.0.bin'))
    AUDIO.mkdir(exist_ok=True)
    wanted = sentences()
    for sentence, k in wanted.items():
        target = filename(sentence)
        if target.exists():
            continue
        samples, rate = tts.create(sentence, voice=VOICES[(k + (sentence in RETAKE)) % 2], speed=SPEED, lang='en-us')
        with tempfile.NamedTemporaryFile(suffix='.wav') as wav:
            soundfile.write(wav.name, samples, rate)
            subprocess.run(['ffmpeg', '-nostdin', '-v', 'error', '-y', '-i', wav.name,
                            '-af', 'silenceremove=start_periods=1:start_threshold=-50dB,areverse,'
                                   'silenceremove=start_periods=1:start_threshold=-50dB,areverse,'
                                   'adelay=120,apad=pad_dur=0.25,loudnorm=I=-18:TP=-2',
                            '-ar', '24000', '-ac', '1', '-b:a', '40k', str(target)], check=True)
        print(target, VOICES[(k + (sentence in RETAKE)) % 2], sentence)
    keep = {filename(s) for s in wanted}
    for old in AUDIO.glob('en-*.mp3'):
        if old not in keep:
            old.unlink()


if __name__ == '__main__':
    main(sys.argv[1] if len(sys.argv) > 1 else '.')
