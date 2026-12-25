#!/usr/bin/env python3
"""図解ストーリーズ「土地を見に行く時間は 朝・昼・夜」（2026/12/25 金 12時。土地えらびの豆知識・5回目。12時に出す1回だけの試し）。
kit/zukai.py の部品を使い、図と場面だけをここに書く。数字・金額・割合は出さない。一般的な傾向として書く。
使い方: python3 kit/zukai_jikan.py <出力フォルダ>
"""
import sys, os
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import zukai as z
from zukai import *

NIGHT = (30, 40, 66); SHADE = (120, 110, 100); YEL = (250, 200, 70)

def base(d, night=False):
    if night: d.rounded_rectangle([PX0 - 10, PY0 - 10, PX1 + 10, PY1 + 10], radius=26, fill=NIGHT)
    road_h(d, PX0, PX1, 1130)
    for x in (90, 400, 710): lot(d, x, 800, x + 290, 1120, hot=(x == 400))

def car(d, x, y):
    d.rounded_rectangle([x, y, x + 78, y + 44], radius=10, fill=WHITE, outline=INK, width=3)

def person(d, x, y, col=INK):
    d.ellipse([x - 12, y - 46, x + 12, y - 22], fill=col); d.rounded_rectangle([x - 14, y - 20, x + 14, y + 22], radius=8, fill=col)

def moon(d, x, y, bg=NIGHT):
    d.ellipse([x - 40, y - 40, x + 40, y + 40], fill=YEL); d.ellipse([x - 16, y - 50, x + 56, y + 22], fill=bg)

def fig_cover(d):
    base(d); house(d, 450, 850, 640, 1000)
    f = F(120, False); d.text((545 - d.textlength("?", font=f) / 2, 990), "?", font=f, fill=HOT)
    sun(d, 200, 715, 28); tag(d, 200, 1225, "朝", HOT, s=34, anchor="c")
    sun(d, 545, 705, 36); tag(d, 545, 1225, "昼", HOT, s=34, anchor="c")
    d.ellipse([820, 660, 910, 750], fill=NIGHT); moon(d, 865, 705); tag(d, 855, 1225, "夜", INK, s=34, anchor="c")

def fig_asa(d):
    base(d); house(d, 450, 850, 640, 1000)
    sun(d, 930, 720, 30); tag(d, 870, 720 - 28, "東", s=28, anchor="r")
    car(d, 120, 1153); car(d, 250, 1153); car(d, 380, 1153); car(d, 640, 1153)
    person(d, 800, 1175, BLUE); person(d, 850, 1175, BLUE); person(d, 900, 1175, BLUE)
    tag(d, 90, 680, "車と人の流れ", HOT, s=32); tag(d, 360, 680, "朝の日の入り方", s=32)
    compass(d, 150, 870)

def fig_hiru(d):
    base(d)
    for x in (130, 440, 750):
        d.polygon([(x, 960), (x + 190, 960), (x + 150, 830), (x - 40, 830)], fill=SHADE)   # 北がわに落ちる かげ
        house(d, x, 960, x + 190, 1090)
    tag(d, 90, 680, "日当たり", HOT, s=32); tag(d, 270, 680, "まわりの建物の かげ", s=32)
    compass(d, 950, 720); tag(d, 545, 1226, "南から 日が当たる", (214, 160, 40), s=28, anchor="c")

def fig_yoru(d):
    base(d, night=True); house(d, 450, 850, 640, 1000)
    d.rectangle([500, 900, 540, 940], fill=YEL); d.rectangle([560, 900, 600, 940], fill=YEL)
    moon(d, 930, 720)
    for x in (230, 860):
        d.polygon([(x, 1065), (x - 90, 1220), (x + 90, 1220)], fill=(112, 108, 84))
        d.line([x, 1060, x, 1128], fill=WHITE, width=8); d.ellipse([x - 18, 1040, x + 18, 1076], fill=YEL)
    person(d, 545, 1178, WHITE)
    tag(d, 90, 680, "街灯の明るさ", HOT, s=32); tag(d, 350, 680, "帰り道のようす・音", (70, 84, 120), s=32)

def fig_matome(d):
    def card(x0, title, col, items):
        d.rounded_rectangle([x0, 680, x0 + 296, 1230], radius=20, fill=WHITE, outline=col, width=6)
        tag(d, x0 + 148, 705, title, col, s=38, anchor="c")
        f = F(34, False); y = 830
        for t in items:
            d.ellipse([x0 + 22, y + 16, x0 + 38, y + 32], fill=col)
            for ln in t.split("|"):
                d.text((x0 + 50, y), ln, font=f, fill=INK); y += 52
            y += 40
    card(76, "朝", HOT, ["車と人の|流れ", "朝の日の|入り方"])
    card(392, "昼", (214, 160, 40), ["日当たり", "建物の|かげ"])
    card(708, "夜", (70, 84, 120), ["街灯の|明るさ", "帰り道と|音"])

def fig_yokoku(d):
    d.rounded_rectangle([150, 700, 930, 1210], radius=18, fill=WHITE, outline=LINE, width=4)
    d.rectangle([150, 700, 930, 790], fill=NAVY)
    f = F(40, False); t = "住宅ローン早見表"; d.text((540 - d.textlength(t, font=f) / 2, 718), t, font=f, fill=GOLD)
    for i in range(1, 4): d.line([150, 790 + i * 105, 930, 790 + i * 105], fill=LINE, width=3)
    d.line([420, 790, 420, 1210], fill=LINE, width=3)
    for i in range(4):
        d.rounded_rectangle([190, 825 + i * 105, 380, 860 + i * 105], radius=10, fill=LOT)
        d.rounded_rectangle([480, 825 + i * 105, 870, 860 + i * 105], radius=10, fill=(244, 196, 140))
    f = F(200, False); d.text((675 - d.textlength("?", font=f) / 2, 860), "?", font=f, fill=HOT)

z.SCENES = [
    ("図で見る 土地えらび", ["土地を見に行く", "時間は いつ？"], fig_cover, ["朝・昼・夜で 見える所が変わります", "図でまとめました", "タップして見てください →"]),
    ("見る時間 ①", ["朝に見る所"], fig_asa, ["通勤・通学の時間の 車と人の流れ", "朝の日が どこから入るか", "ゴミ置き場のようすも わかります"]),
    ("見る時間 ②", ["昼に見る所"], fig_hiru, ["日当たりと かげの落ち方", "まわりの建物の かげも見る", "季節で かげの長さは変わります"]),
    ("見る時間 ③", ["夜に見る所"], fig_yoru, ["街灯の明るさと 帰り道のようす", "車や まわりの音の聞こえ方", "昼とは 印象が変わることがあります"]),
    ("まとめ", ["時間を変えて", "何度か見に行く"], fig_matome, ["分譲地や地域で ちがいます", "図は考え方のイメージです", "平日と休日でも ようすは変わります"]),
    ("今夜20時 リール公開", ["払う合計は", "いくら？"], fig_yokoku, ["住宅ローン早見表 その15", "今夜20時に 公開します", "その1〜14は プロフィールから"]),
]

if __name__ == "__main__": z.main()
