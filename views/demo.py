"""Demo pencarian. Galeri mini bawaan hanya untuk ilustrasi; bukan reproduksi hasil makalah."""
import glob
import os

import numpy as np
import pandas as pd
import streamlit as st

from core import data as D
from core import retrieval as R
from core import ui
from core.config import CLASS_COLOR, CLASS_LABEL

DEMO = D.ASSETS / "demo"


@st.cache_data(show_spinner="Mengekstrak fitur galeri…")
def _gallery(kind: str):
    files = sorted(glob.glob(str(DEMO / kind / "*.jpg")))
    imgs = [R.load_image(f) for f in files]
    y = [os.path.basename(f).split("_")[0] for f in files]
    return files, y, R.features_m1(imgs)


def _query_feat(img):
    return R.feature_m1(img)[None, :]


def render():
    ui.page_head("Demo pencarian", "Cari kasus yang mirip",
                 "Unggah foto lesi atau pilih contoh, lalu lihat citra galeri yang paling mirip.")
    ui.callout("<b>Ini demo mini, bukan reproduksi hasil makalah.</b> Galeri bawaan hanya 42 ubin dermoskopi, dan fitur "
               "yang dipakai adalah fitur buatan tangan (M1), bukan DINOv2. Angka di halaman ini tidak sebanding dengan "
               "tabel hasil. Bukan alat diagnosis.", warn=True)

    gfiles, gy, Gf = _gallery("ham")
    c1, c2 = st.columns([1, 1])
    with c1:
        src = st.radio("Sumber kueri", ["Contoh PAD-UFES-20", "Unggah sendiri"], horizontal=True, key="dm_src")
        qimg, qlabel = None, None
        if src == "Unggah sendiri":
            up = st.file_uploader("Foto lesi (JPG/PNG)", type=["jpg", "jpeg", "png"], key="dm_up")
            if up:
                qimg = R.load_image(up.getvalue())
        else:
            pf = sorted(glob.glob(str(DEMO / "pad" / "*.jpg")))
            names = [os.path.basename(f)[:-4] for f in pf]
            pick = st.selectbox("Contoh kueri", names, key="dm_pick")
            f = pf[names.index(pick)]
            qimg, qlabel = R.load_image(f), pick.split("_")[0]
        if qimg is not None:
            st.image(qimg, caption="Kueri (224×224)", width=224)
    with c2:
        k = st.slider("Jumlah hasil (k)", 1, 12, 6, key="dm_k")
        whiten = st.toggle("Whitening PCA", value=False, key="dm_w")
        rerank = st.toggle("Re-ranking k-reciprocal", value=False, key="dm_r")
        if rerank:
            k1 = st.slider("k1", 5, 20, 10, key="dm_k1")
            k2 = st.slider("k2", 1, 6, 3, key="dm_k2")
            lam = st.slider("λ", 0.0, 1.0, 0.3, 0.05, key="dm_lam")
        else:
            k1, k2, lam = 10, 3, 0.3
        if whiten:
            wd = st.slider("Dimensi whitening", 8, 40, 32, key="dm_wd")
        else:
            wd = 32

    if qimg is None:
        st.info("Pilih atau unggah satu citra untuk memulai.")
        ui.footer()
        return

    Q = _query_feat(qimg)
    Z = R.zscore_by_gallery(np.vstack([Gf, Q]), np.arange(len(Gf)))
    order, cos, info = R.search(Z[-1:], Z[:-1], R.Params(whiten=whiten, whiten_dim=wd, rerank=rerank, k1=k1, k2=k2, lam=lam))
    idx = order[0][:k]
    st.markdown(f"#### {k} hasil teratas")
    cols = st.columns(min(k, 6))
    for rank, gi in enumerate(idx, 1):
        col = cols[(rank - 1) % len(cols)]
        with col:
            st.image(gfiles[gi], width="stretch")
            lab = gy[gi]
            st.markdown(f"<span class='imgtag' style='background:{CLASS_COLOR.get(lab, '#555')}'>{lab}</span> "
                        f"<span style='font-size:.85rem'>#{rank} · cos {D.fmt(float(cos[0, gi]), 2)}</span>",
                        unsafe_allow_html=True)
    if qlabel:
        rel = np.array([gy[gi] == qlabel for gi in idx], dtype=float)
        st.markdown("#### Evaluasi untuk kueri ini")
        p = rel.mean()
        ap = R.average_precision(rel) if rel.sum() else float("nan")
        n_rel = sum(1 for y in gy if y == qlabel)
        a, b, c = st.columns(3)
        a.metric(f"Presisi@{k}", D.fmt(p, 2))
        b.metric("Kelas kueri", f"{qlabel} · {CLASS_LABEL.get(qlabel, qlabel)}")
        c.metric("Citra relevan di galeri", n_rel)
        st.caption("Hanya untuk satu kueri dan galeri sangat kecil; jangan dibandingkan dengan tabel hasil makalah.")
    with st.expander("Detail teknis"):
        st.write(f"Dimensi fitur akhir: {info['dim']} · galeri: {len(gfiles)} citra · urutan memakai "
                 f"{'jarak k-reciprocal' if rerank else 'kosinus'}.")
        if not R.torch_available():
            st.caption("PyTorch tidak terpasang pada lingkungan ini, jadi ekstraktor DINOv2 tidak aktif. "
                       "Jalur DINOv2 (requirements-ml.txt) belum diuji oleh pengembang dashboard.")
    ui.footer()
