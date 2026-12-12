import streamlit as st

from core import ui
from core.config import METRIC_DESC, MODEL_DESC, MODEL_NAME, MODEL_ORDER


def render():
    ui.page_head("Metodologi dan glosarium", "Cara kerja pipeline dan arti istilahnya")
    t1, t2, t3, t4 = st.tabs(["Pipeline", "Metrik", "Glosarium", "Keterbatasan"])
    with t1:
        ui.flow([("Citra", "224×224 piksel"), ("Fitur", "M1, M2, atau M3"), ("Dihedral", "8 tampilan dirata-rata"),
                 ("Whitening", "PCA, 256 dimensi"), ("Kosinus", "kemiripan"), ("Re-ranking", "k-reciprocal")])
        st.markdown("**Model yang dibandingkan**")
        for m in MODEL_ORDER:
            st.markdown(f"- **{m} · {MODEL_NAME[m]}**: {MODEL_DESC[m]}")
        st.markdown("**Parameter re-ranking**: k1 = 20, k2 = 6, λ = 0,3 (Zhong dkk., 2017). **Whitening**: PCA yang dipelajari "
                    "dari galeri, lalu normalisasi L2. **Dihedral**: empat rotasi dengan dan tanpa pencerminan.")
        st.latex(r"\mathrm{sim}(q,g)=\frac{q\cdot g}{\lVert q\rVert\,\lVert g\rVert}")
    with t2:
        for k, v in METRIC_DESC.items():
            st.markdown(f"**{k}**: {v}")
        st.latex(r"P@k=\frac{1}{k}\sum_{i=1}^{k}\mathrm{rel}_i,\qquad "
                 r"AP=\frac{1}{R}\sum_{i}P@i\cdot\mathrm{rel}_i")
        st.caption("Relevansi: citra galeri berkelas diagnosis sama dengan kueri. macro-* merata-ratakan per kelas "
                   "sehingga kelas langka berbobot sama dengan nevus.")
    with t3:
        gl = {
            "CBIR": "Content-Based Image Retrieval: mencari citra dari isi visualnya, bukan teks.",
            "Galeri": "Kumpulan citra yang dicari.", "Kueri": "Citra masukan yang dicarikan padanannya.",
            "Kebocoran": "Citra dari lesi yang sama berada di galeri dan kueri sehingga hasil tampak lebih baik.",
            "Lesi": "Satu area kulit yang difoto; satu lesi dapat punya beberapa citra.",
            "Dermoskopi": "Pencitraan kulit dengan pembesaran dan pencahayaan terkontrol.",
            "DINOv2": "Model visual self-supervised dari Meta AI untuk fitur umum.",
            "Whitening": "Transformasi yang meratakan varians antardimensi fitur.",
            "Re-ranking": "Mengurutkan ulang hasil memakai kedekatan antar-tetangga.",
            "Bootstrap": "Pengambilan ulang sampel untuk menaksir ketidakpastian.",
        }
        for k, v in gl.items():
            st.markdown(f"**{k}**: {v}")
    with t4:
        ui.callout("<b>Bukan alat diagnosis.</b> Hasil bersifat penelitian. Jangan dipakai untuk keputusan klinis.", warn=True)
        st.markdown(
            "- Relevansi hanya berdasarkan kelas diagnosis; kemiripan visual yang bermakna secara klinis tidak diukur.\n"
            "- Kelas sangat timpang (nevus dominan). Gunakan metrik macro bersama P@1.\n"
            "- Perbaikan Usulan tidak terbukti pada mAP (lihat Ablasi).\n"
            "- Satu dataset kueri lintas perangkat (PAD-UFES-20) dan satu galeri utama (HAM10000).\n"
            "- Pembanding terlatih hanya dilatih 3 epoch.\n"
            "- Demo mini memakai 42 ubin galeri dan fitur M1; bukan reproduksi.")
    ui.footer()
