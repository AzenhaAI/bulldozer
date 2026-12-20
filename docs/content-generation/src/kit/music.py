"""Original background music, synthesised from code (no samples, no third-party rights).
  make_track(out_wav, secs, style='happy', seed=1)  -> cheerful ukulele-like plucks, glockenspiel melody, soft kick + shaker
  add_music(video, out, wav=None, style='happy', lufs=-16) -> video with the track mixed in (replaces silent/empty audio), fades out at the end
Styles: 'happy' (120 BPM, C major I-V-vi-IV), 'calm' (92 BPM, F major I-vi-IV-V)."""
import subprocess, json, wave
import numpy as np

SR = 44100
STYLES = {
    'happy': dict(bpm=120, root=60, prog=[(0, 4, 7), (7, 11, 14), (9, 12, 16), (5, 9, 12)], scale=[0, 2, 4, 7, 9, 12, 14, 16]),
    'calm':  dict(bpm=92,  root=65, prog=[(0, 4, 7), (9, 12, 16), (5, 9, 12), (7, 11, 14)], scale=[0, 2, 4, 7, 9, 12]),
}
hz = lambda m: 440.0 * 2 ** ((m - 69) / 12)

def pluck(f, dur, rng, bright=0.5):
    """Karplus-Strong string (ukulele-like)."""
    n = int(SR * dur); p = max(2, int(SR / f))
    buf = rng.uniform(-1, 1, p); out = np.empty(n)
    for i in range(n):
        out[i] = buf[i % p]
        buf[i % p] = 0.5 * (buf[i % p] + buf[(i + 1) % p]) * (0.994 + 0.004 * bright)
    return out * np.exp(-np.linspace(0, 3, n))

def bell(f, dur):
    t = np.arange(int(SR * dur)) / SR
    s = np.sin(2 * np.pi * f * t) + 0.4 * np.sin(2 * np.pi * f * 2.76 * t) + 0.2 * np.sin(2 * np.pi * f * 5.4 * t)
    return s * np.exp(-t * 5) * 0.5

def kick(dur=0.25):
    t = np.arange(int(SR * dur)) / SR
    return np.sin(2 * np.pi * (110 * np.exp(-t * 18) + 45) * t) * np.exp(-t * 14)

def shaker(rng, dur=0.06):
    n = int(SR * dur); return rng.uniform(-1, 1, n) * np.exp(-np.linspace(0, 6, n)) * 0.25

def make_track(out_wav, secs, style='happy', seed=1):
    st = STYLES[style]; rng = np.random.default_rng(seed)
    beat = 60 / st['bpm']; n = int(SR * (secs + 2)); mix = np.zeros(n)
    def put(sig, t, g):
        i = int(t * SR); j = min(n, i + len(sig))
        if i < n: mix[i:j] += sig[:j - i] * g
    melody = rng.choice(st['scale'], size=64)
    b = 0
    while b * beat < secs:
        bar, pos = divmod(b, 4); chord = st['prog'][bar % len(st['prog'])]; t = b * beat
        # strum: down on every beat, up on the off-beat
        for k, iv in enumerate(chord + (12,)):
            put(pluck(hz(st['root'] + iv), beat * 1.8, rng), t + k * 0.012, 0.40)
            put(pluck(hz(st['root'] + iv + 12), beat * 0.9, rng, 1), t + beat / 2 + k * 0.01, 0.18)
        put(pluck(hz(st['root'] - 12 + chord[0]), beat * 1.5, rng), t, 0.30)   # bass
        if pos in (0, 2): put(kick(), t, 0.28)
        put(shaker(rng), t + beat / 2, 0.45); put(shaker(rng), t + beat * 0.75, 0.25)
        if bar % 2 == 1 or pos % 2 == 0:                                          # melody: phrases with rests
            put(bell(hz(st['root'] + 12 + int(melody[b % 64])), beat * 1.2), t, 0.30)
        b += 1
    mix = mix[:int(SR * secs)]
    fade = int(SR * 1.5); mix[-fade:] *= np.linspace(1, 0, fade); mix[:int(SR * 0.05)] *= np.linspace(0, 1, int(SR * 0.05))
    mix = np.tanh(mix * 1.2); mix = mix / (np.abs(mix).max() + 1e-9) * 0.89
    st2 = np.stack([mix, np.roll(mix, 220) * 0.96], 1)                          # light stereo width
    with wave.open(out_wav, 'wb') as w:
        w.setnchannels(2); w.setsampwidth(2); w.setframerate(SR); w.writeframes((st2 * 32767).astype('<i2').tobytes())
    return out_wav

def _dur(p):
    r = subprocess.run(['ffprobe', '-v', 'error', '-show_entries', 'format=duration', '-of', 'json', p], capture_output=True, text=True)
    return float(json.loads(r.stdout)['format']['duration'])

def add_music(video, out, wav=None, style='happy', lufs=-16, seed=1):
    """Replace the (silent) audio of `video` with an original track; video stream copied untouched."""
    d = _dur(video)
    if wav is None: wav = out + '.music.wav'; make_track(wav, d, style, seed)
    subprocess.run(['ffmpeg', '-v', 'error', '-y', '-i', video, '-i', wav, '-map', '0:v', '-map', '1:a', '-c:v', 'copy',
                    '-af', f'loudnorm=I={lufs}:TP=-1.5:LRA=11,afade=out:st={max(0, d - 1.5)}:d=1.5', '-c:a', 'aac', '-b:a', '160k', '-shortest',
                    '-movflags', '+faststart', out], check=True)
    return out
