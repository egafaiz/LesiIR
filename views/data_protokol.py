import pandas as pd
import plotly.graph_objects as go
import streamlit as st

from core import data as D
from core import insights as I
from core import ui
from core.config import CLASS_COLOR, CLASS_LABEL


def _bar(items: dict, title: str, name_key="nama"):
    keys = list(items)
    n = [items[k]["n"] for k in keys]
    fig = go.Figure(go.Bar(x=n, y=[f"{k} · {items[k][name_key]}" for k in keys], orientation="h",
                           marker_color=[CLASS_COLOR.get(k, "#888") for k in keys],
                           text=[D.fmt(v, 0) for v in n], textposition="outside",
                           hovertemplate="%{y}: %{x:,} citra<extra></extra>"))
    fig.update_layout(title=title, xaxis_title="Jumlah citra", showlegend=False, margin=dict(l=10, r=70, t=60, b=40))
    fig.update_yaxes(autorange="reversed")
    fig.update_xaxes(range=[0, max(n) * 1.25])
    return fig


def render():
    d = D.distribusi()
    m = D.meta()
    ui.page_head("Data dan protokol", "Dua dataset, lima kelas bersama",
                 "HAM10000 menjadi galeri dermoskopi. PAD-UFES-20 menjadi kueri foto ponsel pada skenario lintas perangkat.")

    ui.kpi_row([
        (D.fmt(m["n_ham"], 0), "citra HAM10000", "dermoskopi, 7 kelas"),
        (D.fmt(m["n_lesi_ham"], 0), "lesi unik HAM10000", "rerata 1,34 citra per lesi", True),
        (D.fmt(m["n_pad_5kelas"], 0), "foto PAD-UFES-20", "5 kelas bersama setelah SCC dikeluarkan"),
        (D.fmt(m["n_pasien_pad"], 0), "pasien PAD-UFES-20", "dasar pembagian galeri lokal", True),
    ])
    st.write("")

    t1, t2, t3, t4 = st.tabs(["Komposisi kelas", "Contoh citra", "Pemetaan kelas", "Protokol pembagian"])

    with t1:
        c1, c2 = st.columns(2)
        with c1:
            ui.chart(_bar(d["ham_kelas"], "HAM10000 (7 kelas)"), key="d_ham")
        with c2:
            ui.chart(_bar(d["pad_kelas"], "PAD-UFES-20 (5 kelas bersama)"), key="d_pad")
        ham_n = {k: v["n"] for k, v in d["ham_kelas"].items()}
        ui.callout(f"<b>Ketimpangan kelas.</b> Nevus melanositik mencakup {D.fmt_pct(ham_n['nv'] / sum(ham_n.values()))} "
                   "citra HAM10000. Karena itu P@1 saja menyesatkan: menebak “nevus” untuk semua kueri sudah "
                   f"memberi P@1 sekitar {D.fmt(0.669)} pada S2. Makalah melaporkan juga macro-mAP dan macro-P@5.", warn=True)

    with t2:
        st.caption("Ubin 224×224 piksel dari galeri mini bawaan (6 per kelas). Ini cuplikan, bukan seluruh dataset.")
        ds = st.radio("Dataset", ["HAM10000", "PAD-UFES-20"], horizontal=True, key="dtl_ds")
        sub = "ham" if ds == "HAM10000" else "pad"
        classes = list(d["ham_kelas"]) if sub == "ham" else list(d["pad_kelas"])
        pick = st.selectbox("Kelas", classes, format_func=lambda k: f"{k} · {CLASS_LABEL.get(k, k)}", key="dtl_cls")
        cols = st.columns(6)
        for i, col in enumerate(cols, 1):
            p = D.ASSETS / "demo" / sub / f"{pick}_{i}.jpg"
            if p.exists():
                col.image(str(p), width="stretch")
        ui.callout("Citra dermoskopi tampil berbingkai bulat dengan pencahayaan seragam. Foto ponsel punya latar, "
                   "pencahayaan, dan jarak yang beragam. Perbedaan inilah yang menjatuhkan hasil pada skenario S4.")

    with t3:
        rows = []
        for k, v in d["pad_kelas"].items():
            rows.append({"Kelas bersama": k, "Nama": v["nama"], "HAM10000 (n)": d["ham_kelas"][k]["n"],
                         "Kode PAD-UFES-20": v["kode"], "PAD-UFES-20 (n)": v["n"]})
        df = pd.DataFrame(rows)
        st.dataframe(df, hide_index=True, width="stretch")
        st.caption(f"Kelas SCC pada PAD-UFES-20 ({d['pad_scc_dikeluarkan']} foto) dikeluarkan karena tidak punya "
                   "padanan di HAM10000. Kelas df dan vasc di HAM10000 tidak punya padanan di PAD-UFES-20 dan "
                   "hanya hadir di galeri.")
        st.download_button("Unduh tabel pemetaan (CSV)", D.csv_bytes(df, index=False), "pemetaan_kelas.csv", "text/csv")

    with t4:
        ui.steps([
            ("Gabung lesi hampir kembar", f"{D.fmt(m['audit_duplikat_penggabungan'], 0)} penggabungan lesi ditemukan lewat audit "
             "kosinus fitur M3 ≥ 0,95, supaya satu lesi tidak terbelah ke dua sisi."),
            ("Bagi per lesi (S2)", "Semua citra satu lesi masuk ke satu lipatan yang sama. Validasi silang 5 lipatan; "
             "rerata dan simpangan baku antarlipatan dilaporkan."),
            ("Bagi per citra (S1)", "Pembanding yang sengaja bocor: citra dari lesi sama bisa jatuh ke galeri dan kueri."),
            ("Lintas perangkat (S4)", "Kueri PAD-UFES-20, galeri HAM10000 ditambah 0%, 10%, atau 25% pasien lokal; "
             "tiga benih (17, 42, 123)."),
        ])
        dist = d["citra_per_lesi"]
        fig = go.Figure(go.Bar(x=[f"{k} citra" for k in dist], y=list(dist.values()), marker_color="#0B3C5D",
                               text=[D.fmt(v, 0) for v in dist.values()], textposition="outside"))
        fig.update_layout(title="Jumlah lesi menurut banyaknya citra per lesi (HAM10000)", yaxis_title="Jumlah lesi",
                          showlegend=False)
        fig.update_yaxes(range=[0, 6300])
        ui.chart(fig, key="d_perlesi")
        L = I.leakage_analytic(0.2)
        ui.callout(f"<b>Mengapa pembagian per lesi penting.</b> {D.fmt(L['lesions_multi'], 0)} dari {D.fmt(L['lesions'], 0)} lesi "
                   f"punya lebih dari satu citra, mencakup {D.fmt_pct(L['share_multi'])} citra. Lihat halaman "
                   "<i>Kebocoran lesi</i> untuk simulasinya.")
    ui.footer()
