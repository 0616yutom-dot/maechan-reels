#!/usr/bin/env python3
"""図解ストーリーズ「6つの区画 1番人気はどこ？」（クイズ→順位の型）。2026/12/18 BOSS指示「どこが1番人気？などの投稿も」。
使い方: python3 kit/zukai_ninki.py <出力フォルダ>
順位は「一般に先に売れやすい傾向」で、数字・割合は出さない。最後に「分譲地や地域でちがう」と必ず入れる。図は kit/zukai.py の部品で描く。
"""
import sys, os
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import zukai as z
from PIL import Image

POS = {"A": (90, 690), "B": (350, 690), "C": (610, 690), "D": (90, 1010), "E": (350, 1010), "F": (610, 1010)}

def plan(hot=(), badge=None, dim=()):
    badge = badge or {}
    def fig(d):
        z.road_h(d, z.PX0, 880, 910); z.road_v(d, 880, 660, 1250)
        d.rectangle([880, 910, 970, 1000], fill=z.ROAD)
        for k, (x, y) in POS.items():
            z.lot(d, x, y, x + 250, y + 210, hot=k in hot)
            f = z.F(96, False); col = z.HOT if k in hot else ((170, 150, 115) if k in dim else z.INK)
            d.text((x + 125 - d.textlength(k, font=f) / 2, y + 50), k, font=f, fill=col)
            if k in badge: z.tag(d, x + 125, y + 12, badge[k], z.HOT if k in hot else z.INK, anchor="c", s=30)
        z.compass(d, 925, 730); z.sun(d, 925, 1185, r=22)
    return fig

SCENES = [
    ("クイズ", ["6つの区画", "1番人気はどこ？"], plan(), ["先に売れやすいのは どれでしょう", "A〜Fから えらんでください", "答えは 次へ →"]),
    ("第3位", ["F 北がわ道路の角"], plan(hot="F", badge={"F": "3位"}, dim="ABCDE"), ["2方向が道路で 明るく開放的", "車も入れやすい区画です", "庭は 奥に取りやすい"]),
    ("第2位", ["A・B 南がわ道路"], plan(hot="AB", badge={"A": "2位", "B": "2位"}, dim="CDEF"), ["リビングと庭に 日が入りやすい", "道路からの人目は", "へいや植木で くふうします"]),
    ("第1位", ["C 南東の角"], plan(hot="C", badge={"C": "1位"}, dim="ABDEF"), ["南と東の 2方向が道路", "朝から日が入りやすく 先に売れやすい", "そのぶん 値段は高めになりがち"]),
    ("ねらい目", ["D・E 北がわ道路"], plan(hot="DE", badge={"D": "ねらい目", "E": "ねらい目"}, dim="ABCF"), ["値段は おさえめになりやすい", "庭とリビングを奥に取れて 人目が少なめ", "建物のくふうで 明るさは変わります"]),
    ("まとめ", ["人気の順と", "合う順はちがう"], plan(hot="C", badge={"C": "1位", "A": "2位", "B": "2位", "F": "3位", "D": "ねらい目", "E": "ねらい目"}), ["順位は 一般的なけいこうです", "分譲地や地域で ちがいます", "暮らし方に合う区画を えらぶ"]),
]

def main():
    out = sys.argv[1]; os.makedirs(out, exist_ok=True); ims = []
    for n, s in enumerate(SCENES):
        im = z.render(s, n, len(SCENES)); im.save(f"{out}/{n + 1:02d}.jpg", quality=92); ims.append(im)
    sh = Image.new("RGB", (540 * 3, 960 * 2))
    for i, im in enumerate(ims): sh.paste(im.resize((540, 960)), (540 * (i % 3), 960 * (i // 3)))
    sh.save(f"{out}/_sheet.jpg", quality=88); print(out, len(ims))

if __name__ == "__main__": main()
