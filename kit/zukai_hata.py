#!/usr/bin/env python3
"""図解ストーリーズ「旗ざお地って どんな土地？」（2026/12/23 水 8時。土地えらびの豆知識・4回目）。
kit/zukai.py の部品を使い、図と場面だけをここに書く。数字・金額・割合は出さない。一般的な傾向として書く。
使い方: python3 kit/zukai_hata.py <出力フォルダ>
"""
import sys, os
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import zukai as z
from zukai import *

FLAG = [(100, 690), (500, 690), (500, 915), (200, 915), (200, 1150), (100, 1150)]   # 旗ざお地（上が旗・左下がさお）

def base(d, house_on=True, others=False):
    road_h(d, PX0, PX1, 1160)
    lot(d, 210, 925, 500, 1150)                       # 手前の区画
    for y in (690, 925):
        for x in (510, 770): lot(d, x, y, x + 250, y + 225)
    d.polygon(FLAG, fill=(244, 196, 140), outline=HOT)
    d.line(FLAG + [FLAG[0]], fill=HOT, width=6)
    if house_on: house(d, 190, 720, 440, 880)
    if others:
        house(d, 260, 960, 450, 1100); house(d, 550, 730, 720, 870)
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
    f = F(150, False); d.text((300 - d.textlength("?", font=f) / 2, 700), "?", font=f, fill=HOT)
    arrow(d, 150, 1225, 150, 960)
    tag(d, 530, 960, "道から 細い通路で入る", HOT, s=30)
    tag(d, 530, 1030, "奥が広い土地", s=30)

def fig_good(d):
    base(d, others=True)
    car(d, 600, 1183); car(d, 840, 1183)
    tag(d, 530, 930, "① 道路から はなれている", HOT, s=30)
    tag(d, 530, 1000, "② 通る人の目が とどきにくい", HOT, s=30)
    tag(d, 530, 1070, "③ 通路を 駐車場に使える", HOT, s=30)

def fig_tsuro(d):
    base(d)
    car(d, 128, 1010, vert=True)
    arrow(d, 60, 960, 100, 960, BLUE, 6); arrow(d, 240, 960, 200, 960, BLUE, 6)
    tag(d, 530, 950, "通路の はば", HOT, s=30)
    tag(d, 530, 1020, "車をとめて 横を歩けるか", s=30)

def fig_hi(d):
    base(d, others=True)
    for x0, y0, x1, y1 in [(330, 990, 330, 900), (600, 800, 515, 800)]:
        arrow(d, x0, y0, x1, y1, BLUE, 6)
    tag(d, 530, 950, "まわりは 家に囲まれやすい", HOT, s=30)
    tag(d, 530, 1020, "光と風の 入り方を見る", s=30)

def fig_koji(d):
    base(d)
    d.line([150, 1205, 150, 800, 190, 800], fill=BLUE, width=12)
    d.ellipse([136, 1191, 164, 1219], fill=BLUE)
    tag(d, 530, 950, "道路から 家までが長い", HOT, s=30)
    tag(d, 530, 1020, "水道などの管も 長くなる", BLUE, s=30)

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
    card(80, "旗ざお地が合いやすい", HOT, ["道路から はなれて|暮らしたい", "土地の費用を|おさえたい"])
    card(560, "ほかの区画も見る", BLUE, ["車が大きい・|台数が多い", "日当たりを|いちばんにしたい"])

z.SCENES = [
    ("図で見る 土地えらび", ["旗ざお地って", "どんな土地？"], fig_cover, ["良い所3つ・気をつける所3つ", "図でまとめました", "タップして見てください →"]),
    ("良い所 3つ", ["奥まった 落ち着き"], fig_good, ["道路から はなれた奥に 家が建つ", "土地の値段は おさえめの傾向です", "まわりの建物でも 変わります"]),
    ("気をつける所 ①", ["通路の はば"], fig_tsuro, ["車の出し入れ・ドアの開け閉め", "自転車や人が 横を通れるか", "はばは 図面と現地で確かめる"]),
    ("気をつける所 ②", ["日当たりと風"], fig_hi, ["まわりの家との きょりを見る", "窓の位置や 間取りで工夫できる", "朝・昼・夕方に 現地で確かめる"]),
    ("気をつける所 ③", ["工事の費用"], fig_koji, ["水道などを引く きょりが長くなりがち", "工事の車が 入れるかも見る", "土地だけでなく 総額でくらべる"]),
    ("まとめ", ["旗ざお地が合うかは", "暮らし方しだい"], fig_matome, ["分譲地や地域で ちがいます", "図は考え方のイメージです", "通路と日当たりは 現地で見てから"]),
]

if __name__ == "__main__": z.main()
