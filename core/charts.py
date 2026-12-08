"""Fungsi grafik Plotly yang dipakai ulang oleh beberapa halaman."""
from __future__ import annotations

import numpy as np
import pandas as pd
import plotly.graph_objects as go

from core import data as D
from core.config import MODEL_COLOR, MODEL_NAME, MODEL_ORDER, INK, MUTED


def _tick(nd=2):
    return ",.%df" % nd


def grouped_bars(df_long: pd.DataFrame, metrics: list[str], models: list[str], title: str = "",
                 error: bool = True, ylim: float | None = None) -> go.Figure:
    """df_long: kolom model, metrik, nilai, sd. Satu kelompok per metrik, satu batang per model."""
    fig = go.Figure()
    for m in models:
        d = df_long[(df_long.model == m) & (df_long.metrik.isin(metrics))].set_index("metrik").reindex(metrics)
        fig.add_bar(x=metrics, y=d["nilai"], name=m, marker_color=MODEL_COLOR.get(m, "#888"),
                    error_y=dict(type="data", array=d["sd"].fillna(0), visible=error, thickness=1.2, width=3),
                    text=None if error else [D.fmt(v, 2) for v in d["nilai"]], textposition="outside", textfont=dict(size=11),
                    hovertemplate="%{x}<br>" + MODEL_NAME.get(m, m) + ": %{y:.3f}<extra></extra>")
    fig.update_layout(barmode="group", title=title, yaxis_title="Nilai", bargap=0.22, bargroupgap=0.05)
    fig.update_yaxes(range=[0, ylim or min(1.05, float(df_long["nilai"].max()) * 1.2 + 0.05)], tickformat=",.1f")
    return fig


def radar(df: pd.DataFrame, models: list[str], metrics: list[str], title: str = "") -> go.Figure:
    fig = go.Figure()
    for m in models:
        v = [float(df.loc[m, k]) for k in metrics]
        fig.add_trace(go.Scatterpolar(r=v + v[:1], theta=metrics + metrics[:1], name=m, fill="toself", opacity=0.45,
                                      line=dict(color=MODEL_COLOR.get(m), width=2),
                                      hovertemplate="%{theta}: %{r:.3f}<extra>" + m + "</extra>"))
    fig.update_layout(title=title, polar=dict(radialaxis=dict(range=[0, 1], gridcolor="#ECE8DF", tickformat=",.1f"),
                                              angularaxis=dict(gridcolor="#ECE8DF")), margin=dict(l=60, r=60, t=70, b=40))
    return fig


def heat(z: np.ndarray, x: list[str], y: list[str], title: str = "", zmid: float | None = 0.0, fmt: str = ".3f",
         colorbar_title: str = "") -> go.Figure:
    fig = go.Figure(go.Heatmap(z=z, x=x, y=y, zmid=zmid, colorscale=[[0, "#D55E00"], [0.5, "#FFFFFF"], [1, "#0B3C5D"]],
                               text=[[D.fmt(v, 3) for v in r] for r in z], texttemplate="%{text}",
                               colorbar=dict(title=colorbar_title), hovertemplate="%{y} − %{x}: %{z:.3f}<extra></extra>"))
    fig.update_layout(title=title)
    fig.update_yaxes(autorange="reversed")
    return fig


def dumbbell(df_a: pd.Series, df_b: pd.Series, labels: tuple[str, str], title: str = "", models=None) -> go.Figure:
    """Dua titik per model (mis. S1 dan S2) dengan garis penghubung."""
    models = models or list(df_a.index)
    fig = go.Figure()
    for m in models:
        fig.add_trace(go.Scatter(x=[df_a[m], df_b[m]], y=[m, m], mode="lines", line=dict(color="#CFC8B8", width=4),
                                 showlegend=False, hoverinfo="skip"))
    fig.add_trace(go.Scatter(x=[df_a[m] for m in models], y=models, mode="markers", name=labels[0],
                             marker=dict(size=14, color="#D55E00"), hovertemplate="%{y}: %{x:.3f}<extra>" + labels[0] + "</extra>"))
    fig.add_trace(go.Scatter(x=[df_b[m] for m in models], y=models, mode="markers", name=labels[1],
                             marker=dict(size=14, color="#0B3C5D"), hovertemplate="%{y}: %{x:.3f}<extra>" + labels[1] + "</extra>"))
    fig.update_layout(title=title, xaxis_title="Nilai")
    fig.update_yaxes(autorange="reversed")
    return fig


def line_models(df_long: pd.DataFrame, metric: str, models: list[str], x: str = "persen", title: str = "") -> go.Figure:
    fig = go.Figure()
    for m in models:
        d = df_long[(df_long.model == m) & (df_long.metrik == metric)].sort_values(x)
        fig.add_trace(go.Scatter(x=d[x], y=d["nilai"], mode="lines+markers", name=m,
                                 line=dict(color=MODEL_COLOR.get(m), width=3), marker=dict(size=9),
                                 error_y=dict(type="data", array=d["sd"].fillna(0), thickness=1.2, width=4),
                                 hovertemplate="%{x}% lokal: %{y:.3f}<extra>" + m + "</extra>"))
    fig.update_layout(title=title, xaxis=dict(title="Pasien lokal di galeri (%)", tickvals=[0, 10, 25]),
                      yaxis_title=metric)
    return fig
