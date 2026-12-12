import streamlit as st

from core import ui
from views import ablasi, bandingkan, beranda, data_protokol, demo, hasil, kebocoran, lintas, metodologi, referensi

st.set_page_config(page_title="LesiIR · Temu Kembali Citra Lesi Kulit", page_icon="🔬", layout="wide",
                   initial_sidebar_state="expanded")
ui.setup()

pages = {
    "Ringkasan": [st.Page(beranda.render, title="Beranda", icon=":material/home:", default=True),
                  st.Page(data_protokol.render, title="Data dan protokol", icon=":material/database:", url_path="data")],
    "Hasil": [st.Page(hasil.render, title="Hasil utama", icon=":material/bar_chart:", url_path="hasil"),
              st.Page(bandingkan.render, title="Bandingkan model", icon=":material/compare_arrows:", url_path="bandingkan"),
              st.Page(kebocoran.render, title="Kebocoran lesi", icon=":material/water_drop:", url_path="kebocoran"),
              st.Page(ablasi.render, title="Ablasi", icon=":material/tune:", url_path="ablasi"),
              st.Page(lintas.render, title="Lintas perangkat", icon=":material/devices:", url_path="lintas")],
    "Coba sendiri": [st.Page(demo.render, title="Demo pencarian", icon=":material/image_search:", url_path="demo")],
    "Referensi": [st.Page(metodologi.render, title="Metodologi", icon=":material/menu_book:", url_path="metodologi"),
                  st.Page(referensi.render, title="Referensi dan unduhan", icon=":material/download:", url_path="referensi")],
}
with st.sidebar:
    st.markdown("### LesiIR")
    st.caption("Temu kembali citra lesi kulit")
    st.divider()
pg = st.navigation(pages)
with st.sidebar:
    st.divider()
    st.caption("Muhammad Ega Faiz Fadlillah · Ahmad Rifky Perdana · Hilmi Haidar Anwar · Agus Eko Minarno")
    st.caption("Universitas Muhammadiyah Malang")
pg.run()
