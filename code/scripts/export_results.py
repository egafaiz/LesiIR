"""Ekspor hasil untuk capsule CodeOcean: tabel CSV, grafik PNG, dan keluaran demo pencarian mini.

Semua angka dibaca dari data/ (keluaran eksperimen laporan) atau dihitung ulang pada galeri mini bawaan.
Hasil ditulis ke /results (CodeOcean) atau ./results bila folder itu tidak ada."""
import glob
import os
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
sys.path.insert(0, str(ROOT))

import matplotlib

matplotlib.use("Agg")
import matplotlib.pyplot as plt
import numpy as np
import pandas as pd

from core import retrieval as R
from core.config import MODEL_COLOR, MODEL_ORDER

OUT = Path("/results") if Path("/results").is_dir() else ROOT.parent / "results"
OUT.mkdir(parents=True, exist_ok=True)
D = ROOT / "data" if (ROOT / "data").is_dir() else ROOT.parent / "data"


def tabel():
    for fn in ["hasil_S1.csv", "hasil_S2_S3.csv", "hasil_S4_mentah.csv"]:
        pd.read_csv(D / fn).to_csv(OUT / fn, index=False)
    raw = pd.read_csv(D / "hasil_S4_mentah.csv")
    kol = ["P@1", "P@5", "P@10", "mAP", "macro-mAP", "macro-P@5"]
    raw.groupby(["model", "persen_lokal"])[kol].agg(["mean", "std"]).round(4).to_csv(OUT / "S4_ringkas_dari_mentah.csv")


def grafik():
    s1 = pd.read_csv(D / "hasil_S1.csv", index_col=0).loc[MODEL_ORDER]
    s2 = pd.read_csv(D / "hasil_S2_S3.csv", index_col=0).loc[MODEL_ORDER]
    fig, ax = plt.subplots(1, 2, figsize=(11, 4), sharey=True)
    for a, df, t in zip(ax, (s1, s2), ("S1 per citra (bocor)", "S2 per lesi")):
        a.bar(MODEL_ORDER, df["mAP"], color=[MODEL_COLOR[m] for m in MODEL_ORDER],
              yerr=df["mAP_sd"], capsize=3)
        a.set_title(f"mAP, {t}")
        a.set_ylim(0, 1)
    fig.tight_layout()
    fig.savefig(OUT / "mAP_S1_S2.png", dpi=150)
    plt.close(fig)


def demo_mini():
    """Pencarian M1 pada galeri mini (42 ubin): ilustrasi, bukan reproduksi hasil laporan."""
    ham = sorted(glob.glob(str(ROOT / "assets/demo/ham/*.jpg")))
    pad = sorted(glob.glob(str(ROOT / "assets/demo/pad/*.jpg")))
    yg = np.array([os.path.basename(f).split("_")[0] for f in ham])
    yq = np.array([os.path.basename(f).split("_")[0] for f in pad])
    G = R.features_m1([R.load_image(f) for f in ham])
    Q = R.features_m1([R.load_image(f) for f in pad])
    Z = R.zscore_by_gallery(np.vstack([G, Q]), np.arange(len(G)))
    rows = []
    for name, p in [("M1", R.Params()), ("M1+whitening", R.Params(whiten=True, whiten_dim=32)),
                    ("M1+rerank", R.Params(rerank=True, k1=10, k2=3))]:
        order, _, _ = R.search(Z[len(G):], Z[:len(G)], p)
        rows.append({"konfigurasi": name, **{k: round(v, 3) for k, v in R.evaluate(order, yg, yq).items()}})
    pd.DataFrame(rows).to_csv(OUT / "demo_mini_metrik.csv", index=False)


if __name__ == "__main__":
    tabel()
    grafik()
    demo_mini()
    print("Selesai ->", OUT)
