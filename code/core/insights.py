"""Temuan utama yang dihitung langsung dari data (tidak ditulis tangan)."""
from __future__ import annotations

import numpy as np

from core import data as D
from core.config import MODEL_ORDER


def leakage() -> dict:
    a, b = D.s1(), D.s2()
    mods = MODEL_ORDER
    dp1 = {m: a.loc[m, "P@1"] - b.loc[m, "P@1"] for m in mods}
    dmap = {m: a.loc[m, "mAP"] - b.loc[m, "mAP"] for m in mods}
    rho = {m: a.loc[m, "rho1"] for m in mods}
    return {"dP1": dp1, "dmAP": dmap, "rho1": rho,
            "dP1_min": min(dp1.values()), "dP1_max": max(dp1.values()),
            "dmAP_min": min(dmap.values()), "dmAP_max": max(dmap.values()),
            "rho_min": min(rho.values()), "rho_max": max(rho.values())}


def usulan_vs_m3() -> dict:
    b = D.meta()["bootstrap_USULAN_vs_M3_mAP"]
    s2 = D.s2()
    return {"diff": b["selisih"], "lo": b["ci95"][0], "hi": b["ci95"][1],
            "mAP_usulan": s2.loc["USULAN", "mAP"], "mAP_m3": s2.loc["M3", "mAP"],
            "mp5_usulan": s2.loc["USULAN", "macro-P@5"], "mp5_m3": s2.loc["M3", "macro-P@5"]}


def s4_gain(metric: str = "P@1") -> dict:
    g = D.s4_ringkas()
    out = {}
    for m in MODEL_ORDER:
        out[m] = {p: g.loc[(m, p), (metric, "mean")] for p in (0, 10, 25)}
    return out


def best_by_metric(df, metrics, exclude=()):
    res = {}
    for m in metrics:
        s = df[m].drop(index=list(exclude), errors="ignore")
        res[m] = (s.idxmax(), float(s.max()))
    return res


def seed_consistency(metric: str, a: str = "USULAN", b: str = "M3") -> dict:
    """Selisih a minus b untuk tiap benih pada S4, per persen galeri lokal."""
    d = D.s4_mentah()
    out = {}
    for p in sorted(d["persen_lokal"].unique()):
        x = d[(d.persen_lokal == p)].pivot(index="seed", columns="model", values=metric)
        out[int(p)] = (x[a] - x[b]).to_dict()
    return out


def leakage_analytic(frac_test: float) -> dict:
    """Perkiraan porsi citra uji yang punya 'saudara' (citra dari lesi sama) di sisi latih bila data
    dibagi acak per citra. Perhitungan analitik dari distribusi citra per lesi, bukan hasil eksperimen."""
    dist = D.distribusi()["citra_per_lesi"]
    n_img = sum(int(k) * v for k, v in dist.items())
    tot = 0.0
    for k, v in dist.items():
        k = int(k)
        tot += k * v * (1 - frac_test ** (k - 1))
    n_multi_img = sum(int(k) * v for k, v in dist.items() if int(k) > 1)
    return {"share_with_sibling": tot / n_img, "n_img": n_img,
            "share_multi": n_multi_img / n_img,
            "lesions_multi": sum(v for k, v in dist.items() if int(k) > 1),
            "lesions": sum(dist.values())}


def pairwise_diff(metric: str, scenario: str = "S2") -> np.ndarray:
    df = D.s2() if scenario == "S2" else D.s1()
    mods = [m for m in MODEL_ORDER if m in df.index]
    v = df.loc[mods, metric].values
    return mods, v[:, None] - v[None, :]
