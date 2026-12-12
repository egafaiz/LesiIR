import pandas as pd
import streamlit as st

from core import charts as C
from core import data as D
from core import insights as I
from core import ui
from core.config import CHANCE_S4_P1, METRICS, MODEL_NAME, MODEL_ORDER


def render():
    ui.page_head("Lintas perangkat (S4)", "Kueri foto ponsel, galeri dermoskopi",
                 "Kueri berasal dari PAD-UFES-20. Galeri berisi HAM10000 ditambah 0%, 10%, atau 25% pasien PAD-UFES-20 "
                 "(galeri lokal). Rerata tiga benih.")
    G = I.s4_gain("P@1")
    ui.kpi_row([
        (D.fmt(G["M3"][0]), "P@1 M3 tanpa galeri lokal", f"tebakan acak ≈ {D.fmt(CHANCE_S4_P1)}"),
        (D.fmt(G["M3"][10]), "P@1 M3 dengan 10% lokal", f"naik {D.fmt(G['M3'][10] - G['M3'][0])}", True),
        (D.fmt(G["M3"][25]), "P@1 M3 dengan 25% lokal", f"naik {D.fmt(G['M3'][25] - G['M3'][0])}"),
    ])
    st.write("")
    long = D.long_s4()
    t1, t2, t3 = st.tabs(["Kurva", "Per benih", "Tabel"])
    with t1:
        c1, c2 = st.columns([1, 2])
        met = c1.selectbox("Metrik", METRICS, key="s4_met")
        mods = c2.multiselect("Model", MODEL_ORDER, default=MODEL_ORDER, format_func=lambda m: f"{m} · {MODEL_NAME[m]}", key="s4_mod")
        if mods:
            fig = C.line_models(long, met, mods, title=f"{met} menurut porsi galeri lokal")
            if met == "P@1":
                fig.add_hline(y=CHANCE_S4_P1, line_dash="dot", line_color="#4D5C6A",
                              annotation_text="tebakan acak", annotation_position="bottom right")
            ui.chart(fig, key="s4_line", height=460)
        ui.callout("Tanpa pasien lokal, P@1 semua model tetap di bawah 0,25. Menambah 10% pasien lokal ke galeri "
                   "menaikkan P@1 tajam; tambahan dari 10% ke 25% jauh lebih kecil.")
    with t2:
        met2 = st.selectbox("Metrik", METRICS, key="s4_met2")
        raw = D.s4_mentah()
        pct = st.radio("Galeri lokal", [0, 10, 25], horizontal=True, format_func=lambda p: f"{p}%", key="s4_p")
        x = raw[raw.persen_lokal == pct].pivot(index="model", columns="seed", values=met2).loc[MODEL_ORDER]
        x.columns = [f"benih {c}" for c in x.columns]
        st.dataframe(x.style.format("{:.3f}").background_gradient(cmap="Blues", axis=None), width="stretch")
        d = I.seed_consistency(met2)[pct]
        st.caption("Selisih Usulan − M3 per benih: " + ", ".join(f"{k} → {D.fmt_delta(v)}" for k, v in d.items()))
    with t3:
        g = D.s4_ringkas()
        out = g.xs("mean", axis=1, level=1).round(3)
        out.index = [f"{m} · {p}%" for m, p in out.index]
        st.dataframe(out, width="stretch")
        st.download_button("Unduh data mentah per benih (CSV)", D.csv_bytes(D.s4_mentah(), index=False),
                           "hasil_S4_mentah.csv", "text/csv")
    ui.footer()
