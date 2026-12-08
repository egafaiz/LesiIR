import pandas as pd
import streamlit as st

from core import charts as C
from core import data as D
from core import ui
from core.config import METRIC_DESC, METRICS, MODEL_DESC, MODEL_NAME, MODEL_ORDER


def render():
    ui.page_head("Hasil utama", "S1 dan S2: lima model, enam metrik",
                 "Bandingkan model pada pembagian per citra (S1, bocor) dan per lesi (S2, bebas bocor).")

    c1, c2 = st.columns([1, 2])
    skenario = c1.radio("Skenario", ["S2 per lesi (bebas bocor)", "S1 per citra (bocor)"], key="h_sk")
    models = c2.multiselect("Model", MODEL_ORDER, default=MODEL_ORDER, format_func=lambda m: f"{m} · {MODEL_NAME[m]}",
                            key="h_mod")
    if not models:
        st.info("Pilih minimal satu model.")
        return
    s2_mode = skenario.startswith("S2")
    df = D.s2().loc[MODEL_ORDER] if s2_mode else D.s1().loc[MODEL_ORDER]
    long = D.long_s1s2()
    long = long[long.skenario == ("S2 per lesi" if s2_mode else "S1 per citra")]

    best = {k: df.loc[models, k].idxmax() for k in METRICS}
    ui.kpi_row([
        (best["P@1"], "P@1 tertinggi", D.fmt(df.loc[best["P@1"], "P@1"])),
        (best["mAP"], "mAP tertinggi", D.fmt(df.loc[best["mAP"], "mAP"]), True),
        (best["macro-mAP"], "macro-mAP tertinggi", D.fmt(df.loc[best["macro-mAP"], "macro-mAP"])),
        (best["macro-P@5"], "macro-P@5 tertinggi", D.fmt(df.loc[best["macro-P@5"], "macro-P@5"]), True),
    ])
    st.write("")

    tab1, tab2, tab3, tab4 = st.tabs(["Grafik batang", "Radar", "Tabel", "Peringkat"])
    with tab1:
        sel = st.multiselect("Metrik", METRICS, default=["P@1", "P@5", "mAP", "macro-mAP"], key="h_met")
        err = st.toggle("Tampilkan simpangan baku antarlipatan", value=True, key="h_err")
        if sel:
            ui.chart(C.grouped_bars(long, sel, models, error=err), key="h_bar", height=470)
        ui.callout("Batang galat menunjukkan simpangan baku antarlipatan (5 lipatan). Selisih yang lebih kecil daripada "
                   "galat itu belum tentu bermakna; untuk Usulan vs M3 lihat uji bootstrap di halaman Ablasi.")
    with tab2:
        rm = st.multiselect("Metrik pada radar (minimal 3)", METRICS, default=["P@1", "P@5", "P@10", "mAP", "macro-mAP", "macro-P@5"],
                            key="h_rm")
        if len(rm) >= 3:
            ui.chart(C.radar(df, models, rm, "Profil model"), key="h_rad", height=520)
        else:
            st.info("Pilih minimal tiga metrik.")
    with tab3:
        shown = df.loc[models, METRICS].copy()
        shown.index = [f"{m} · {MODEL_NAME[m]}" for m in shown.index]
        st.dataframe(shown.style.format("{:.3f}").background_gradient(cmap="Blues", axis=0), width="stretch")
        sd = df.loc[models, [f"{k}_sd" for k in METRICS]]
        with st.expander("Simpangan baku antarlipatan"):
            st.dataframe(sd.style.format("{:.4f}"), width="stretch")
        st.download_button("Unduh tabel (CSV)", D.csv_bytes(df.loc[models]), "hasil_" + ("S2" if s2_mode else "S1") + ".csv", "text/csv")
    with tab4:
        k = st.selectbox("Urutkan menurut", METRICS, index=3, key="h_rk")
        r = df.loc[models, k].sort_values(ascending=False)
        out = pd.DataFrame({"Peringkat": range(1, len(r) + 1), "Model": [f"{m} · {MODEL_NAME[m]}" for m in r.index],
                            k: r.values.round(3)})
        st.dataframe(out, hide_index=True, width="stretch")
        st.caption(METRIC_DESC.get(k, ""))

    with st.expander("Apa arti kelima model?"):
        for m in MODEL_ORDER:
            st.markdown(f"**{m} · {MODEL_NAME[m]}**: {MODEL_DESC[m]}")
    ui.footer()
