import plotly.graph_objects as go
import streamlit as st

from core import charts as C
from core import data as D
from core import insights as I
from core import ui
from core.config import MODEL_COLOR, MODEL_NAME, MODEL_ORDER


def render():
    ui.page_head("Kebocoran lesi", "Seberapa besar pembagian per citra menggelembungkan hasil?",
                 "Satu lesi sering punya beberapa foto. Bila foto-foto itu terbagi ke galeri dan kueri, model tinggal "
                 "mengenali lesi yang sama.")
    L = I.leakage()
    ui.kpi_row([
        (f"{D.fmt(L['dP1_min'])}–{D.fmt(L['dP1_max'])}", "penurunan P@1, S1 → S2", "rentang lima model"),
        (f"{D.fmt(L['dmAP_min'])}–{D.fmt(L['dmAP_max'])}", "penurunan mAP, S1 → S2", "rentang lima model", True),
        (f"{D.fmt_pct(L['rho_min'], 0)}–{D.fmt_pct(L['rho_max'], 0)}", "ρ1 pada S1", "kueri yang peringkat 1-nya sesama lesi"),
    ])
    st.write("")
    tab1, tab2, tab3 = st.tabs(["S1 vs S2", "Ukuran ρ1", "Simulasi analitik"])

    with tab1:
        k = st.selectbox("Metrik", ["P@1", "P@5", "P@10", "mAP", "macro-mAP", "macro-P@5"], key="k_met")
        a, b = D.s1().loc[MODEL_ORDER, k], D.s2().loc[MODEL_ORDER, k]
        ui.chart(C.dumbbell(a, b, ("S1 per citra (bocor)", "S2 per lesi"), f"{k}: S1 dan S2"), key="k_db", height=400)
        tbl = (a - b).rename("Selisih S1 − S2").to_frame()
        tbl.insert(0, "S1", a)
        tbl.insert(1, "S2", b)
        tbl.index = [f"{m} · {MODEL_NAME[m]}" for m in tbl.index]
        st.dataframe(tbl.style.format("{:.3f}"), width="stretch")
        ui.callout("Semua model turun dari S1 ke S2, tetapi penurunannya sedang. Artinya kebocoran nyata, namun "
                   "sebagian besar kemampuan mencari kasus mirip tetap ada setelah lesi dipisahkan.")

    with tab2:
        rho = D.s1().loc[MODEL_ORDER, "rho1"]
        fig = go.Figure(go.Bar(x=MODEL_ORDER, y=rho.values, marker_color=[MODEL_COLOR[m] for m in MODEL_ORDER],
                               text=[D.fmt_pct(v, 1) for v in rho.values], textposition="outside"))
        fig.update_layout(title="ρ1 pada S1: porsi kueri dengan peringkat 1 dari lesi yang sama", yaxis_title="ρ1",
                          showlegend=False)
        fig.update_yaxes(range=[0, rho.max() * 1.25], tickformat=".0%")
        ui.chart(fig, key="k_rho")
        st.caption("ρ1 bernilai 0 pada S2 menurut konstruksi, karena lesi sama tidak pernah berada di kedua sisi.")

    with tab3:
        ui.callout("<b>Perhitungan analitik, bukan hasil eksperimen.</b> Memakai distribusi jumlah citra per lesi "
                   "HAM10000 dan asumsi pembagian acak per citra. Rumus: P = Σₖ k·nₖ·(1 − f^(k−1)) / N.", warn=True)
        f = st.slider("Porsi citra uji (f)", 0.05, 0.50, 0.20, 0.05, format="%.2f", key="k_f")
        r = I.leakage_analytic(f)
        c1, c2 = st.columns(2)
        c1.markdown(ui.kpi(D.fmt_pct(r["share_with_sibling"]), "citra uji yang punya “saudara” di galeri",
                           f"pada f = {D.fmt(f, 2)}"), unsafe_allow_html=True)
        c2.markdown(ui.kpi(D.fmt_pct(r["share_multi"]), "citra dari lesi berfoto ganda", "tidak bergantung pada f", True),
                    unsafe_allow_html=True)
        xs = [i / 100 for i in range(5, 51)]
        ys = [I.leakage_analytic(x)["share_with_sibling"] for x in xs]
        fig = go.Figure(go.Scatter(x=xs, y=ys, mode="lines", line=dict(color="#D55E00", width=3)))
        fig.add_trace(go.Scatter(x=[f], y=[r["share_with_sibling"]], mode="markers", marker=dict(size=13, color="#0B3C5D"),
                                 showlegend=False))
        fig.update_layout(title="Porsi citra uji yang punya saudara di galeri menurut porsi uji",
                          xaxis_title="Porsi citra uji", yaxis_title="Porsi", showlegend=False)
        fig.update_xaxes(tickformat=".0%")
        fig.update_yaxes(tickformat=".0%", range=[0, 0.6])
        ui.chart(fig, key="k_sim")
    ui.footer()
