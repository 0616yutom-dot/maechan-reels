"""ランキング解説型のナレーション（読み上げ）を作る。使い方: python3 narr.py <名前>
→ rk_<名前>_narr.wav（声）と rank_<名前>.dur.js（場面ごとの秒数）ができ、場面の切り替わりの秒を表示する。
声は Open JTalk の「Mei」（HTS Voice "Mei" © 名古屋工業大学・CC BY 3.0。投稿文に名前を書く）。pip install pyopenjtalk-plus
読みまちがいを防ぐため、むずかしい漢字はひらがなで書く。"""
import sys, wave, numpy as np, pyopenjtalk
S = {
 'kengaku': [
  '土地の見学。いちいは、日当たりでも、広さでもありません。',
  'だいごい、ゴミ置き場の場所。目の前か、少し離れているか。',
  'だいよんい、電柱の位置。車の出し入れの、じゃまになりませんか。',
  'だいさんい、前の道のはば。せまい道は、敷地を下げる決まりがあることも。',
  'だいにい、となりとの高さの差。土を支える壁の、古さや、ひびも見ます。',
  'そして、だいいちいは。',
  '雨の日の様子と、ハザードマップ。災害の危険をしめす地図です。役所のホームページで見られます。',
  '保存して、見学の日に見返してください。'],
 'yasui': [
  '安い土地の、よくある理由。いちいは、形でも、道でもありません。',
  'だいごい、形が細長い、または三角。家の形が、かぎられます。',
  'だいよんい、はたざおち。道から細い通路で入る土地です。通路のはばを見ましょう。',
  'だいさんい、前の道がせまい。工事の車が入りにくく、費用が増えることも。',
  'だいにい、高低差がある。壁や土の工事で、費用が増えることも。',
  'そして、だいいちいは。',
  '別に、工事のお金がかかる土地。古い家をこわす、地盤を強くする、水道を引く。合計でくらべましょう。',
  '安い、イコール悪い、ではありません。保存して見返してください。'],
 'muki': [
  '南道路がいちばん、とは、かぎりません。',
  '南道路は、リビングに日が入りやすい。ただ、値段は高めのことが多く、道から室内が見えやすい。',
  'ひがし道路は、朝日が入りやすい。午後の日は、入りにくいことも。',
  '西道路は、午後に日が入ります。夏のにしびは、対策を。',
  'きた道路は、南側に庭を取りやすい。値段はおさえめのことが多く、道から室内が見えにくい。',
  '向きだけでは決まりません。南側がどれだけあくかと、間取りで変わります。',
  '保存して、土地探しで見返してください。'],
}
name = sys.argv[1]; SPEED = 1.2; LEAD = 0.25; TAIL = 0.35; SR = 48000
parts, durs, t, cuts = [], [], 0.0, [0.0]
for i, line in enumerate(S[name]):
    x, sr = pyopenjtalk.tts(line, speed=SPEED); assert sr == SR
    x = x / 32768.0; nz = np.where(np.abs(x) > 0.01)[0]; x = x[max(0, nz[0] - 480):nz[-1] + 2400]
    d = round((LEAD + len(x) / SR + TAIL) * 30) / 30
    if i == len(S[name]) - 1: d += 1.6
    parts.append((t + LEAD, x)); durs.append(d); t += d; cuts.append(round(t, 3))
    print(f'{d:5.2f}', pyopenjtalk.g2p(line, kana=True))
out = np.zeros(int(t * SR) + SR)
for st, x in parts: out[int(st * SR):int(st * SR) + len(x)] += x
out = np.tanh(out * 1.6) * 0.9
w = wave.open(f'rk_{name}_narr.wav', 'wb'); w.setnchannels(1); w.setsampwidth(2); w.setframerate(SR); w.writeframes((out * 32767).astype('<i2').tobytes()); w.close()
open(f'rank_{name}.dur.js', 'w').write('window.DUR=' + str(durs) + ';\n')
print('CUTS', ','.join(str(c) for c in cuts))
