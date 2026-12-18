#!/usr/bin/env python3
"""図解ストーリーズ（縦1080×1920・JPEG）。写真ではなく、かんたんな図で「土地・区画のえらび方」を見せる型。
2026/12/18 BOSSが送ってくれた参考動画（分譲地の区画えらびの図解）の「形」だけを手本にした。絵・文・順位・数字は写していない（図はすべてこのプログラムが描く）。
使い方: python3 kit/zukai.py <出力フォルダ>   → 01.jpg〜 と _sheet.jpg ができる
中身（場面）は下の SCENES に書く。数字・金額・割合は出さない。「どちらが合うかは暮らし方しだい」で止める。
"""
import sys, os
from PIL import Image, ImageDraw, ImageFont
SERIF = "/usr/share/fonts/opentype/noto/NotoSerifCJK-Bold.ttc"
SANS = "/usr/share/fonts/opentype/noto/NotoSansCJK-Bold.ttc"
W, H = 1080, 1920
NAVY = (16, 28, 45); NAVY2 = (28, 44, 68); GOLD = (243, 223, 160); CREAM = (241, 232, 208)
PAPER = (246, 240, 226); ROAD = (112, 116, 124); LOT = (228, 208, 166); LINE = (150, 128, 92)
HOT = (224, 122, 52); GREEN = (150, 186, 122); INK = (40, 46, 58); WHITE = (255, 255, 255); BLUE = (86, 140, 190)
PX0, PY0, PX1, PY1 = 60, 640, 1020, 1270   # 図のわく

def F(s, serif=True): return ImageFont.truetype(SERIF if serif else SANS, s, index=0)

def ctext(d, y, t, f, fill, shadow=True):
    tw = d.textlength(t, font=f)
    if tw > 1000: raise SystemExit(f"文字が長すぎます（{t}）")
    if shadow: d.text(((W - tw) / 2 + 3, y + 3), t, font=f, fill=(0, 0, 0))
    d.text(((W - tw) / 2, y), t, font=f, fill=fill)

def tag(d, x, y, t, bg=INK, fg=WHITE, s=34, anchor="l"):
    f = F(s, False); tw = d.textlength(t, font=f); pad = 16
    if anchor == "c": x = x - (tw + pad * 2) / 2
    if anchor == "r": x = x - (tw + pad * 2)
    d.rounded_rectangle([x, y, x + tw + pad * 2, y + s + 22], radius=12, fill=bg)
    d.text((x + pad, y + 7), t, font=f, fill=fg)

def lot(d, x0, y0, x1, y1, hot=False):
    d.rectangle([x0, y0, x1, y1], fill=(244, 196, 140) if hot else LOT, outline=HOT if hot else LINE, width=6 if hot else 3)

def house(d, x0, y0, x1, y1):
    d.rectangle([x0, y0, x1, y1], fill=WHITE, outline=INK, width=4)
    d.line([x0, y0, x1, y1], fill=(190, 190, 190), width=2); d.line([x0, y1, x1, y0], fill=(190, 190, 190), width=2)

def garden(d, x0, y0, x1, y1):
    d.rounded_rectangle([x0, y0, x1, y1], radius=10, fill=GREEN)

def road_h(d, x0, x1, y, h=90):
    d.rectangle([x0, y, x1, y + h], fill=ROAD)
    for x in range(int(x0) + 20, int(x1) - 40, 80): d.rectangle([x, y + h / 2 - 3, x + 40, y + h / 2 + 3], fill=WHITE)

def road_v(d, x, y0, y1, w=90):
    d.rectangle([x, y0, x + w, y1], fill=ROAD)
    for y in range(int(y0) + 20, int(y1) - 40, 80): d.rectangle([x + w / 2 - 3, y, x + w / 2 + 3, y + 40], fill=WHITE)

def compass(d, x, y):
    d.ellipse([x - 44, y - 44, x + 44, y + 44], fill=WHITE, outline=INK, width=3)
    d.polygon([(x, y - 34), (x - 14, y + 8), (x + 14, y + 8)], fill=HOT)
    f = F(26, False); d.text((x - d.textlength("北", font=f) / 2, y + 6), "北", font=f, fill=INK)

def sun(d, x, y, r=34):
    import math
    for a in range(0, 360, 45):
        d.line([x + math.cos(math.radians(a)) * (r + 8), y + math.sin(math.radians(a)) * (r + 8), x + math.cos(math.radians(a)) * (r + 24), y + math.sin(math.radians(a)) * (r + 24)], fill=(240, 170, 40), width=6)
    d.ellipse([x - r, y - r, x + r, y + r], fill=(250, 200, 70))

# ---- 図 ----
def fig_cover(d):
    road_h(d, PX0, PX1, 910)
    xs = [90, 270, 450, 630, 810]
    for i, x in enumerate(xs):
        lot(d, x, 690, x + 170, 900); lot(d, x, 1010, x + 170, 1220)
    f = F(90, False)
    for x, y in [(90, 690), (450, 690), (810, 1010), (270, 1010), (630, 1010)]:
        d.text((x + 85 - d.textlength("?", font=f) / 2, y + 40), "?", font=f, fill=HOT)
    compass(d, 895, 795)

def fig_muki(d):
    road_h(d, PX0, PX1, 910)
    lot(d, 250, 670, 560, 900); house(d, 290, 690, 520, 790); garden(d, 290, 805, 520, 885)
    lot(d, 250, 1010, 560, 1240); house(d, 290, 1030, 520, 1130); garden(d, 290, 1145, 520, 1225)
    tag(d, 600, 690, "南がわが道路", HOT); tag(d, 600, 760, "庭もリビングも道路向き", s=30)
    tag(d, 600, 1040, "北がわが道路", BLUE); tag(d, 600, 1110, "庭は奥・人目が少なめ", s=30)
    compass(d, 150, 760); sun(d, 150, 1170)
    f = F(28, False); d.text((112, 1215), "南", font=f, fill=INK)

def fig_kado(d):
    road_v(d, 90, 660, 1250); road_h(d, 90, PX1, 1160)
    for r, y in enumerate([690, 925]):
        for c, x in enumerate([190, 470, 750]):
            lot(d, x, y, x + 270, y + 225, hot=(r == 1 and c == 0))
    house(d, 260, 955, 430, 1070)
    d.polygon([(190, 1150), (190, 1100), (240, 1150)], fill=PAPER, outline=HOT)
    tag(d, 490, 960, "角の区画", HOT); tag(d, 490, 1030, "2方向が道路で明るい", s=30)
    tag(d, 490, 1090, "人目と車の通りも2方向", s=30)
    compass(d, 950, 740)

def fig_oku(d):
    road_v(d, 90, 660, 1250); road_h(d, 90, 800, 910)
    for x in [190, 395, 600]:
        lot(d, x, 690, x + 195, 900); lot(d, x, 1010, x + 195, 1220)
    lot(d, 805, 800, 1000, 1110, hot=True); house(d, 840, 880, 965, 1040)
    d.arc([700, 925, 770, 985], 30, 330, fill=WHITE, width=6); d.polygon([(770, 940), (752, 962), (786, 966)], fill=WHITE)
    tag(d, 902, 700, "奥の区画", HOT, anchor="c")
    tag(d, 1000, 1130, "通りぬける車がない", s=28, anchor="r")
    tag(d, 220, 1140, "車の向きを変える場所は？", s=30)

def fig_gomi(d):
    road_h(d, PX0, PX1, 1010)
    for i, x in enumerate([85, 318, 551, 784]):
        lot(d, x, 720, x + 223, 1000, hot=(i == 1))
    house(d, 355, 750, 505, 870)
    d.rectangle([385, 1016, 475, 1076], fill=BLUE, outline=WHITE, width=4)
    tag(d, 430, 1110, "ゴミ置き場", BLUE, anchor="c")
    tag(d, 600, 760, "近い＝出すのがらく", s=30); tag(d, 600, 825, "人の出入り・においは", s=30); tag(d, 600, 890, "現地で確かめる", HOT, s=30)

def fig_takasa(d):
    d.polygon([(PX0, 1150), (420, 1150), (420, 960), (PX1, 960), (PX1, PY1), (PX0, PY1)], fill=(206, 184, 140))
    d.rectangle([PX0, 1130, 420, 1150], fill=ROAD); d.rectangle([408, 960, 426, 1150], fill=(150, 150, 150))
    d.rectangle([600, 820, 860, 960], fill=WHITE, outline=INK, width=4); d.polygon([(570, 820), (730, 720), (890, 820)], fill=INK)
    d.rectangle([690, 880, 740, 960], fill=(170, 130, 90))
    for i in range(5): d.rectangle([330 + i * 16, 1150 - (i + 1) * 38, 426, 1150 - i * 38], fill=(180, 180, 180), outline=INK)
    d.line([250, 965, 250, 1128], fill=HOT, width=6); d.polygon([(250, 960), (238, 984), (262, 984)], fill=HOT); d.polygon([(250, 1130), (238, 1106), (262, 1106)], fill=HOT)
    tag(d, 90, 880, "道路との高さの差", HOT, s=30)
    tag(d, 90, 1170, "道路", s=30); tag(d, 450, 1000, "土をささえる壁・階段", s=30)

def fig_sougaku(d):
    d.line([120, 1180, 960, 1180], fill=INK, width=4)
    def bar(x, land, other, name):
        d.rectangle([x, 1180 - land, x + 220, 1180], fill=LOT, outline=LINE, width=3)
        d.rectangle([x, 1180 - land - other, x + 220, 1180 - land], fill=(244, 196, 140), outline=HOT, width=3)
        f = F(30, False)
        d.text((x + 110 - d.textlength("土地", font=f) / 2, 1180 - land / 2 - 20), "土地", font=f, fill=INK)
        t = "工事・外まわり"; d.text((x + 110 - d.textlength(t, font=f) / 2, 1180 - land - other / 2 - 20), t, font=f, fill=INK)
        tag(d, x + 110, 1195, name, anchor="c", s=30)
    bar(220, 190, 250, "区画A"); bar(640, 300, 110, "区画B")
    tag(d, 330, 680, "土地が安い", BLUE, anchor="c", s=30); tag(d, 750, 680, "土地は高い", BLUE, anchor="c", s=30)

# (小見出し, 大見出し[1〜2行], 図, 本文[1〜3行])
SCENES = [
    ("図で見る 土地えらび", ["分譲地", "どの区画を選ぶ？"], fig_cover, ["見るところを 5つ", "図でまとめました", "タップして見てください →"]),
    ("見るところ ①", ["道路の向き"], fig_muki, ["南がわが道路＝日が入りやすい", "北がわが道路＝庭を奥に取りやすい", "合うほうは 暮らし方で変わります"]),
    ("見るところ ②", ["角の区画"], fig_kado, ["明るく、車も入れやすい", "へい・フェンスは長くなりがち", "人目が気になるかも 見ておく"]),
    ("見るところ ③", ["行き止まりの奥"], fig_oku, ["通りぬける車がなく 静か", "車の出し入れと 向きを変える場所", "来客の車を どこに止めるかも見る"]),
    ("見るところ ④", ["ゴミ置き場の近く"], fig_gomi, ["近いと ゴミ出しはらく", "人の出入り・におい・カラスは", "収集の日の朝に 見るとわかります"]),
    ("見るところ ⑤", ["道路との高さ"], fig_takasa, ["高いと 日当たりと見晴らしが良い", "階段や 土をささえる壁の工事が", "必要になることがあります"]),
    ("まとめ", ["土地の値段より", "総額でくらべる"], fig_sougaku, ["土地が安くても 工事がふえることも", "図は考え方のイメージです", "朝・昼・夜に 現地を見てから"]),
]

def render(scene, n, total):
    label, head, fig, body = scene
    im = Image.new("RGB", (W, H), NAVY); d = ImageDraw.Draw(im)
    for i in range(H): d.line([(0, i), (W, i)], fill=tuple(int(NAVY[k] + (NAVY2[k] - NAVY[k]) * (1 - abs(i - H / 2) / (H / 2))) for k in range(3)))
    f = F(46); tw = d.textlength(label, font=f)
    d.text(((W - tw) / 2, 262), label, font=f, fill=GOLD); d.line([(W / 2 - 50, 330), (W / 2 + 50, 330)], fill=GOLD, width=3)
    y = 348 if len(head) == 2 else 430
    for i, t in enumerate(head):
        ctext(d, y, t, F(104 if len(t) <= 8 else 92), CREAM if (i == 0 and len(head) == 2) else GOLD); y += 122
    d.rounded_rectangle([PX0 - 10, PY0 - 10, PX1 + 10, PY1 + 10], radius=26, fill=PAPER)
    fig(d)
    y = 1310
    for t in body: ctext(d, y, t, F(46), WHITE); y += 66
    ctext(d, 1545, "DMに「相談」で無料相談", F(40), CREAM); ctext(d, 1602, "@maechan_0616", F(40), GOLD)
    for i in range(total):
        x0 = 60 + i * (960 / total)
        d.rounded_rectangle([x0, 215, x0 + 960 / total - 10, 221], radius=3, fill=GOLD if i == n else (90, 100, 118))
    return im

def main():
    out = sys.argv[1]; os.makedirs(out, exist_ok=True); ims = []
    for n, s in enumerate(SCENES):
        im = render(s, n, len(SCENES)); im.save(f"{out}/{n + 1:02d}.jpg", quality=92); ims.append(im)
    sh = Image.new("RGB", (270 * len(ims), 480))
    for i, im in enumerate(ims): sh.paste(im.resize((270, 480)), (270 * i, 0))
    sh.save(f"{out}/_sheet.jpg", quality=88); print(out, len(ims))

if __name__ == "__main__": main()
