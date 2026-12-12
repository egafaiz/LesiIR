"""Pemuat data hasil penelitian. Semua angka berasal dari berkas di folder data/."""
from __future__ import annotations

import json
from pathlib import Path

import numpy as np
import pandas as pd
import streamlit as st

ROOT = Path(__file__).resolve().parent.parent
DATA = ROOT / "data" if (ROOT / "data").is_dir() else ROOT.parent / "data"
ASSETS = ROOT / "assets"


@st.cache_data(show_spinner=False)
def meta() -> dict:
    return json.loads((DATA / "results.json").read_text(encoding="utf-8"))


@st.cache_data(show_spinner=False)
def distribusi() -> dict:
    return json.loads((DATA / "distribusi.json").read_text(encoding="utf-8"))


@st.cache_data(show_spinner=False)
def referensi() -> dict:
    return json.loads((DATA / "referensi.json").read_text(encoding="utf-8"))


def _tidy(df: pd.DataFrame, skenario: str) -> pd.DataFrame:
    """Ubah tabel lebar (model x metrik, kolom *_sd) menjadi tabel panjang."""
    df = df.copy()
    df.index.name = "model"
    nilai = [c for c in df.columns if not c.endswith("_sd")]
    out = []
    for m in nilai:
        sd = df[f"{m}_sd"] if f"{m}_sd" in df.columns else np.nan
        out.append(pd.DataFrame({"model": df.index, "metrik": m, "nilai": df[m].values,
                                 "sd": sd.values if hasattr(sd, "values") else sd, "skenario": skenario}))
    return pd.concat(out, ignore_index=True)


@st.cache_data(show_spinner=False)
def s1() -> pd.DataFrame:
    return pd.read_csv(DATA / "hasil_S1.csv", index_col=0)


@st.cache_data(show_spinner=False)
def s2() -> pd.DataFrame:
    """S2 dan S3 (ablasi) berbagi satu berkas: baris M1..PEMB, USULAN, D, DW, DWR, R."""
    return pd.read_csv(DATA / "hasil_S2_S3.csv", index_col=0)


@st.cache_data(show_spinner=False)
def s4_mentah() -> pd.DataFrame:
    return pd.read_csv(DATA / "hasil_S4_mentah.csv")


@st.cache_data(show_spinner=False)
def s4_ringkas() -> pd.DataFrame:
    """Rerata dan simpangan baku antarbenih, dihitung dari data mentah per benih."""
    d = s4_mentah()
    kol = ["P@1", "P@5", "P@10", "mAP", "macro-mAP", "macro-P@5"]
    g = d.groupby(["model", "persen_lokal"])[kol].agg(["mean", "std"])
    return g


@st.cache_data(show_spinner=False)
def long_s1s2() -> pd.DataFrame:
    a = _tidy(s1(), "S1 per citra")
    b = _tidy(s2().loc[["M1", "M2", "M3", "USULAN", "PEMB"]], "S2 per lesi")
    return pd.concat([a, b], ignore_index=True)


@st.cache_data(show_spinner=False)
def long_s4() -> pd.DataFrame:
    g = s4_ringkas()
    rows = []
    for (model, pct), r in g.iterrows():
        for m in ["P@1", "P@5", "P@10", "mAP", "macro-mAP", "macro-P@5"]:
            rows.append({"model": model, "persen": int(pct), "metrik": m,
                         "nilai": r[(m, "mean")], "sd": r[(m, "std")]})
    return pd.DataFrame(rows)


def fmt(x: float | None, nd: int = 3) -> str:
    """Format angka berkoma desimal (gaya Indonesia)."""
    if x is None or (isinstance(x, float) and np.isnan(x)):
        return "–"
    return f"{x:,.{nd}f}".replace(",", "§").replace(".", ",").replace("§", ".")


def fmt_pct(x: float, nd: int = 1) -> str:
    return fmt(100 * x, nd) + "%"


def fmt_delta(x: float, nd: int = 3) -> str:
    s = fmt(abs(x), nd)
    return ("+" if x >= 0 else "−") + s


def csv_bytes(df: pd.DataFrame, index: bool = True) -> bytes:
    return df.to_csv(index=index).encode("utf-8")
