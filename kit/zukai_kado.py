#!/usr/bin/env python3
"""図解ストーリーズ「角地は 本当にいい？」（2026/12/21 月 8時。土地えらびの豆知識・3回目）。
kit/zukai.py の部品を使い、図と場面だけをここに書く。数字・金額・割合は出さない。一般的な傾向として書く。
使い方: python3 kit/zukai_kado.py <出力フォルダ>
"""
import sys, os
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import zukai as z
from zukai import *

HX0, HY0, HX1, HY1 = 190, 925, 460, 1150   # 角の区画

def base(d, house_on=True):
    road_v(d, 90, 660, 1250); road_h(d, 90, PX1, 1160)
    for r, y in enumerate([690, 925]):
        for c, x in enumerate([190, 470, 750]):
            lot(d, x, y, x + 270, y + 225, hot=(r == 1 and c == 0))
    if house_on: house(d, 260, 955, 430, 1070)
    compass(d, 950, 740)

def arrow(d, x0, y0, x1, y1, col=HOT, w=8):
    import math
    d.line([x0, y0, x1, y1], fill=col, width=w)
    a = math.atan2(y1 - y0, x1 - x0); s = 26
    d.polygon([(x1 + math.cos(a) * 14, y1 + math.sin(a) * 14), (x1 + math.cos(a + 2.5) * s, y1 + math.sin(a + 2.5) * s), (x1 + math.cos(a - 2.5) * s, y1 + math.sin(a - 2.5) * s)], fill=col)

def car(d, x, y, vert=False):
    w, h = (44, 78) if vert else (78, 44)
    d.rounded_rectangle([x, y, x + w, y + h], radius=10, fill=WHITE, outline=INK, width=3)

def fig_cover(d):
    base(d, house_on=False)
    f = F(150, False); d.text((325 - d.textlength("?", font=f) / 2, 935), "?", font=f, fill=HOT)
    tag(d, 490, 960, "角地＝2方向が道路の土地", HOT, s=30)

def fig_good(d):
    base(d)
    arrow(d, 112, 1010, 215, 1010); arrow(d, 345, 1232, 345, 1105)
    tag(d, 490, 945, "① 光と風が 2方向から", HOT, s=30)
    tag(d, 490, 1010, "② 出入りの場所を選べる", HOT, s=30)
    tag(d, 490, 1075, "③ となりの家が少ない", HOT, s=30)

def fig_hitome(d):
    base(d)
    car(d, 113, 720, vert=True); car(d, 560, 1183); car(d, 840, 1183)
    arrow(d, 135, 1040, 225, 1040, BLUE); arrow(d, 300, 1205, 300, 1110, BLUE)
    tag(d, 490, 960, "道路がわの面が長い", HOT, s=30)
    tag(d, 490, 1030, "人目・音は 2方向から", s=30)

def fig_fence(d):
    base(d)
    d.line([HX0, HY0, HX0, HY1], fill=HOT, width=14); d.line([HX0, HY1, HX1, HY1], fill=HOT, width=14)
    d.line([750, HY1, 1020, HY1], fill=BLUE, width=14)
    tag(d, 490, 945, "角地＝道路がわが2辺", HOT, s=30)
    tag(d, 885, 1075, "ふつうは1辺", BLUE, s=30, anchor="c")

def fig_sumi(d):
    road_v(d, PX0, 660, 1250, w=150); road_h(d, PX0, PX1, 1110, h=140)
    d.polygon([(210, 660), (PX1, 660), (PX1, 1110), (340, 1110), (210, 980)], fill=(244, 196, 140), outline=HOT)
    d.line([210, 660, 210, 980], fill=HOT, width=6); d.line([340, 1110, PX1, 1110], fill=HOT, width=6)
    d.polygon([(210, 980), (210, 1110), (340, 1110)], fill=(250, 200, 70), outline=INK)
    d.line([210, 980, 340, 1110], fill=INK, width=6)
    house(d, 470, 720, 900, 980)
    arrow(d, 470, 1050, 320, 1065, INK, 6)
    tag(d, 480, 1020, "すみ切り＝角をななめに空ける", HOT, s=30)
    tag(d, 250, 1175, "見通しをよくするため", s=30)

def fig_matome(d):
    def card(x0, title, col, items):
        d.rounded_rectangle([x0, 680, x0 + 440, 1230], radius=20, fill=WHITE, outline=col, width=6)
        tag(d, x0 + 220, 705, title, col, s=34, anchor="c")
        f = F(40, False); y = 840
        for t in items:
            d.ellipse([x0 + 28, y + 20, x0 + 48, y + 40], fill=col)
            for ln in t.split("|"):
                d.text((x0 + 62, y), ln, font=f, fill=INK); y += 62
            y += 56
    card(80, "角地が合いやすい", HOT, ["明るさ・開放感を|大事にしたい", "車の出し入れを|らくにしたい"])
    card(560, "ほかの区画も見る", BLUE, ["人目や音が|気になる", "外まわりの工事を|おさえたい"])

z.SCENES = [
    ("図で見る 土地えらび", ["角地は", "本当にいい？"], fig_cover, ["良い所3つ・気をつける所3つ", "図でまとめました", "タップして見てください →"]),
    ("良い所 3つ", ["明るく 出入りしやすい"], fig_good, ["道路が2方向で 光と風が入りやすい", "玄関や駐車場の場所を 選びやすい", "まわりの建物でも 変わります"]),
    ("気をつける所 ①", ["人目と音"], fig_hitome, ["通る人や車が 2方向にあります", "窓の位置や 目かくしで工夫できる", "交通の多さは 現地で確かめる"]),
    ("気をつける所 ②", ["外まわりの工事"], fig_fence, ["へい・フェンスが 長くなりがち", "土地の値段も 高めの傾向です", "土地だけでなく 総額でくらべる"]),
    ("気をつける所 ③", ["角の「すみ切り」"], fig_sumi, ["角をななめに空ける決まりが", "ある場所もあります", "使える広さは 図面で確かめる"]),
    ("まとめ", ["角地が合うかは", "暮らし方しだい"], fig_matome, ["分譲地や地域で ちがいます", "図は考え方のイメージです", "朝・昼・夜に 現地を見てから"]),
]

if __name__ == "__main__": z.main()
