import pandas as pd
import streamlit as st

from core import charts as C
from core import data as D
from core import ui
from core.config import METRICS, MODEL_NAME, MODEL_ORDER


def render():
    ui.page_head("Bandingkan model", "Selisih antar model, satu metrik, satu skenario",
                 "Heatmap menunjukkan baris dikurangi kolom. Biru berarti baris lebih tinggi.")
    c1, c2 = st.columns(2)
    sk = c1.radio("Skenario", ["S2", "S1"], horizontal=True, key="b_sk")
    met = c2.selectbox("Metrik", METRICS, index=3, key="b_met")
    df = D.s2() if sk == "S2" else D.s1()
    mods = [m for m in MODEL_ORDER if m in df.index]
    v = df.loc[mods, met].values
    z = v[:, None] - v[None, :]
    ui.chart(C.heat(z, mods, mods, f"Selisih {met} ({sk}): baris − kolom", colorbar_title="selisih"), key="b_heat", height=480)

    a, b = st.columns(2)
    m1 = a.selectbox("Model A", mods, index=mods.index("USULAN"), format_func=lambda m: f"{m} · {MODEL_NAME[m]}", key="b_a")
    m2 = b.selectbox("Model B", mods, index=mods.index("M3"), format_func=lambda m: f"{m} · {MODEL_NAME[m]}", key="b_b")
    rows = []
    for k in METRICS:
        x, y = df.loc[m1, k], df.loc[m2, k]
        rows.append({"Metrik": k, m1: x, m2: y, f"{m1} − {m2}": x - y})
    out = pd.DataFrame(rows)
    st.dataframe(out.style.format({c: "{:.3f}" for c in out.columns[1:]}), hide_index=True, width="stretch")
    ui.callout("Selisih kecil belum tentu bermakna. Simpangan baku antarlipatan pada S2 berkisar 0,03–0,05 untuk P@1, "
               "jadi bandingkan selisih dengan galat itu, bukan dengan nol.")
    ui.footer()
