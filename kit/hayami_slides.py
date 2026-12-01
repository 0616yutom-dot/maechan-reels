#!/usr/bin/env python3
"""早見表の写真スライド（縦4:5＝1080×1350・JPEG）。太いゴシック体・黄色／白／オレンジ・背景は自宅写真（暗め）。
使い方: python3 kit/hayami_slides.py <設定.json> <出力フォルダ>
設定.json は場面のリスト。type: cover / row / table / total / text / cta（書き方は posts/2026-12-01_kinri-hayami/spec.json を見本に）"""
import sys, json, os, glob
from PIL import Image, ImageDraw, ImageFont
W, H = 1080, 1350
def font():
    for p in ["/usr/share/fonts/opentype/noto/NotoSansCJK-Black.ttc", "/usr/share/fonts/opentype/noto/NotoSansCJK-Bold.ttc"]:
        if os.path.exists(p): return p
    return glob.glob("/usr/share/fonts/**/NotoSansCJK*.ttc", recursive=True)[0]
FP = font()
def F(s): return ImageFont.truetype(FP, s, index=0)
YEL = (255, 226, 40); ORA = (255, 140, 0); WHT = (255, 255, 255); BLK = (20, 20, 20)
def base(name, dark, yoff=0.45):
    im = Image.open(f"kit/h/{name}.jpg").convert("RGB")
    h = round(im.height * W / im.width)
    if h >= H:
        im = im.resize((W, h), Image.LANCZOS); y = round((h - H) * yoff); im = im.crop((0, y, W, y + H))
    else:
        w = round(im.width * H / im.height); im = im.resize((w, H), Image.LANCZOS); x = (w - W) // 2; im = im.crop((x, 0, x + W, H))
    ov = Image.new("RGBA", (W, H), (0, 0, 0, int(255 * dark)))
    return Image.alpha_composite(im.convert("RGBA"), ov)
def c(d, y, t, size, fill, stroke=BLK, sw=None, x0=0, x1=W):
    f = F(size); sw = max(4, size // 12) if sw is None else sw
    w = d.textlength(t, font=f)
    if w + 2 * sw > (x1 - x0) - 20: raise SystemExit(f"文字が長すぎます（{t}） {w}")
    d.text(((x0 + x1 - w) / 2, y), t, font=f, fill=fill, stroke_width=sw, stroke_fill=stroke)
def box(d, xy, fill, r=22): d.rounded_rectangle(xy, radius=r, fill=tuple(fill), outline=BLK, width=5)
def cell(d, xy, t, size, fill, tc=BLK):
    box(d, xy, fill); f = F(size); w = d.textlength(t, font=f); bb = f.getbbox(t)
    if w > xy[2] - xy[0] - 16: raise SystemExit(f"マスの文字が長すぎます（{t}）")
    d.text(((xy[0] + xy[2] - w) / 2, (xy[1] + xy[3]) / 2 - (bb[1] + bb[3]) / 2), t, font=f, fill=tc)
def note(d, s, y=1262):
    for i, t in enumerate(s.get("note", [])): c(d, y + i * 38, t, 27, WHT, sw=3)
def make(s):
    t = s["type"]; im = base(s["photo"], s.get("dark", 0.5), s.get("yoff", 0.45)); d = ImageDraw.Draw(im)
    if t == "cover":
        c(d, 250, s["title"], 124, YEL)
        c(d, 420, s["big"], 150, ORA, stroke=WHT, sw=10)
        d.line([(140, 640), (940, 640)], fill=YEL, width=8)
        for i, x in enumerate(s["lines"]): c(d, 700 + i * 110, x, 80, WHT)
        c(d, 1010, s["sub"], 50, YEL)
        note(d, s, 1150)
    elif t == "row":
        c(d, 90, s["label"], 46, WHT); c(d, 160, s["title"], 120, YEL)
        y = 370
        for (h, v, col) in s["cells"]:
            cell(d, (90, y, 420, y + 190), h, 40, col); cell(d, (440, y, 990, y + 190), v, 84, WHT); y += 220
        c(d, 850, s["difflabel"], 54, WHT); c(d, 930, s["diff"], 128, ORA, stroke=WHT, sw=9)
        note(d, s, 1180)
    elif t == "table":
        c(d, 60, s["title"], 84, YEL); c(d, 175, s["sub"], 32, WHT, sw=3)
        xs = [(50, 380), (390, 690), (700, 1030)]; y = 250
        for (x0, x1), h, col in zip(xs, s["head"], [YEL, WHT, ORA]): cell(d, (x0, y, x1, y + 110), h, 36, col)
        y += 125
        for r in s["rows"]:
            for (x0, x1), v, col in zip(xs, r, [YEL, WHT, ORA]): cell(d, (x0, y, x1, y + 112), v, 46, col)
            y += 124
        note(d, s, 1140)
    elif t == "total":
        c(d, 90, s["label"], 46, WHT); c(d, 165, s["title"], 96, YEL)
        y = 340
        for (h, v, col) in s["cells"]:
            cell(d, (90, y, 420, y + 180), h, 40, col); cell(d, (440, y, 990, y + 180), v, 78, WHT); y += 205
        c(d, 780, s["difflabel"], 54, WHT); c(d, 860, s["diff"], 140, ORA, stroke=WHT, sw=9)
        for i, x in enumerate(s.get("lines", [])): c(d, 1050 + i * 62, x, 42, WHT, sw=4)
        note(d, s, 1200)
    elif t == "text":
        c(d, 150, s["title"], 84, YEL); y = 330
        for x in s["lines"]:
            if x.startswith("!"): c(d, y, x[1:], 76, ORA, stroke=WHT, sw=7); y += 125
            elif x == "": y += 50
            else: c(d, y, x, 54, WHT); y += 92
        note(d, s, 1140)
    elif t == "cta":
        c(d, 130, s["title"], 110, YEL)
        y = 320
        for x in s["lines"]: c(d, y, x, 50, WHT); y += 80
        box(d, (190, 560, 890, 760), YEL); f = F(92); w = d.textlength(s["word"], font=f); d.text(((W - w) / 2, 595), s["word"], font=f, fill=BLK)
        c(d, 790, s["wordsub"], 46, WHT)
        y = 920
        for x in s["next"]: c(d, y, x, 54, ORA, stroke=WHT, sw=6); y += 84
        c(d, 1150, "@maechan_0616", 56, WHT)
    return im.convert("RGB")
spec = json.load(open(sys.argv[1])); out = sys.argv[2]; os.makedirs(out, exist_ok=True); ims = []
for i, s in enumerate(spec, 1):
    im = make(s); im.save(f"{out}/{i:02d}.jpg", quality=90); ims.append(im)
sh = Image.new("RGB", (4 * 540, ((len(ims) + 3) // 4) * 675), (0, 0, 0))
for i, im in enumerate(ims): sh.paste(im.resize((540, 675)), ((i % 4) * 540, (i // 4) * 675))
sh.save(f"{out}/_sheet.jpg", quality=80); print(len(ims), "枚")
