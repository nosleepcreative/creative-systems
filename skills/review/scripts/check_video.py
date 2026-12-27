#!/usr/bin/env python3
"""check_video.py: the measurable half of a video review. Needs ffmpeg and Python 3, nothing else.

  python3 check_video.py clip.mp4                          specs, loudness, black, silence, flashes
  python3 check_video.py clip.mp4 --size 1080x1350 --fps 24 --max 30

Prints PASS / FIX / LOOK per line. Exit code 1 if anything says FIX.
LOOK means a person has to judge it. The flash test is an estimate of the WCAG 2.3.1 general
flash rule (more than 3 flashes in a second, over a quarter of a 10-degree view). It does not
test red flashes and is not a medical or broadcast (Harding) certificate.
"""
import argparse, json, re, subprocess, sys

ap = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
ap.add_argument('file')
ap.add_argument('--size', help='expected WxH, e.g. 1080x1350')
ap.add_argument('--fps', type=float, help='expected frame rate')
ap.add_argument('--max', type=float, help='longest allowed length in seconds')
ap.add_argument('--lufs', type=float, default=-14.0, help='target loudness (default -14)')
ap.add_argument('--peak', type=float, default=-1.0, help='highest allowed true peak in dBTP (default -1)')
a = ap.parse_args()
bad = 0


def say(state, name, text):
    global bad
    bad += state == 'FIX'
    print(f'{state:5} {name:12} {text}')


def ff(*args):
    return subprocess.run(['ffmpeg', '-hide_banner', '-nostats', '-i', a.file, *args, '-f', 'null', '-'],
                          capture_output=True, text=True).stderr


r = subprocess.run(['ffprobe', '-v', 'error', '-show_streams', '-show_format', '-of', 'json', a.file],
                   capture_output=True, text=True)
if r.returncode:
    sys.exit(f'cannot read {a.file}: {r.stderr.strip()}')
p = json.loads(r.stdout)
v = next((s for s in p['streams'] if s['codec_type'] == 'video'), None)
au = next((s for s in p['streams'] if s['codec_type'] == 'audio'), None)
if not v:
    sys.exit('no video stream')
n, d = map(int, v['avg_frame_rate'].split('/'))
fps, dur = n / d, float(p['format']['duration'])
size = f"{v['width']}x{v['height']}"

say('FIX' if a.size and a.size != size else 'PASS', 'size', size + (f' (wanted {a.size})' if a.size else ''))
say('FIX' if a.fps and abs(a.fps - fps) > 0.01 else 'PASS', 'frame rate', f'{fps:.3f}')
say('FIX' if a.max and dur > a.max else 'PASS', 'length', f'{dur:.2f}s' + (f' (limit {a.max:g}s)' if a.max else ''))
say('PASS', 'codec', f"{v['codec_name']} {v.get('pix_fmt', '')}, {int(p['format']['size']) / 1e6:.1f} MB")
tag = v.get('color_primaries', 'unknown')
say('LOOK' if tag == 'unknown' else 'PASS', 'color tag',
    'none, so players may guess the colors; tag bt709 on export' if tag == 'unknown' else tag)

if au:
    e = ff('-map', '0:a:0', '-af', 'ebur128=peak=true')
    tail = e[e.rfind('Summary:'):]
    i = re.search(r'I:\s+(-?[\d.]+|-inf) LUFS', tail)
    t = re.search(r'Peak:\s+(-?[\d.]+|-inf) dBFS', tail)
    if i and t and 'inf' not in i[1] + t[1]:
        I, T = float(i[1]), float(t[1])
        say('PASS' if abs(I - a.lufs) <= 1 else 'FIX', 'loudness', f'{I:.1f} LUFS (target {a.lufs:g}, 1 either way)')
        say('PASS' if T <= a.peak else 'FIX', 'true peak', f'{T:.1f} dBTP (limit {a.peak:g})')
    else:
        say('LOOK', 'loudness', 'the audio track is silent or too short to measure')
    for s, l in re.findall(r'silence_start: (-?[\d.]+)[\s\S]*?silence_duration: ([\d.]+)',
                           ff('-map', '0:a:0', '-af', 'silencedetect=n=-50dB:d=1')):
        say('LOOK', 'silence', f'{float(l):.1f}s from {max(0, float(s)):.2f}s')
else:
    say('LOOK', 'audio', 'no audio track')

for s, l in re.findall(r'black_start:([\d.]+).*?black_duration:([\d.]+)', ff('-an', '-vf', 'blackdetect=d=0.04:pix_th=0.05')):
    say('LOOK', 'black', f'{float(l):.2f}s from {float(s):.2f}s')

# --- flashes: per-pixel swings in relative luminance on a small copy of each frame ---
W, H = 48, 27
lin = [c / 12.92 if c <= 0.04045 else ((c + 0.055) / 1.055) ** 2.4 for c in (k / 255 for k in range(256))]
raw = subprocess.run(['ffmpeg', '-v', 'error', '-i', a.file, '-map', '0:v:0', '-vf', f'scale={W}:{H}:flags=area',
                      '-f', 'rawvideo', '-pix_fmt', 'rgb24', '-'], capture_output=True).stdout
fb = W * H * 3
frames = len(raw) // fb
ww, wh = W // 3, H // 3              # a third by a third: the 341x256 of 1024x768 reference view
need = ww * wh // 4                  # over a quarter of that view
span = max(1, round(fps))
ref, turns, recent = None, [0] * (W * H), []   # turns: swings per pixel over the last second
worst, at = 0, 0
for f in range(frames):
    b = raw[f * fb:(f + 1) * fb]
    L = [0.2126 * lin[b[k]] + 0.7152 * lin[b[k + 1]] + 0.0722 * lin[b[k + 2]] for k in range(0, fb, 3)]
    if ref is None:
        ref = [[x, 0] for x in L]    # [last turning value, direction]
        continue
    now = []
    for k, x in enumerate(L):
        r0, dr = ref[k]
        if x - r0 >= 0.1 and r0 < 0.8:
            if dr != 1: now.append(k)
            ref[k] = [x, 1]
        elif r0 - x >= 0.1 and x < 0.8:
            if dr != -1: now.append(k)
            ref[k] = [x, -1]
        elif (dr == 1 and x > r0) or (dr == -1 and x < r0):
            ref[k][0] = x
    for k in now: turns[k] += 1
    recent.append(now)
    if len(recent) > span:
        for k in recent.pop(0): turns[k] -= 1
    if not now: continue
    # flashes shared by over a quarter of the view: a flash is two opposite swings of the same pixel
    for y in range(0, H - wh + 1, 3):
        for x in range(0, W - ww + 1, 4):
            c = sorted((turns[(y + j) * W + x + i] for j in range(wh) for i in range(ww)), reverse=True)[need] // 2
            if c > worst: worst, at = c, max(0, f - span + 1) / fps
say('FIX' if worst > 3 else 'PASS', 'flashes',
    f'up to {worst} in one second' + (f', in the second from {at:.2f}s (limit 3)' if worst > 3 else ' (limit 3)'))
print('\nStill needs eyes and ears: the first second, cut-off text, the end frame, and a full watch on a phone.')
sys.exit(1 if bad else 0)
