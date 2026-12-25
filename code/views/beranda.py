import streamlit as st

from core import data as D
from core import insights as I
from core import ui
from core.config import MODEL_NAME


def render():
    m = D.meta()
    ui.hero("Final Project · Temu Kembali Citra",
            "Mencari kasus lesi kulit yang mirip, lintas perangkat dan tanpa kebocoran",
            "Dashboard ini merangkum eksperimen temu kembali citra pada HAM10000 (dermoskopi) dan PAD-UFES-20 "
            "(foto ponsel): lima model fitur, empat skenario, dan protokol pembagian per lesi.")

    if ui.PAGE_REGISTRY:  # kosong saat halaman diuji tanpa app.py
        with st.container(key="cta"):
            c1, c2, _ = st.columns([1.35, 1.1, 3])
            c1.page_link(ui.PAGE_REGISTRY["Demo pencarian"], label="Coba demo pencarian", icon=":material/image_search:")
            c2.page_link(ui.PAGE_REGISTRY["Hasil utama"], label="Lihat hasil", icon=":material/bar_chart:")
        st.write("")

    ui.kpi_row([
        (D.fmt(m["n_ham"], 0), "citra HAM10000", f'{D.fmt(m["n_lesi_ham"], 0)} lesi, 7 kelas'),
        (D.fmt(m["n_pad_5kelas"], 0), "foto PAD-UFES-20", f'{D.fmt(m["n_pasien_pad"], 0)} pasien, 5 kelas bersama', True),
        (D.fmt(m["audit_duplikat_penggabungan"], 0), "penggabungan lesi hampir kembar", "audit kosinus M3 ≥ 0,95"),
        ("5 × 4", "model × skenario", f'{m["n_folds"]} lipatan; S4 dengan 3 benih', True),
    ])

    st.markdown("### Temuan utama")
    L = I.leakage()
    U = I.usulan_vs_m3()
    G = I.s4_gain("P@1")
    s2 = D.s2()
    c1, c2 = st.columns(2)
    with c1:
        st.markdown(ui.card(
            "Kebocoran lesi nyata, tetapi sedang",
            f"P@1 turun {D.fmt(L['dP1_min'])} sampai {D.fmt(L['dP1_max'])} dari S1 (per citra) ke S2 (per lesi). "
            f"Pada S1, {D.fmt_pct(L['rho_min'], 0)} sampai {D.fmt_pct(L['rho_max'], 0)} kueri mendapat peringkat "
            "pertama dari lesi yang sama.", "Temuan 1"), unsafe_allow_html=True)
    with c2:
        st.markdown(ui.card(
            "Metode usulan tidak memperbaiki mAP",
            f"Selisih mAP Usulan terhadap M3 {D.fmt_delta(U['diff'])} (CI 95% [{D.fmt(U['lo'])}; {D.fmt(U['hi'])}]). "
            f"Usulan unggul pada macro-P@5: {D.fmt(U['mp5_usulan'])} dibanding {D.fmt(U['mp5_m3'])}.",
            "Temuan 2", "dark"), unsafe_allow_html=True)
    st.write("")
    c3, c4 = st.columns(2)
    with c3:
        st.markdown(ui.card(
            "Lintas perangkat jatuh, galeri lokal membantu",
            f"P@1 M3 pada S4: {D.fmt(G['M3'][0])} tanpa pasien lokal di galeri, {D.fmt(G['M3'][10])} dengan 10% "
            f"dan {D.fmt(G['M3'][25])} dengan 25%. Tebakan acak sekitar 0,128.", "Temuan 3"), unsafe_allow_html=True)
    with c4:
        st.markdown(ui.card(
            "Pembanding terlatih unggul pada S1 dan S2",
            f"mAP S2: {D.fmt(s2.loc['PEMB', 'mAP'])} untuk {MODEL_NAME['PEMB']} dibanding "
            f"{D.fmt(s2.loc['M3', 'mAP'])} untuk M3. Pada S4 dengan galeri lokal, P@1-nya lebih rendah daripada Usulan dan M3.",
            "Temuan 4"), unsafe_allow_html=True)

    ui.callout("<b>Catatan jujur.</b> Hipotesis bahwa gabungan tampilan dihedral, whitening, dan re-ranking "
               "memperbaiki fitur DINOv2 tidak terbukti pada mAP. Dashboard ini menampilkan hasil apa adanya, "
               "termasuk yang tidak mendukung hipotesis.", warn=True)

    st.markdown("### Jelajahi dashboard")
    a, b, c = st.columns(3)
    nav = [
        ("Data dan protokol", "Komposisi kelas, contoh citra, pemetaan kelas, dan aturan pembagian data.", "Eksplorasi"),
        ("Hasil utama", "S1 dan S2 untuk lima model: grafik, tabel, radar, dan peringkat per metrik.", "Eksplorasi"),
        ("Kebocoran lesi", "Selisih S1 dan S2, ukuran ρ1, dan simulasi analitik kebocoran.", "Eksplorasi"),
        ("Ablasi dan lintas perangkat", "Peran tiap komponen metode usulan dan hasil S4 per benih.", "Eksplorasi"),
        ("Demo pencarian", "Cari kasus mirip pada galeri mini bawaan atau galeri unggahan sendiri.", "Coba sendiri"),
        ("Metodologi dan glosarium", "Rumus, istilah, keterbatasan, dan daftar referensi.", "Referensi"),
    ]
    for i, (t, d, tag) in enumerate(nav):
        [a, b, c][i % 3].markdown(ui.card(t, d, tag, "sand") + "<div style='height:14px'></div>", unsafe_allow_html=True)
    st.caption("Gunakan menu di sisi kiri untuk berpindah halaman.")

    st.markdown("### Cara membaca angka")
    ui.pills(["Relevansi = kelas diagnosis sama", "P@k = ketepatan k hasil teratas", "mAP = kualitas urutan",
              "macro = rata-rata per kelas", "ρ1 = ukuran kebocoran lesi", "S1 bocor, S2 bebas bocor"])
    ui.footer()
