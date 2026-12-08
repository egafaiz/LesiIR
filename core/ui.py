"""Tema, komponen HTML, dan templat Plotly yang dipakai semua halaman."""
from __future__ import annotations

import html

import plotly.graph_objects as go
import plotly.io as pio
import streamlit as st

from core.config import BLUE, INK, LINE, MUTED, NAVY, ORANGE, PAPER, SAND

FONT_URL = ("https://fonts.googleapis.com/css2?family=Inter:wght@400;500;600;700"
            "&family=Space+Grotesk:wght@500;600;700&display=swap")

CSS = f"""
<style>
@import url('{FONT_URL}');
html, body, [class*="css"], .stApp {{ font-family: 'Inter', system-ui, sans-serif; color: {INK}; }}
.stApp {{ background: {PAPER}; }}
h1, h2, h3, h4 {{ font-family: 'Space Grotesk', 'Inter', sans-serif !important; color: {INK}; letter-spacing: -0.01em; }}
h1 {{ font-weight: 700 !important; }}
.block-container {{ padding-top: 4.2rem; padding-bottom: 3rem; max-width: 1280px; }}
[data-testid="stSidebar"] {{ background: {NAVY}; }}
[data-testid="stSidebar"] * {{ color: #E7EEF5; }}
[data-testid="stSidebar"] hr {{ border-color: #2C4A66; }}
[data-testid="stSidebarNav"] a, [data-testid="stSidebarNavLink"] {{ border-radius: 10px; }}
[data-testid="stSidebarNavLink"][aria-current="page"] {{ background: #1D4163; }}
[data-testid="stSidebarNavLink"]:hover {{ background: #183550; }}
[data-testid="stSidebar"] [data-testid="stCaptionContainer"] {{ color: #9FB6CC; }}
.hero {{ background: linear-gradient(135deg, {NAVY} 0%, #17476B 100%); color: #F7F5F0; padding: 38px 44px;
  border-radius: 22px; margin-bottom: 22px; }}
.hero h1 {{ color: #F7F5F0; font-size: 2.35rem; margin: 6px 0 10px 0; line-height: 1.12; }}
.hero p {{ color: #C9D6E2; font-size: 1.08rem; margin: 0; max-width: 820px; line-height: 1.55; }}
.eyebrow {{ font-size: .78rem; letter-spacing: .16em; font-weight: 600; color: #F4A873; text-transform: uppercase; }}
.eyebrow.dark {{ color: {ORANGE}; }}
.pagehead h1 {{ font-size: 2rem; margin: 2px 0 6px 0; }}
.pagehead p {{ color: {MUTED}; font-size: 1.04rem; margin: 0 0 8px 0; max-width: 860px; }}
.kpi {{ background: #fff; border: 1px solid {LINE}; border-radius: 18px; padding: 18px 20px; height: 100%; }}
.kpi .v {{ font-family: 'Space Grotesk', sans-serif; font-size: 2rem; font-weight: 700; color: {ORANGE}; line-height: 1.05; }}
.kpi .v.blue {{ color: {BLUE}; }}
.kpi .l {{ font-size: .95rem; font-weight: 600; margin-top: 6px; color: {INK}; }}
.kpi .s {{ font-size: .85rem; color: {MUTED}; margin-top: 2px; }}
.card {{ background: #fff; border: 1px solid {LINE}; border-radius: 18px; padding: 20px 22px; height: 100%; }}
.card h4 {{ margin: 0 0 6px 0; font-size: 1.08rem; }}
.card p {{ margin: 0; color: {MUTED}; font-size: .95rem; line-height: 1.5; }}
.card .tag {{ font-size: .72rem; letter-spacing: .12em; font-weight: 700; color: {BLUE}; text-transform: uppercase; }}
.card.dark {{ background: {NAVY}; border-color: {NAVY}; }}
.card.dark h4 {{ color: #F7F5F0; }} .card.dark p {{ color: #C9D6E2; }} .card.dark .tag {{ color: #F4A873; }}
.card.sand {{ background: {SAND}; border-color: {SAND}; }}
.callout {{ border-left: 5px solid {BLUE}; background: #fff; border-radius: 12px; padding: 14px 18px; margin: 10px 0 14px 0;
  border-top: 1px solid {LINE}; border-right: 1px solid {LINE}; border-bottom: 1px solid {LINE}; }}
.callout.warn {{ border-left-color: {ORANGE}; }}
.callout b {{ color: {INK}; }}
.callout, .callout p {{ color: {INK}; font-size: .97rem; line-height: 1.5; }}
.pill {{ display: inline-block; padding: 3px 12px; border-radius: 999px; font-size: .8rem; font-weight: 600;
  background: {SAND}; color: {INK}; margin: 0 6px 6px 0; }}
.step {{ display: flex; gap: 14px; align-items: flex-start; background: #fff; border: 1px solid {LINE};
  border-radius: 16px; padding: 14px 18px; margin-bottom: 10px; }}
.step .n {{ font-family: 'Space Grotesk'; font-weight: 700; font-size: 1.5rem; color: {BLUE}; min-width: 28px; }}
.step p {{ margin: 0; color: {MUTED}; font-size: .95rem; }} .step b {{ color: {INK}; }}
.flow {{ display: flex; gap: 8px; align-items: stretch; flex-wrap: wrap; margin: 8px 0 14px 0; }}
.flow .box {{ flex: 1 1 150px; background: #fff; border: 1px solid {LINE}; border-radius: 14px; padding: 12px 14px; }}
.flow .box b {{ display: block; font-size: .95rem; }} .flow .box span {{ color: {MUTED}; font-size: .85rem; }}
.flow .arrow {{ align-self: center; color: {ORANGE}; font-weight: 700; }}
.footer {{ color: {MUTED}; font-size: .82rem; text-align: center; padding-top: 28px; }}
div[data-testid="stTabs"] button[role="tab"] {{ font-weight: 600; }}
div[data-testid="stMetric"] {{ background: #fff; border: 1px solid {LINE}; border-radius: 16px; padding: 12px 16px; }}
.imgtag {{ font-size: .78rem; font-weight: 600; padding: 2px 8px; border-radius: 8px; color: #fff; display: inline-block; }}
</style>
"""


def setup(title: str = "LesiIR") -> None:
    st.markdown(CSS, unsafe_allow_html=True)


# ---------- Plotly ----------
_TEMPLATE = go.layout.Template()
_TEMPLATE.layout = go.Layout(
    font=dict(family="Inter, sans-serif", size=13, color=INK),
    paper_bgcolor="white", plot_bgcolor="white",
    colorway=["#0B3C5D", "#D55E00", "#009E73", "#56B4E9", "#8A8F98", "#CC79A7"],
    margin=dict(l=50, r=30, t=95, b=50),
    title=dict(font=dict(family="Space Grotesk, Inter, sans-serif", size=17, color=INK), x=0.01),
    xaxis=dict(gridcolor="#ECE8DF", linecolor=LINE, zerolinecolor=LINE, ticks="outside", tickcolor=LINE),
    yaxis=dict(gridcolor="#ECE8DF", linecolor=LINE, zerolinecolor=LINE),
    legend=dict(orientation="h", yanchor="bottom", y=1.02, xanchor="left", x=0, bgcolor="rgba(255,255,255,0)"),
    hoverlabel=dict(font_family="Inter", bgcolor="white", bordercolor=LINE),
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
def hero(eyebrow: str, title: str, text: str) -> None:
    st.markdown(f'<div class="hero"><div class="eyebrow">{html.escape(eyebrow)}</div>'
                f'<h1>{html.escape(title)}</h1><p>{html.escape(text)}</p></div>', unsafe_allow_html=True)


def page_head(eyebrow: str, title: str, text: str = "") -> None:
    p = f"<p>{html.escape(text)}</p>" if text else ""
    st.markdown(f'<div class="pagehead"><div class="eyebrow dark">{html.escape(eyebrow)}</div>'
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
               'Hasil penelitian akademik, bukan alat diagnosis. Jangan dipakai untuk keputusan klinis.</div>',
               unsafe_allow_html=True)
