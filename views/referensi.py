import streamlit as st

from core import data as D
from core import ui


def render():
    ui.page_head("Referensi dan unduhan", "Sumber, lisensi data, dan berkas hasil")
    refs = D.referensi()
    t1, t2, t3 = st.tabs(["Unduh data", "Daftar pustaka", "Lisensi dan atribusi"])
    with t1:
        files = [("hasil_S1.csv", "S1 per citra (bocor)"), ("hasil_S2_S3.csv", "S2 per lesi dan ablasi S3"),
                 ("hasil_S4_mentah.csv", "S4 per benih"), ("hasil_S4_ringkas.csv", "S4 ringkasan"),
                 ("results.json", "Metadata dan bootstrap")]
        for fn, desc in files:
            p = D.DATA / fn
            st.download_button(f"{fn} · {desc}", p.read_bytes(), fn, key=f"dl_{fn}")
    with t2:
        q = st.text_input("Cari referensi", key="ref_q")
        n = 0
        for k, v in refs.items():
            if not q or q.lower() in v.lower():
                st.markdown(f"**[{k}]** {v}")
                n += 1
        st.caption(f"{n} dari {len(refs)} referensi.")
    with t3:
        st.markdown(
            "- **HAM10000**: Tschandl dkk., 2018; lisensi CC BY-NC 4.0 (Harvard Dataverse).\n"
            "- **PAD-UFES-20**: Pacheco dkk., 2020; lisensi CC BY 4.0 (Mendeley Data).\n"
            "- Ubin contoh pada repositori ini berasal dari kedua dataset dan hanya untuk demo non-komersial.\n"
            "- **DINOv2**: Oquab dkk., 2023 (Meta AI).")
        st.caption("Periksa lisensi asli sebelum memakai ulang citra.")
    ui.footer()
