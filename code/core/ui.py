"""Tema "Segar", komponen HTML, dan templat Plotly yang dipakai semua halaman.

Gaya: teal dalam dengan aksen koral, panel gradien bermotif lensa, kartu dengan bayangan
lembut, tab segmen, dan hero berisi contoh pencarian sungguhan dari galeri mini demo.
"""
from __future__ import annotations

import base64
import html
import json
from urllib.parse import quote

import plotly.graph_objects as go
import plotly.io as pio
import streamlit as st

from core.config import BLUE, INK, LINE, MUTED, NAVY, ORANGE, PAPER, SAND, SKY
from core.data import ASSETS

FONT_URL = "https://fonts.googleapis.com/css2?family=Plus+Jakarta+Sans:wght@400;500;600;700;800&display=swap"
FONT = "'Plus Jakarta Sans', 'Nunito', system-ui, sans-serif"
PAGE_REGISTRY: dict = {}  # diisi app.py: judul halaman -> st.Page
GRADIENTS = {  # gradien panel judul per halaman
    "teal": "linear-gradient(120deg,#0E4A5A 0%,#127A86 62%,#14A3A0 100%)",
    "indigo": "linear-gradient(120deg,#26307A 0%,#3C49B8 60%,#6573E8 100%)",
    "ocean": "linear-gradient(120deg,#0B3C6B 0%,#0F6AA8 60%,#2BA8D6 100%)",
    "forest": "linear-gradient(120deg,#12503A 0%,#1F7F58 60%,#4CB784 100%)",
}
PAGE_TONE = {"Data dan protokol": "forest", "Hasil utama": "teal", "Bandingkan model": "ocean", "Kebocoran lesi": "indigo",
             "Ablasi": "indigo", "Lintas perangkat (S4)": "ocean", "Demo pencarian": "teal",
             "Metodologi dan glosarium": "indigo", "Referensi dan unduhan": "forest"}


def _svg_uri(svg: str) -> str:
    return "data:image/svg+xml;utf8," + quote(svg, safe="/:=;,() ")


def _lens() -> str:
    """Motif lensa: cincin konsentris dan gagang, dipakai sebagai hiasan panel."""
    svg = ('<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 360 260"><g fill="none" stroke="#fff">'
           '<circle cx="240" cy="120" r="108" stroke-opacity=".10" stroke-width="22"/>'
           '<circle cx="240" cy="120" r="70" stroke-opacity=".12" stroke-width="3"/>'
           '<circle cx="240" cy="120" r="38" stroke-opacity=".16" stroke-width="3"/>'
           '<line x1="318" y1="198" x2="352" y2="240" stroke-opacity=".12" stroke-width="22" stroke-linecap="round"/></g>'
           '<circle cx="240" cy="120" r="9" fill="#FFC857" fill-opacity=".9"/><circle cx="120" cy="40" r="5" fill="#fff" fill-opacity=".25"/>'
           '</svg>')
    return _svg_uri(svg)


def _b64(path) -> str:
    with open(path, "rb") as f:
        return "data:image/jpeg;base64," + base64.b64encode(f.read()).decode()


CSS = f"""
<style>
@import url('{FONT_URL}');
html, body, .stApp, [class*="css"] {{ font-family: {FONT}; color: {INK}; }}
.stApp {{ background:
  radial-gradient(900px 420px at 88% -120px, rgba(20,163,160,.16), transparent 62%),
  radial-gradient(700px 380px at -6% 160px, rgba(255,200,87,.20), transparent 60%), {PAPER}; }}
[data-testid="stMain"], [data-testid="stAppViewContainer"], .stApp {{ overflow-x: hidden; }}
h1, h2, h3, h4, h5 {{ font-family: {FONT} !important; color: {INK}; font-weight: 800 !important; letter-spacing: -0.02em; }}
h3 {{ font-size: 1.5rem !important; margin-top: .8rem; }}
.block-container {{ padding-top: 1.4rem; padding-bottom: 3rem; max-width: 1220px; }}
a {{ color: {BLUE}; }}

/* ---------- Huruf: paksa font tema (Streamlit memakai Source Sans); ikon Material dikecualikan ---------- */
[data-testid="stMarkdownContainer"], [data-testid="stMarkdownContainer"] *:not([data-testid="stIconMaterial"]),
[data-testid="stTopNav"] *:not([data-testid="stIconMaterial"]), [data-testid="stTab"] *, .stButton button *,
.stDownloadButton button *, [data-testid="stPageLink"] a *:not([data-testid="stIconMaterial"]), label *, [data-baseweb="select"] *,
[data-testid="stMetric"] *, [data-testid="stCaptionContainer"] *, [data-testid="stExpander"] summary *:not([data-testid="stIconMaterial"]) {{
  font-family: {FONT} !important; }}

/* ---------- Navigasi atas ---------- */
header[data-testid="stHeader"] {{ background: rgba(255,255,255,.82); backdrop-filter: blur(10px); border-bottom: 1px solid {LINE}; height: 3.9rem; }}
[data-testid="stSidebar"], [data-testid="stSidebarCollapsedControl"] {{ display: none; }}
[data-testid="stHeaderLogo"], header img {{ height: 2.1rem; }}
[data-testid="stTopNav"] {{ gap: 4px; }}
[data-testid="stTopNavSection"], [data-testid="stTopNavLink"] {{ border: 0 !important; border-radius: 999px !important;
  background: transparent !important; padding: 6px 14px !important; transition: background .15s; }}
[data-testid="stTopNavSection"] p, [data-testid="stTopNavLink"] p {{ font-weight: 700; color: {INK}; font-size: .93rem; }}
[data-testid="stTopNavSection"]:hover, [data-testid="stTopNavLink"]:hover {{ background: {SKY} !important; }}
[data-testid="stTopNavSection"][aria-expanded="true"], [data-testid="stTopNavLink"][aria-current="page"] {{ background: {NAVY} !important; }}
[data-testid="stTopNavSection"][aria-expanded="true"] p, [data-testid="stTopNavLink"][aria-current="page"] p {{ color: #fff; }}

/* ---------- Panel judul halaman ---------- */
.phead {{ position: relative; overflow: hidden; border-radius: 30px; padding: 34px 42px 36px; margin: 4px 0 26px 0; color: #fff;
  background: {GRADIENTS['teal']}; box-shadow: 0 22px 40px -22px rgba(14,74,90,.55); }}
.phead::after {{ content: ""; position: absolute; inset: 0; background: url("{_lens()}") right center / auto 100% no-repeat; pointer-events: none; }}
.phead > * {{ position: relative; z-index: 1; }}
.phead .chip {{ display: inline-block; background: rgba(255,255,255,.16); border: 1px solid rgba(255,255,255,.28); color: #fff;
  border-radius: 999px; padding: 4px 14px; font-size: .78rem; font-weight: 700; letter-spacing: .06em; text-transform: uppercase; }}
.phead h1 {{ color: #fff; font-size: 2.2rem; line-height: 1.14; margin: 12px 0 8px 0; max-width: 760px; }}
.phead p {{ color: rgba(255,255,255,.88); font-size: 1.07rem; line-height: 1.6; margin: 0; max-width: 720px; font-weight: 500; }}

/* ---------- Hero Beranda ---------- */
.st-key-hero {{ border: 1px solid {LINE}; border-radius: 34px; padding: 40px 44px; margin: 2px 0 28px 0;
  background: linear-gradient(135deg, #F1FBFA 0%, #FFFFFF 52%, #FFF6E2 100%); box-shadow: 0 30px 60px -34px rgba(14,74,90,.35); }}
.hero-chip {{ display: inline-block; background: {SKY}; color: {BLUE}; border-radius: 999px; padding: 5px 14px; font-size: .78rem;
  font-weight: 800; letter-spacing: .07em; text-transform: uppercase; }}
.hero-title {{ font-size: 2.75rem; line-height: 1.08; font-weight: 800; letter-spacing: -0.03em; margin: 16px 0 14px 0; color: {INK}; }}
.hero-title .hl {{ background: linear-gradient(180deg, transparent 62%, rgba(255,200,87,.75) 62%); padding: 0 4px; border-radius: 4px; }}
.hero-text {{ font-size: 1.08rem; line-height: 1.65; color: {MUTED}; font-weight: 500; margin: 0 0 22px 0; max-width: 560px; }}
.rv {{ background: #fff; border: 1px solid {LINE}; border-radius: 26px; padding: 18px 18px 14px; box-shadow: 0 26px 50px -26px rgba(14,74,90,.45); }}
.rv-head {{ display: flex; justify-content: space-between; align-items: center; margin-bottom: 12px; }}
.rv-head .t {{ font-weight: 800; font-size: .95rem; }} .rv-head .n {{ font-size: .78rem; color: {MUTED}; font-weight: 600; }}
.rv-body {{ display: grid; grid-template-columns: 1.15fr .25fr 2fr; gap: 10px; align-items: center; }}
.rv-arrow {{ text-align: center; color: {ORANGE}; font-weight: 800; font-size: 1.5rem; }}
.rv-res {{ display: grid; grid-template-columns: 1fr 1fr; gap: 10px; }}
.tile {{ position: relative; border-radius: 16px; overflow: hidden; aspect-ratio: 1 / 1; background: {SAND}; }}
.tile img {{ width: 100%; height: 100%; object-fit: cover; display: block; }}
.tile.q {{ border: 3px solid {ORANGE}; }}
.tile .tag {{ position: absolute; left: 6px; bottom: 6px; background: rgba(18,38,58,.82); color: #fff; border-radius: 999px; padding: 2px 9px;
  font-size: .72rem; font-weight: 700; }}
.tile .rk {{ position: absolute; left: 6px; top: 6px; background: #fff; color: {INK}; border-radius: 999px; padding: 1px 8px; font-size: .72rem; font-weight: 800; }}
.tile .mk {{ position: absolute; right: 6px; top: 6px; width: 22px; height: 22px; border-radius: 50%; color: #fff; font-size: .75rem;
  font-weight: 800; display: flex; align-items: center; justify-content: center; }}
.tile.ok .mk {{ background: #2F9E6B; }} .tile.no .mk {{ background: #9AA9B8; }}
.tile .sc {{ position: absolute; right: 6px; bottom: 6px; background: rgba(255,255,255,.92); border-radius: 999px; padding: 1px 8px;
  font-size: .72rem; font-weight: 800; color: {NAVY}; }}
.rv-cap {{ font-size: .72rem; color: {MUTED}; font-weight: 700; margin-top: 6px; text-align: center; }}
.rv-foot {{ margin-top: 12px; padding-top: 10px; border-top: 1px dashed {LINE}; font-size: .82rem; color: {MUTED}; font-weight: 600; }}
.rv-foot b {{ color: {INK}; }}

/* ---------- Kartu ---------- */
.kpi, .card, .step, .flow .box, div[data-testid="stMetric"] {{ background: #fff; border: 1px solid {LINE}; border-radius: 22px;
  box-shadow: 0 14px 30px -18px rgba(14,74,90,.35); transition: transform .15s, box-shadow .15s; }}
.kpi:hover, .card:hover {{ transform: translateY(-2px); box-shadow: 0 20px 36px -18px rgba(14,74,90,.42); }}
.kpi {{ padding: 20px 22px; height: 100%; position: relative; overflow: hidden; }}
.kpi::before {{ content: ""; position: absolute; left: 0; top: 0; bottom: 0; width: 5px; background: linear-gradient(180deg,#14A3A0,#0E4A5A); }}
.kpi .v {{ font-size: 2.15rem; font-weight: 800; line-height: 1.05; background: linear-gradient(90deg,#D9512C,#F28A4C);
  -webkit-background-clip: text; background-clip: text; color: transparent; }}
.kpi .v.blue {{ background: linear-gradient(90deg,#0E7C86,#14A3A0); -webkit-background-clip: text; background-clip: text; }}
.kpi .l {{ font-size: .98rem; font-weight: 700; margin-top: 6px; color: {INK}; }}
.kpi .s {{ font-size: .86rem; color: {MUTED}; margin-top: 2px; font-weight: 500; }}
.card {{ padding: 22px 24px; height: 100%; }}
.card h4 {{ margin: 8px 0 6px 0; font-size: 1.12rem; }}
.card p {{ margin: 0; color: {MUTED}; font-size: .96rem; line-height: 1.6; font-weight: 500; }}
.card .tag {{ display: inline-block; font-size: .7rem; letter-spacing: .08em; font-weight: 800; color: {BLUE}; background: {SKY};
  border-radius: 8px; padding: 3px 10px; text-transform: uppercase; }}
.card.dark {{ background: linear-gradient(135deg,#0E4A5A 0%,#127A86 100%); border-color: transparent; }}
.card.dark h4 {{ color: #fff; }} .card.dark p {{ color: rgba(255,255,255,.88); }}
.card.dark .tag {{ color: {NAVY}; background: #FFC857; }}
.card.sand {{ background: {SAND}; box-shadow: none; }}
.callout {{ position: relative; background: {SKY}; border-radius: 20px; padding: 16px 20px 16px 52px; margin: 12px 0 16px 0; }}
.callout::before {{ content: "i"; position: absolute; left: 16px; top: 15px; width: 24px; height: 24px; border-radius: 50%; background: {BLUE};
  color: #fff; font-weight: 800; font-size: .85rem; display: flex; align-items: center; justify-content: center; }}
.callout.warn {{ background: #FFF4DF; }}
.callout.warn::before {{ content: "!"; background: {ORANGE}; }}
.callout b {{ color: {INK}; }}
.callout, .callout p {{ color: {INK}; font-size: .97rem; line-height: 1.6; font-weight: 500; }}
.pill {{ display: inline-block; padding: 5px 14px; border-radius: 999px; font-size: .83rem; font-weight: 700; background: {SKY};
  color: {NAVY}; margin: 0 8px 8px 0; }}
.step {{ display: flex; gap: 14px; align-items: flex-start; padding: 14px 18px; margin-bottom: 12px; }}
.step .n {{ font-weight: 800; font-size: 1rem; color: #fff; background: linear-gradient(135deg,#14A3A0,#0E4A5A); border-radius: 12px;
  min-width: 34px; height: 34px; display: flex; align-items: center; justify-content: center; }}
.step p {{ margin: 0; color: {MUTED}; font-size: .95rem; font-weight: 500; }} .step b {{ color: {INK}; }}
.flow {{ display: flex; gap: 8px; align-items: stretch; flex-wrap: wrap; margin: 8px 0 18px 0; }}
.flow .box {{ flex: 1 1 150px; padding: 12px 14px; }}
.flow .box b {{ display: block; font-size: .96rem; }} .flow .box span {{ color: {MUTED}; font-size: .85rem; font-weight: 500; }}
.flow .arrow {{ align-self: center; color: {ORANGE}; font-weight: 800; }}
.footer {{ color: {MUTED}; font-size: .84rem; text-align: center; margin-top: 40px; padding-top: 22px; border-top: 1px solid {LINE};
  font-weight: 500; line-height: 1.7; }}
.imgtag {{ font-size: .78rem; font-weight: 700; padding: 2px 9px; border-radius: 999px; color: #fff; display: inline-block; }}
div[data-testid="stMetric"] {{ padding: 12px 16px; }}

/* ---------- Kartu sebaris sama tinggi ---------- */
[data-testid="stHorizontalBlock"] {{ align-items: stretch; }}
[data-testid="stColumn"]:has(.card, .kpi) > [data-testid="stVerticalBlock"] {{ height: 100%; }}
[data-testid="stElementContainer"]:has(.card, .kpi), [data-testid="stMarkdown"]:has(.card, .kpi),
[data-testid="stMarkdown"] :has(.card, .kpi) {{ height: 100%; }}

/* ---------- Tab segmen ---------- */
[data-testid="stTabs"] [role="tablist"] {{ gap: 4px; background: #E8F2F3; border-radius: 16px; padding: 5px; width: fit-content; max-width: 100%;
  border: 0 !important; box-shadow: none !important; margin-bottom: 10px; }}
[data-testid="stTab"] {{ border: 0; border-radius: 12px; padding: 7px 18px; background: transparent; height: auto; transition: background .12s; }}
[data-testid="stTab"] p {{ font-weight: 700; color: {MUTED}; font-size: .93rem; }}
[data-testid="stTab"][aria-selected="true"] {{ background: #fff; box-shadow: 0 4px 12px -4px rgba(14,74,90,.35); }}
[data-testid="stTab"][aria-selected="true"] p {{ color: {NAVY}; }}
[data-testid="stTabs"] .react-aria-SelectionIndicator, [data-testid="stTabs"] [data-baseweb="tab-highlight"],
[data-testid="stTabs"] [data-baseweb="tab-border"] {{ display: none !important; }}
[data-testid="stTabs"] > div:first-child {{ border-bottom: 0 !important; }}

/* ---------- Tombol dan isian ---------- */
.stButton > button, .stDownloadButton > button, [data-testid="stPageLink"] a {{ border: 1px solid {LINE}; border-radius: 999px; background: #fff;
  color: {INK}; font-weight: 700; padding: 7px 22px; box-shadow: 0 6px 14px -8px rgba(14,74,90,.35); transition: transform .12s, box-shadow .12s; }}
.stButton > button:hover, .stDownloadButton > button:hover, [data-testid="stPageLink"] a:hover {{ border-color: {BLUE}; color: {BLUE}; transform: translateY(-1px); }}
.stButton > button[kind="primary"], .st-key-cta [data-testid="stColumn"]:first-child [data-testid="stPageLink"] a {{
  background: linear-gradient(135deg,#E8603C,#D9512C); border-color: transparent; color: #fff; box-shadow: 0 12px 22px -10px rgba(217,81,44,.7); }}
.st-key-cta [data-testid="stColumn"]:first-child [data-testid="stPageLink"] a *, .stButton > button[kind="primary"] * {{ color: #fff; }}
.st-key-cta [data-testid="stColumn"]:first-child [data-testid="stPageLink"] a:hover {{ color: #fff; filter: brightness(1.06); }}
div[data-baseweb="select"] > div, div[data-baseweb="input"] > div, .stTextInput input {{ border-radius: 14px !important; border: 1px solid {LINE} !important; }}
details[data-testid="stExpander"] {{ border: 1px solid {LINE}; border-radius: 18px; background: #fff; box-shadow: 0 10px 22px -16px rgba(14,74,90,.35); }}
[data-testid="stFileUploaderDropzone"] {{ border: 2px dashed #9CCFD0; border-radius: 20px; background: {SKY}; }}
[data-testid="stDataFrame"] {{ border-radius: 16px; overflow: hidden; border: 1px solid {LINE}; }}
@media (max-width: 860px) {{ .rv-body {{ grid-template-columns: 1fr; }} .rv-arrow {{ transform: rotate(90deg); }}
  .hero-title {{ font-size: 2rem; }} .phead {{ padding: 26px 24px; }} .phead h1 {{ font-size: 1.7rem; }}
  .st-key-hero {{ padding: 24px 20px; }} }}
</style>
"""


def setup(title: str = "LesiIR") -> None:
    st.markdown(CSS, unsafe_allow_html=True)


# ---------- Plotly ----------
_TEMPLATE = go.layout.Template()
_TEMPLATE.layout = go.Layout(
    font=dict(family="Plus Jakarta Sans, Nunito, sans-serif", size=13, color=INK),
    paper_bgcolor="white", plot_bgcolor="white",
    colorway=["#0B3C5D", "#D55E00", "#009E73", "#56B4E9", "#8A8F98", "#CC79A7"],
    margin=dict(l=50, r=30, t=95, b=50),
    title=dict(font=dict(family="Plus Jakarta Sans, Nunito, sans-serif", size=18, color=INK), x=0.01),
    xaxis=dict(gridcolor="#E8F0F2", linecolor=LINE, zerolinecolor=LINE, ticks="outside", tickcolor=LINE),
    yaxis=dict(gridcolor="#E8F0F2", linecolor=LINE, zerolinecolor=LINE),
    legend=dict(orientation="h", yanchor="bottom", y=1.02, xanchor="left", x=0, bgcolor="rgba(255,255,255,0)"),
    hoverlabel=dict(font_family="Plus Jakarta Sans", bgcolor="white", bordercolor=LINE),
)
pio.templates["lesiir"] = _TEMPLATE
pio.templates.default = "lesiir"

PLOT_CONFIG = {"displaylogo": False, "toImageButtonOptions": {"format": "png", "scale": 2},
               "modeBarButtonsToRemove": ["lasso2d", "select2d"]}


def chart(fig: go.Figure, key: str | None = None, height: int | None = None) -> None:
    if height:
        fig.update_layout(height=height)
    st.plotly_chart(fig, width="stretch", config=PLOT_CONFIG, key=key)


# ---------- Komponen ----------
@st.cache_data(show_spinner=False)
def _hero_data() -> dict | None:
    """Contoh pencarian nyata (assets/hero, dibuat oleh scripts/make_hero.py)."""
    d = ASSETS / "hero"
    try:
        meta = json.loads((d / "hero.json").read_text())
        meta["q_src"] = _b64(d / meta["kueri"]["file"])
        for r in meta["hasil"]:
            r["src"] = _b64(d / r["file"])
    except (OSError, KeyError, ValueError):
        return None
    return meta


def _collage() -> str:
    m = _hero_data()
    if not m:
        return ""
    q = m["kueri"]
    tiles = []
    for i, r in enumerate(m["hasil"], 1):
        ok = r["sama"]
        tiles.append(f'<div class="tile {"ok" if ok else "no"}"><img src="{r["src"]}" alt="Hasil {i}"><span class="rk">#{i}</span>'
                     f'<span class="mk">{"✓" if ok else "✕"}</span><span class="tag">{html.escape(r["kelas"])}</span>'
                     f'<span class="sc">{str(r["cos"]).replace(".", ",")}</span></div>')
    n_ok = sum(r["sama"] for r in m["hasil"])
    return ('<div class="rv"><div class="rv-head"><span class="t">Contoh pencarian</span>'
            '<span class="n">galeri mini demo · 42 foto</span></div><div class="rv-body">'
            f'<div><div class="tile q"><img src="{m["q_src"]}" alt="Foto yang dicari"><span class="tag">{html.escape(q["kelas"])}</span></div>'
            '<div class="rv-cap">Foto yang dicari</div></div><div class="rv-arrow">→</div>'
            f'<div class="rv-res">{"".join(tiles)}</div></div>'
            f'<div class="rv-foot"><b>{n_ok} dari {len(m["hasil"])}</b> hasil teratas sekelas dengan foto yang dicari. '
            'Angka di sudut kanan bawah adalah kemiripan kosinus.</div></div>')


def hero(eyebrow: str, title: str, text: str) -> None:
    """Hero Beranda: teks dan tombol di kiri, contoh pencarian nyata di kanan."""
    t = html.escape(title).replace("mirip", '<span class="hl">mirip</span>', 1)
    with st.container(key="hero"):
        c1, c2 = st.columns([1.08, 1], gap="large", vertical_alignment="center")
        with c1:
            st.markdown(f'<span class="hero-chip">{html.escape(eyebrow)}</span><div class="hero-title">{t}</div>'
                        f'<p class="hero-text">{html.escape(text)}</p>', unsafe_allow_html=True)
            if PAGE_REGISTRY:  # kosong saat halaman diuji tanpa app.py
                with st.container(key="cta"):
                    a, b, _ = st.columns([1.5, 1.2, .5])
                    a.page_link(PAGE_REGISTRY["Demo pencarian"], label="Coba demo pencarian", icon=":material/image_search:")
                    b.page_link(PAGE_REGISTRY["Hasil utama"], label="Lihat hasil", icon=":material/bar_chart:")
        with c2:
            st.markdown(_collage(), unsafe_allow_html=True)


def page_head(eyebrow: str, title: str, text: str = "") -> None:
    grad = GRADIENTS[PAGE_TONE.get(eyebrow, "teal")]
    p = f"<p>{html.escape(text)}</p>" if text else ""
    st.markdown(f'<div class="phead" style="background:{grad}"><span class="chip">{html.escape(eyebrow)}</span>'
                f'<h1>{html.escape(title)}</h1>{p}</div>', unsafe_allow_html=True)


def kpi(value: str, label: str, sub: str = "", blue: bool = False) -> str:
    c = " blue" if blue else ""
    s = f'<div class="s">{html.escape(sub)}</div>' if sub else ""
    return f'<div class="kpi"><div class="v{c}">{html.escape(value)}</div><div class="l">{html.escape(label)}</div>{s}</div>'


def kpi_row(items: list[tuple]) -> None:
    cols = st.columns(len(items))
    for col, it in zip(cols, items):
        col.markdown(kpi(*it), unsafe_allow_html=True)


def card(title: str, text: str, tag: str = "", variant: str = "") -> str:
    t = f'<div class="tag">{html.escape(tag)}</div>' if tag else ""
    return f'<div class="card {variant}">{t}<h4>{html.escape(title)}</h4><p>{text}</p></div>'


def callout(text: str, warn: bool = False) -> None:
    st.markdown(f'<div class="callout {"warn" if warn else ""}">{text}</div>', unsafe_allow_html=True)


def pills(items: list[str]) -> None:
    st.markdown("".join(f'<span class="pill">{html.escape(i)}</span>' for i in items), unsafe_allow_html=True)


def steps(items: list[tuple[str, str]]) -> None:
    for i, (t, d) in enumerate(items, 1):
        st.markdown(f'<div class="step"><div class="n">{i}</div><div><b>{html.escape(t)}</b><p>{d}</p></div></div>',
                    unsafe_allow_html=True)


def flow(items: list[tuple[str, str]]) -> None:
    parts = []
    for i, (t, d) in enumerate(items):
        parts.append(f'<div class="box"><b>{html.escape(t)}</b><span>{html.escape(d)}</span></div>')
        if i < len(items) - 1:
            parts.append('<div class="arrow">→</div>')
    st.markdown(f'<div class="flow">{"".join(parts)}</div>', unsafe_allow_html=True)


def footer() -> None:
    st.markdown('<div class="footer">LesiIR · Final Project Temu Kembali Citra · Universitas Muhammadiyah Malang · 2026<br>'
                'Muhammad Ega Faiz Fadlillah · Ahmad Rifky Perdana · Hilmi Haidar Anwar · Agus Eko Minarno<br>'
                'Hasil penelitian akademik, bukan alat diagnosis. Jangan dipakai untuk keputusan klinis.</div>',
                unsafe_allow_html=True)
