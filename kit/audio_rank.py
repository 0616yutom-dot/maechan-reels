"""ランキング解説型の音。使い方: python3 audio_rank.py <出力.wav> <半音のずらし> <和音の順 例 0312> <場面の切り替わりの秒, …> <1位が出る秒>"""
import numpy as np, wave, sys
out, semi, order, cuts, top = sys.argv[1], float(sys.argv[2]), sys.argv[3], [float(x) for x in sys.argv[4].split(',')], float(sys.argv[5])
DURV = cuts[-1]
src = open('audio_h.py').read().split('# 写真スライド型')[0].replace('DUR=26.0', f'DUR={DURV}')
exec(src)
k = 2 ** (semi / 12)
F2,C3,F3,A3,C4,F4,A4,D3,D4,Bb2,Bb3,G3,E4,G4 = [v * k for v in (87.3,130.8,174.6,220,261.6,349.2,440,146.8,293.7,116.5,233.1,196,329.6,392)]
prog0 = [(F2,C3,A3,C4,F4),(C3,G3,C4,E4,G4),(D3,A3,D4,F4,A4),(Bb2,F3,Bb3,D4,F4)]; prog = [prog0[int(c)] for c in order]
bar = 2.0; nb = int(DURV / bar) + 1
for i in range(nb): put(pad(prog[i % 4], bar + 0.4), i * bar, 0.12)
step = bar / 4
for i in range(int(DURV / step)):
    t = i * step; ch = prog[int(t / bar) % 4]; f = ch[[1, 3, 2, 4][i % 4]] * 2
    quiet = 0.4 if top - 2 <= t < top else 1      # 1位の前は少し静かに
    put(tone(f, 0.45, 0.004, 0.3), t, 0.07 * quiet, 0.7 - 0.4 * (i % 3) / 2)
    if i % 2 == 0: put(pop(0.05), t, quiet, 0.5)
put(boom(0.45), 0, 0.6); put(chime(1396.9 * k, 0.16), 0.02)
for i, c in enumerate(cuts[1:-1]):
    put(pop(0.25), c, 1, 0.5); put(chime(1046.5 * k * (1 + 0.12 * (i % 3)), 0.14), c + 0.02, 1, 0.3 if i % 2 else 0.7)
put(swell(1.6, 0.18), top - 1.7, 1); put(boom(0.5), top, 0.7); put(shimmer(0.8, 0.07), top + 0.05, 1); put(chime(1568 * k, 0.18), top + 0.05); put(chime(2349.3 * k, 0.11), top + 0.25)
x = np.stack([L, R], 1); x = np.tanh(x * 1.1) * 0.86; f = int(0.6 * SR); x[-f:] *= np.linspace(1, 0, f)[:, None]
w = wave.open(out, 'wb'); w.setnchannels(2); w.setsampwidth(2); w.setframerate(SR); w.writeframes((x * 32767).astype('<i2').tobytes()); w.close()
print('peak', float(np.abs(x).max()))
