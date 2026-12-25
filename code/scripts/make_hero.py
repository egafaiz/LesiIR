"""Buat aset hero Beranda dari galeri mini demo: satu kueri PAD-UFES-20 dan empat hasil teratas.

Skor kosinus dihitung dengan mesin pencarian yang sama seperti halaman Demo (fitur M1).
Kueri dipilih yang empat hasil teratasnya paling banyak sekelas, agar contoh mudah dibaca.
Jalankan dari folder code/: python scripts/make_hero.py
"""
import glob, json, os, sys
import numpy as np
from PIL import Image
sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
from core import retrieval as R

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
DEMO = os.path.join(ROOT, "assets", "demo"); OUT = os.path.join(ROOT, "assets", "hero")
gf = sorted(glob.glob(f"{DEMO}/ham/*.jpg")); gy = [os.path.basename(f).split("_")[0] for f in gf]
Gf = R.features_m1([R.load_image(f) for f in gf])
best = None
for qf in sorted(glob.glob(f"{DEMO}/pad/*.jpg")):
    qy = os.path.basename(qf).split("_")[0]
    Q = R.feature_m1(R.load_image(qf))[None, :]
    Z = R.zscore_by_gallery(np.vstack([Gf, Q]), np.arange(len(Gf)))
    order, cos, _ = R.search(Z[-1:], Z[:-1], R.Params())
    top = order[0][:4]
    hits = sum(gy[i] == qy for i in top)
    score = (hits, float(np.mean([cos[0, i] for i in top])))
    if best is None or score > best[0]:
        best = (score, qf, qy, top, cos)
(_, qf, qy, top, cos) = best
def thumb(src, dst):
    im = Image.open(src).convert("RGB"); w, h = im.size; s = min(w, h)
    im = im.crop(((w - s) // 2, (h - s) // 2, (w - s) // 2 + s, (h - s) // 2 + s)).resize((200, 200))
    im.save(dst, quality=82)
thumb(qf, f"{OUT}/q.jpg")
items = []
for n, i in enumerate(top, 1):
    thumb(gf[i], f"{OUT}/r{n}.jpg")
    items.append({"file": f"r{n}.jpg", "kelas": gy[i], "cos": round(float(cos[0, i]), 2), "sama": gy[i] == qy})
json.dump({"kueri": {"file": "q.jpg", "kelas": qy, "nama": os.path.basename(qf)}, "hasil": items}, open(f"{OUT}/hero.json", "w"), indent=1)
print(qf, qy, items)
