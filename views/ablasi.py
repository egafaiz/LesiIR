import pandas as pd
import plotly.graph_objects as go
import streamlit as st

from core import charts as C
from core import data as D
from core import insights as I
from core import ui
from core.config import ABLASI_NAME, ABLASI_ORDER, ABLASI_PARTS, METRICS, MODEL_COLOR


def render():
    ui.page_head("Ablasi", "Apa yang sebenarnya dikerjakan tiap komponen?",
                 "Metode usulan menggabungkan tampilan dihedral (D), whitening (W), dan re-ranking k-reciprocal (R) "
                 "di atas fitur DINOv2 (M3).")
    s2 = D.s2()
    U = I.usulan_vs_m3()
    ui.kpi_row([
        (D.fmt_delta(U["diff"]), "selisih mAP Usulan − M3", f"CI 95% [{D.fmt(U['lo'])}; {D.fmt(U['hi'])}]"),
        (D.fmt(U["mp5_usulan"]), "macro-P@5 Usulan", f"M3: {D.fmt(U['mp5_m3'])}", True),
        ("DWR", "konfigurasi lengkap", "sama dengan Usulan"),
    ])
    st.write("")
    t1, t2, t3 = st.tabs(["Grafik ablasi", "Tabel konfigurasi", "Uji bootstrap"])
    with t1:
        k = st.selectbox("Metrik", METRICS, index=3, key="a_met")
        v = s2.loc[ABLASI_ORDER, k]
        sd = s2.loc[ABLASI_ORDER, f"{k}_sd"]
        cols = ["#009E73", "#9FB6CC", "#56B4E9", "#D55E00", "#8A8F98"]
        fig = go.Figure(go.Bar(x=[ABLASI_NAME[a] for a in ABLASI_ORDER], y=v.values, marker_color=cols,
                               error_y=dict(type="data", array=sd.values, thickness=1.2, width=4),
                               text=[D.fmt(x, 3) for x in v.values], textposition="inside", insidetextanchor="start", textfont=dict(color="white", size=13)))
        fig.update_layout(title=f"{k} menurut konfigurasi (S2)", yaxis_title=k, showlegend=False)
        fig.update_yaxes(range=[0, min(1.05, float((v + sd).max()) * 1.15)])
        ui.chart(fig, key="a_bar", height=430)
        ui.callout("Pada mAP, whitening menurunkan hasil dan re-ranking hanya memulihkan sedikit. Pada macro-P@5, "
                   "whitening menaikkan nilai kelas langka. Pilih metrik sesuai tujuan: urutan keseluruhan atau pemerataan antarkelas.")
    with t2:
        rows = []
        for a in ABLASI_ORDER:
            dh, wh, rr = ABLASI_PARTS[a]
            rows.append({"Konfigurasi": ABLASI_NAME[a], "Dihedral": "✓" if dh else "",
                         "Whitening": "✓" if wh else "", "Re-ranking": "✓" if rr else "",
                         **{m: s2.loc[a, m] for m in ["P@1", "mAP", "macro-mAP", "macro-P@5"]}})
        df = pd.DataFrame(rows)
        st.dataframe(df.style.format({m: "{:.3f}" for m in ["P@1", "mAP", "macro-mAP", "macro-P@5"]}),
                     hide_index=True, width="stretch")
        st.download_button("Unduh (CSV)", D.csv_bytes(df, index=False), "ablasi_S3.csv", "text/csv")
    with t3:
        ui.callout("Bootstrap berkelompok pada tingkat lesi (B = 2000): lesi, bukan citra, yang diambil ulang, sehingga "
                   "citra dari lesi sama tetap bersama.")
        fig = go.Figure()
        fig.add_trace(go.Scatter(x=[U["lo"], U["hi"]], y=[0, 0], mode="lines", line=dict(color="#0B3C5D", width=8),
                                 name="CI 95%"))
        fig.add_trace(go.Scatter(x=[U["diff"]], y=[0], mode="markers", marker=dict(size=16, color="#D55E00"),
                                 name="Selisih"))
        fig.add_vline(x=0, line_dash="dash", line_color="#4D5C6A")
        fig.update_layout(title="Selisih mAP Usulan − M3", xaxis_title="Selisih mAP", height=240,
                          yaxis=dict(visible=False, range=[-1, 1]))
        fig.update_xaxes(range=[min(U["lo"], -0.01) * 1.2, 0.01], tickformat=".3f")
        ui.chart(fig, key="a_boot")
        st.markdown(f"Selisih **{D.fmt_delta(U['diff'], 4)}** dengan CI 95% [{D.fmt(U['lo'], 4)}; {D.fmt(U['hi'], 4)}]. "
                    "Interval seluruhnya di bawah nol: Usulan lebih rendah daripada M3 pada mAP, secara konsisten "
                    "pada pengambilan ulang lesi.")
    ui.footer()
