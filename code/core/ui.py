"""Tema, komponen HTML, dan templat Plotly yang dipakai semua halaman.

Gaya: "buku cerita". Pita warna dengan tepi bergelombang, kartu bertepi tebal,
tombol pil, huruf Nunito, dan maskot buatan sendiri (Lupi, lensa pembesar).
"""
from __future__ import annotations

import html
from urllib.parse import quote

import plotly.graph_objects as go
import plotly.io as pio
import streamlit as st

from core.config import BLUE, CREAM, INK, LAV, LINE, MINT, MUTED, NAVY, ORANGE, PAPER, SAND, SKY

FONT_URL = "https://fonts.googleapis.com/css2?family=Nunito:wght@400;500;600;700;800;900&display=swap"
PAGE_REGISTRY: dict = {}  # diisi app.py: judul halaman -> st.Page
TONES = {"sky": SKY, "mint": MINT, "cream": CREAM, "lav": LAV}
PAGE_TONE = {"Beranda": "sky", "Data dan protokol": "mint", "Hasil utama": "cream", "Bandingkan model": "sky",
             "Kebocoran lesi": "mint", "Ablasi": "lav", "Lintas perangkat (S4)": "sky", "Demo pencarian": "cream",
             "Metodologi dan glosarium": "lav", "Referensi dan unduhan": "mint"}


def _svg_uri(svg: str) -> str:
    return "data:image/svg+xml;utf8," + quote(svg, safe="/:=;,() ")


def _wave(fill: str = "#FFFFFF") -> str:
    svg = (f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 1440 80" preserveAspectRatio="none">'
           f'<path fill="{fill}" d="M0 52 C 240 8, 480 8, 720 40 S 1200 82, 1440 34 L1440 80 L0 80 Z"/></svg>')
    return _svg_uri(svg)


def _cloud() -> str:
    svg = ('<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 160 70"><g fill="#FFFFFF">'
           '<ellipse cx="80" cy="48" rx="70" ry="20"/><circle cx="52" cy="36" r="22"/><circle cx="92" cy="28" r="28"/>'
           '<circle cx="124" cy="40" r="18"/></g></svg>')
    return _svg_uri(svg)


def _tiles() -> str:
    """Pola foto kecil di latar hero (pengganti ikon kertas)."""
    def tile(x, y, r):
        return (f'<g transform="translate({x} {y}) rotate({r})" opacity=".55"><rect width="26" height="22" rx="4" fill="#fff" '
                f'stroke="#C9DDF2" stroke-width="2"/><circle cx="9" cy="9" r="4" fill="#E9B08A"/>'
                f'<path d="M3 19 L10 12 L15 17 L19 13 L24 19 Z" fill="#BFD7EE"/></g>')
    svg = ('<svg xmlns="http://www.w3.org/2000/svg" width="260" height="200">'
           + tile(20, 24, -8) + tile(150, 12, 10) + tile(210, 110, -6) + tile(70, 120, 7) + tile(130, 165, -12)
           + '</svg>')
    return _svg_uri(svg)


def mascot(width: int = 230, mood: str = "wave") -> str:
    """Lupi, lensa pembesar ramah. Gambar asli untuk proyek ini."""
    arm = ('<path d="M46 124 Q16 112 22 80" stroke="#E27A2C" stroke-width="15" stroke-linecap="round" fill="none"/>'
           '<circle cx="22" cy="76" r="10" fill="#E27A2C"/>') if mood == "wave" else ""
    star = lambda x, y, s: (f'<path transform="translate({x} {y}) scale({s})" fill="#F5C242" '
                            'd="M0 -10 L2.6 -2.6 L10 0 L2.6 2.6 L0 10 L-2.6 2.6 L-10 0 L-2.6 -2.6 Z"/>')
    return (f'<svg class="lupi" width="{width}" viewBox="0 0 240 262" xmlns="http://www.w3.org/2000/svg" role="img" '
            f'aria-label="Maskot Lupi, lensa pembesar">'
            '<ellipse cx="120" cy="248" rx="72" ry="9" fill="#2E2A47" opacity=".12"/>'
            '<line x1="174" y1="170" x2="212" y2="222" stroke="#7A4A2E" stroke-width="24" stroke-linecap="round"/>'
            '<line x1="176" y1="172" x2="210" y2="219" stroke="#B77A52" stroke-width="9" stroke-linecap="round"/>'
            '<circle cx="120" cy="118" r="82" fill="#E27A2C"/>'
            '<circle cx="120" cy="118" r="66" fill="#DDF0FF" stroke="#B7D8F5" stroke-width="3"/>'
            '<path d="M78 84 Q92 64 118 58" stroke="#fff" stroke-width="8" stroke-linecap="round" fill="none" opacity=".85"/>'
            '<circle cx="98" cy="112" r="9.5" fill="#2E2A47"/><circle cx="142" cy="112" r="9.5" fill="#2E2A47"/>'
            '<circle cx="101.5" cy="108" r="3.4" fill="#fff"/><circle cx="145.5" cy="108" r="3.4" fill="#fff"/>'
            '<circle cx="84" cy="132" r="7.5" fill="#FF9EA8" opacity=".7"/><circle cx="156" cy="132" r="7.5" fill="#FF9EA8" opacity=".7"/>'
            '<path d="M104 134 Q120 152 136 134" stroke="#2E2A47" stroke-width="4.5" stroke-linecap="round" fill="none"/>'
            + arm + star(214, 58, 1) + star(24, 200, .8) + star(204, 120, .6) + '</svg>')


CSS = f"""
<style>
@import url('{FONT_URL}');
html, body, .stApp, [class*="css"] {{ font-family: 'Nunito', system-ui, sans-serif; color: {INK}; }}
.stApp {{ background: {PAPER}; }}
[data-testid="stMain"], [data-testid="stAppViewContainer"], .stApp {{ overflow-x: hidden; }}
h1, h2, h3, h4, h5 {{ font-family: 'Nunito', sans-serif !important; color: {INK}; font-weight: 800 !important; letter-spacing: -0.01em; }}
h3 {{ font-size: 1.55rem !important; margin-top: .6rem; }}
.block-container {{ padding-top: 1.2rem; padding-bottom: 3rem; max-width: 1240px; }}
a {{ color: {BLUE}; }}

/* ---------- Navigasi atas ---------- */
header[data-testid="stHeader"] {{ background: #fff; border-bottom: 2px solid {LINE}; height: 3.9rem; }}
[data-testid="stSidebar"], [data-testid="stSidebarCollapsedControl"] {{ display: none; }}
[data-testid="stHeaderLogo"], header img {{ height: 2.2rem; }}

/* ---------- Pita warna ---------- */
.band {{ position: relative; margin: 0 calc(50% - 50vw); padding: 34px calc(50vw - 50%) 74px; background: {SKY};
  overflow: hidden; }}
.band::before {{ content: ""; position: absolute; inset: 0; background-image: url("{_tiles()}"); background-size: 260px 200px;
  opacity: .8; pointer-events: none; }}
.band::after {{ content: ""; position: absolute; left: 0; right: 0; bottom: -1px; height: 64px; background: url("{_wave()}") center bottom / 100% 100% no-repeat; }}
.band.sky {{ background-color: {SKY}; }} .band.mint {{ background-color: {MINT}; }}
.band.cream {{ background-color: {CREAM}; }} .band.lav {{ background-color: {LAV}; }}
.band .cloud {{ position: absolute; width: 150px; height: 66px; background: url("{_cloud()}") center / contain no-repeat; opacity: .95; }}
.band .cloud.c1 {{ right: 7%; top: 22px; }} .band .cloud.c2 {{ right: 22%; top: 70px; width: 110px; height: 48px; opacity: .8; }}
.band-in {{ position: relative; z-index: 1; display: flex; gap: 28px; align-items: center; }}
.band-in .lupi {{ flex: 0 0 auto; margin-top: -6px; filter: drop-shadow(0 6px 0 rgba(46,42,71,.06)); }}
.pagehead h1 {{ font-size: 2.25rem; margin: 2px 0 8px 0; line-height: 1.12; font-weight: 900 !important; }}
.pagehead p {{ color: {MUTED}; font-size: 1.1rem; margin: 0; max-width: 820px; line-height: 1.55; font-weight: 600; }}
.eyebrow {{ font-size: .8rem; letter-spacing: .14em; font-weight: 900; color: {ORANGE}; text-transform: uppercase; }}
.eyebrow.dark {{ color: {ORANGE}; }}
.bubble {{ position: relative; background: #fff; border: 2px solid {LINE}; border-radius: 22px; padding: 14px 22px; font-weight: 800;
  box-shadow: 0 5px 0 {LINE}; max-width: 270px; margin: 0 0 18px 6px; }}
.bubble::after {{ content: ""; position: absolute; left: 44px; bottom: -13px; width: 22px; height: 22px; background: #fff;
  border-right: 2px solid {LINE}; border-bottom: 2px solid {LINE}; transform: rotate(45deg); }}
.hero-left {{ display: flex; flex-direction: column; align-items: flex-start; }}
.hero-title {{ font-size: 2.7rem; line-height: 1.08; font-weight: 900; margin: 6px 0 12px 0; color: {INK}; }}
.hero-text {{ font-size: 1.12rem; line-height: 1.6; color: {MUTED}; font-weight: 600; margin: 0 0 18px 0; max-width: 640px; }}

/* ---------- Kartu ---------- */
.kpi, .card, .step, .flow .box, div[data-testid="stMetric"] {{ background: #fff; border: 2px solid {LINE}; border-radius: 22px;
  box-shadow: 0 5px 0 {LINE}; }}
.kpi {{ padding: 18px 20px; height: 100%; }}
.kpi .v {{ font-size: 2.1rem; font-weight: 900; color: {ORANGE}; line-height: 1.05; }}
.kpi .v.blue {{ color: {BLUE}; }}
.kpi .l {{ font-size: 1rem; font-weight: 800; margin-top: 6px; color: {INK}; }}
.kpi .s {{ font-size: .88rem; color: {MUTED}; margin-top: 2px; font-weight: 600; }}
.card {{ padding: 20px 22px; height: 100%; }}
.card h4 {{ margin: 4px 0 6px 0; font-size: 1.15rem; }}
.card p {{ margin: 0; color: {MUTED}; font-size: .98rem; line-height: 1.55; font-weight: 600; }}
.card .tag {{ display: inline-block; font-size: .72rem; letter-spacing: .1em; font-weight: 900; color: {BLUE}; background: {SKY};
  border-radius: 999px; padding: 3px 10px; text-transform: uppercase; }}
.card.dark {{ background: {NAVY}; border-color: {NAVY}; box-shadow: 0 5px 0 #170C30; }}
.card.dark h4 {{ color: #F6EFFF; }} .card.dark p {{ color: #D7CBEF; }}
.card.dark .tag {{ color: {NAVY}; background: #F5C242; }}
.card.sand {{ background: {SAND}; }}
.callout {{ border: 2px solid {LINE}; border-left: 8px solid {BLUE}; background: #fff; border-radius: 18px; padding: 14px 18px;
  margin: 10px 0 14px 0; box-shadow: 0 4px 0 {LINE}; }}
.callout.warn {{ border-left-color: {ORANGE}; background: #FFF8EC; }}
.callout b {{ color: {INK}; }}
.callout, .callout p {{ color: {INK}; font-size: .99rem; line-height: 1.55; font-weight: 600; }}
.pill {{ display: inline-block; padding: 5px 14px; border-radius: 999px; font-size: .84rem; font-weight: 800; background: #fff;
  border: 2px solid {LINE}; box-shadow: 0 3px 0 {LINE}; color: {INK}; margin: 0 8px 8px 0; }}
.step {{ display: flex; gap: 14px; align-items: flex-start; padding: 14px 18px; margin-bottom: 12px; }}
.step .n {{ font-weight: 900; font-size: 1.1rem; color: #fff; background: {BLUE}; border-radius: 50%; min-width: 34px; height: 34px;
  display: flex; align-items: center; justify-content: center; box-shadow: 0 3px 0 #1E4F8A; }}
.step p {{ margin: 0; color: {MUTED}; font-size: .96rem; font-weight: 600; }} .step b {{ color: {INK}; }}
.flow {{ display: flex; gap: 8px; align-items: stretch; flex-wrap: wrap; margin: 8px 0 18px 0; }}
.flow .box {{ flex: 1 1 150px; padding: 12px 14px; }}
.flow .box b {{ display: block; font-size: .98rem; }} .flow .box span {{ color: {MUTED}; font-size: .86rem; font-weight: 600; }}
.flow .arrow {{ align-self: center; color: {ORANGE}; font-weight: 900; }}
.footer {{ color: {MUTED}; font-size: .85rem; text-align: center; padding-top: 34px; font-weight: 600; line-height: 1.6; }}
.imgtag {{ font-size: .78rem; font-weight: 800; padding: 2px 9px; border-radius: 999px; color: #fff; display: inline-block; }}
div[data-testid="stMetric"] {{ padding: 12px 16px; }}

/* ---------- Tab, tombol, isian ---------- */
div[data-testid="stTabs"] [role="tablist"] {{ gap: 8px; border-bottom: none; padding: 2px 0 10px 0; }}
[data-testid="stTab"] {{ border: 2px solid {LINE}; border-radius: 999px; padding: 6px 18px; background: #fff;
  box-shadow: 0 3px 0 {LINE}; height: auto; }}
[data-testid="stTab"] p {{ font-weight: 800; color: {INK}; font-size: .95rem; }}
[data-testid="stTab"][aria-selected="true"] {{ background: {SKY}; border-color: #3F83D6; box-shadow: 0 3px 0 #3F83D6; }}
[data-testid="stTab"][aria-selected="true"] p {{ color: {BLUE}; }}
[data-testid="stTabs"] .react-aria-SelectionIndicator, [data-testid="stTabs"] [data-baseweb="tab-highlight"], [data-testid="stTabs"] [data-baseweb="tab-border"] {{ display: none !important; }}
[data-testid="stTabs"] [role="tablist"], [data-testid="stTabs"] [role="tablist"]::after {{ border: 0 !important; box-shadow: none !important; }}
.stButton > button, .stDownloadButton > button, [data-testid="stPageLink"] a {{ border: 2px solid {LINE}; border-radius: 999px;
  background: #fff; color: {INK}; font-weight: 800; box-shadow: 0 4px 0 {LINE}; padding: 6px 20px; transition: transform .08s; }}
.stButton > button:hover, .stDownloadButton > button:hover, [data-testid="stPageLink"] a:hover {{ border-color: {ORANGE}; color: {ORANGE}; }}
.stButton > button:active, .stDownloadButton > button:active {{ transform: translateY(3px); box-shadow: 0 1px 0 {LINE}; }}
.stButton > button[kind="primary"], .st-key-cta [data-testid="stPageLink"] a {{ background: {ORANGE}; border-color: #8E3B10; color: #fff;
  box-shadow: 0 4px 0 #8E3B10; }}
.st-key-cta [data-testid="stPageLink"] a p, .st-key-cta [data-testid="stPageLink"] a span {{ color: #fff; font-weight: 800; }}
.st-key-cta [data-testid="stPageLink"] a:hover {{ color: #fff; border-color: #8E3B10; filter: brightness(1.06); }}
div[data-baseweb="select"] > div, div[data-baseweb="input"] > div, .stTextInput input {{ border-radius: 16px !important; border: 2px solid {LINE} !important; }}
details[data-testid="stExpander"] {{ border: 2px solid {LINE}; border-radius: 18px; background: #fff; box-shadow: 0 4px 0 {LINE}; }}
[data-testid="stFileUploaderDropzone"] {{ border: 2px dashed #9DB9D9; border-radius: 20px; background: {SAND}; }}
[data-testid="stDataFrame"] {{ border-radius: 16px; overflow: hidden; border: 2px solid {LINE}; }}


/* Kartu sebaris sama tinggi */
[data-testid="stHorizontalBlock"] {{ align-items: stretch; }}
[data-testid="stColumn"]:has(.card, .kpi) > [data-testid="stVerticalBlock"] {{ height: 100%; }}
[data-testid="stElementContainer"]:has(.card, .kpi), [data-testid="stMarkdown"]:has(.card, .kpi),
[data-testid="stMarkdown"] :has(.card, .kpi) {{ height: 100%; }}
[data-testid="stTabs"] > div:first-child {{ border-bottom: 0 !important; }}
/* ---------- Huruf: paksa Nunito (Streamlit memakai Source Sans), ikon Material dikecualikan ---------- */
[data-testid="stMarkdownContainer"], [data-testid="stMarkdownContainer"] *:not([data-testid="stIconMaterial"]),
[data-testid="stTopNav"] *:not([data-testid="stIconMaterial"]), [data-testid="stTab"] *, .stButton button *,
.stDownloadButton button *, [data-testid="stPageLink"] a *:not([data-testid="stIconMaterial"]), label *, [data-baseweb="select"] *,
[data-testid="stMetric"] *, [data-testid="stCaptionContainer"] *, [data-testid="stExpander"] summary *:not([data-testid="stIconMaterial"]) {{
  font-family: 'Nunito', system-ui, sans-serif !important; }}
/* ---------- Navigasi atas: tombol pil ---------- */
[data-testid="stTopNav"] {{ gap: 8px; }}
[data-testid="stTopNavSection"], [data-testid="stTopNavLink"] {{ border: 2px solid {LINE} !important; border-radius: 999px !important;
  background: #fff !important; box-shadow: 0 3px 0 {LINE}; padding: 3px 14px !important; margin: 0 2px; }}
[data-testid="stTopNavSection"] p, [data-testid="stTopNavLink"] p {{ font-weight: 800; color: {INK}; font-size: .92rem; }}
[data-testid="stTopNavSection"]:hover, [data-testid="stTopNavLink"]:hover {{ border-color: {ORANGE} !important; }}
[data-testid="stTopNavSection"][aria-expanded="true"], [data-testid="stTopNavLink"][aria-current="page"] {{
  background: {ORANGE} !important; border-color: #8E3B10 !important; box-shadow: 0 3px 0 #8E3B10; }}
[data-testid="stTopNavSection"][aria-expanded="true"] p, [data-testid="stTopNavLink"][aria-current="page"] p {{ color: #fff; }}
@media (max-width: 760px) {{ .band-in {{ flex-direction: column; align-items: flex-start; }} .band-in .lupi {{ width: 150px; }}
  .hero-title {{ font-size: 2rem; }} .pagehead h1 {{ font-size: 1.7rem; }} }}
</style>
"""


def setup(title: str = "LesiIR") -> None:
    st.markdown(CSS, unsafe_allow_html=True)


# ---------- Plotly ----------
_TEMPLATE = go.layout.Template()
_TEMPLATE.layout = go.Layout(
    font=dict(family="Nunito, sans-serif", size=13, color=INK),
    paper_bgcolor="white", plot_bgcolor="white",
    colorway=["#0B3C5D", "#D55E00", "#009E73", "#56B4E9", "#8A8F98", "#CC79A7"],
    margin=dict(l=50, r=30, t=95, b=50),
    title=dict(font=dict(family="Nunito, sans-serif", size=18, color=INK), x=0.01),
    xaxis=dict(gridcolor="#ECE8F5", linecolor=LINE, zerolinecolor=LINE, ticks="outside", tickcolor=LINE),
    yaxis=dict(gridcolor="#ECE8F5", linecolor=LINE, zerolinecolor=LINE),
    legend=dict(orientation="h", yanchor="bottom", y=1.02, xanchor="left", x=0, bgcolor="rgba(255,255,255,0)"),
    hoverlabel=dict(font_family="Nunito", bgcolor="white", bordercolor=LINE),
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
def hero(eyebrow: str, title: str, text: str, bubble: str = "Halo! Mau cari kasus lesi yang mirip?") -> None:
    """Pita besar di Beranda: maskot dengan balon ucapan di kiri, judul di kanan."""
    st.markdown(
        '<div class="band sky"><div class="cloud c1"></div><div class="cloud c2"></div><div class="band-in">'
        f'<div class="hero-left"><div class="bubble">{html.escape(bubble)}</div>{mascot(230)}</div>'
        f'<div><div class="eyebrow">{html.escape(eyebrow)}</div><div class="hero-title">{html.escape(title)}</div>'
        f'<p class="hero-text">{html.escape(text)}</p></div></div></div>', unsafe_allow_html=True)


def page_head(eyebrow: str, title: str, text: str = "") -> None:
    tone = PAGE_TONE.get(eyebrow, "sky")
    p = f"<p>{html.escape(text)}</p>" if text else ""
    st.markdown(
        f'<div class="band {tone}"><div class="cloud c1"></div><div class="band-in">{mascot(120)}'
        f'<div class="pagehead"><div class="eyebrow">{html.escape(eyebrow)}</div><h1>{html.escape(title)}</h1>{p}</div>'
        '</div></div>', unsafe_allow_html=True)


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
