"""Mesin pencarian citra untuk halaman demo.

Fitur M1, whitening PCA, re-ranking k-reciprocal, dan metrik mengikuti kode eksperimen
(notebook final project). Ekstraktor DINOv2 bersifat opsional dan hanya aktif bila PyTorch terpasang.
"""
from __future__ import annotations

import io
from dataclasses import dataclass

import numpy as np
from PIL import Image

IMNET_MEAN = (0.485, 0.456, 0.406)
IMNET_STD = (0.229, 0.224, 0.225)
SIZE = 224


# ------------------------------------------------------------------ citra
def load_image(src) -> np.ndarray:
    """Baca berkas, path, atau bytes menjadi array uint8 RGB 224x224 (ubah ukuran langsung, seperti praproses penelitian)."""
    if isinstance(src, (bytes, bytearray)):
        src = io.BytesIO(src)
    im = Image.open(src).convert("RGB").resize((SIZE, SIZE), Image.BICUBIC)
    return np.asarray(im, dtype=np.uint8)


# ------------------------------------------------------------------ fitur M1
def feature_m1(img: np.ndarray) -> np.ndarray:
    """Histogram HSV 8x3x3 (72) + LBP seragam P=8,16,24 (10+18+26) + GLCM 6 sifat x 4 arah (24) = 150 dimensi."""
    import cv2
    from skimage.feature import graycomatrix, graycoprops, local_binary_pattern

    hsv = cv2.cvtColor(img, cv2.COLOR_RGB2HSV)
    h = cv2.calcHist([hsv], [0, 1, 2], None, [8, 3, 3], [0, 180, 0, 256, 0, 256]).ravel()
    h = h / (h.sum() + 1e-8)
    g = cv2.cvtColor(img, cv2.COLOR_RGB2GRAY)
    lb = []
    for P, R in ((8, 1), (16, 2), (24, 3)):
        l = local_binary_pattern(g, P, R, "uniform")
        v = np.bincount(l.astype(int).ravel(), minlength=P + 2).astype(np.float32)
        lb.append(v / (v.sum() + 1e-8))
    q = (g // 8).astype(np.uint8)
    gl = graycomatrix(q, [1], [0, np.pi / 4, np.pi / 2, 3 * np.pi / 4], levels=32, symmetric=True, normed=True)
    tx = np.concatenate([graycoprops(gl, p)[0] for p in ("contrast", "dissimilarity", "homogeneity",
                                                          "energy", "correlation", "ASM")])
    return np.concatenate([h, *lb, tx]).astype(np.float32)


def features_m1(imgs: list[np.ndarray]) -> np.ndarray:
    return np.stack([feature_m1(i) for i in imgs])


# ------------------------------------------------------------------ DINOv2 (opsional)
def torch_available() -> bool:
    try:
        import torch  # noqa: F401
        return True
    except Exception:
        return False


def dihedral_np(img: np.ndarray) -> list[np.ndarray]:
    """8 tampilan dihedral: 4 rotasi dengan dan tanpa pencerminan horizontal."""
    out = []
    for flip in (False, True):
        x = img[:, ::-1] if flip else img
        for k in range(4):
            out.append(np.ascontiguousarray(np.rot90(x, k)))
    return out


def features_dino(imgs: list[np.ndarray], dihedral: bool = False, model=None) -> np.ndarray:
    """Token CLS DINOv2-base (768 dimensi), L2 per tampilan lalu dirata-rata.

    Catatan: jalur ini belum diuji di lingkungan pengembangan dashboard (tanpa PyTorch dan tanpa akses
    ke server bobot). Kode mengikuti ekstraktor yang dipakai pada notebook eksperimen."""
    import torch

    model = model or load_dino()
    mean = torch.tensor(IMNET_MEAN).view(1, 3, 1, 1)
    std = torch.tensor(IMNET_STD).view(1, 3, 1, 1)
    out = []
    with torch.no_grad():
        for im in imgs:
            views = dihedral_np(im) if dihedral else [im]
            x = torch.from_numpy(np.stack(views)).permute(0, 3, 1, 2).float() / 255.0
            f = model((x - mean) / std).float()
            f = torch.nn.functional.normalize(f, dim=1).mean(0)
            out.append(f.numpy())
    return np.stack(out)


def load_dino():
    import torch

    m = torch.hub.load("facebookresearch/dinov2", "dinov2_vitb14", trust_repo=True)
    return m.eval()


# ------------------------------------------------------------------ pemrosesan fitur
def l2n(x: np.ndarray) -> np.ndarray:
    return x / (np.linalg.norm(x, axis=1, keepdims=True) + 1e-12)


def zscore_by_gallery(X: np.ndarray, gal_idx) -> np.ndarray:
    """Normalisasi M1: rerata dan simpangan baku dari galeri saja."""
    mu = X[gal_idx].mean(0)
    sd = X[gal_idx].std(0) + 1e-8
    return (X - mu) / sd


def whiten_fit(gal: np.ndarray, dim: int = 256):
    """PCA whitening yang dipelajari dari galeri; mengembalikan fungsi transformasi + L2."""
    mu = gal.mean(0)
    Xc = gal - mu
    U, S, Vt = np.linalg.svd(Xc, full_matrices=False)
    d = int(max(1, min(dim, Vt.shape[0], gal.shape[0] - 1)))
    var = (S[:d] ** 2) / max(gal.shape[0] - 1, 1)
    comp = Vt[:d]
    scale = 1.0 / np.sqrt(var + 1e-12)
    return lambda x: l2n((x - mu) @ comp.T * scale), d


def k_reciprocal(qf: np.ndarray, gf: np.ndarray, k1: int = 20, k2: int = 6, lam: float = 0.3) -> np.ndarray:
    """Re-ranking k-reciprocal (Zhong dkk., 2017). Mengembalikan jarak (nq x ng); kecil berarti mirip."""
    feat = np.vstack([qf, gf]).astype(np.float32)
    nq, N = len(qf), len(feat)
    k1 = int(max(2, min(k1, N - 2)))
    k2 = int(max(1, min(k2, k1)))
    d = np.maximum(2 - 2 * feat @ feat.T, 0)
    d = (d / (d.max(0, keepdims=True) + 1e-12)).T.astype(np.float32)
    K = k1 + 1
    top = np.empty((N, K), np.int32)
    for i in range(0, N, 1000):
        blk = d[i:i + 1000]
        ap = np.argpartition(blk, K - 1, axis=1)[:, :K]
        o = np.take_along_axis(blk, ap, 1).argsort(1)
        top[i:i + 1000] = np.take_along_axis(ap, o, 1)
    V = np.zeros((N, N), np.float32)
    h = int(round(k1 / 2)) + 1
    for i in range(N):
        fw = top[i]
        bw = top[fw]
        kr = fw[np.where(bw == i)[0]]
        kre = kr
        for c in kr:
            cf = top[c, :h]
            cb = top[cf, :h]
            cr = cf[np.where(cb == c)[0]]
            if len(np.intersect1d(cr, kr)) > 2 / 3 * len(cr):
                kre = np.append(kre, cr)
        kre = np.unique(kre)
        w = np.exp(-d[i, kre])
        V[i, kre] = w / w.sum()
    if k2 > 1:
        V2 = np.zeros_like(V)
        for i in range(N):
            V2[i] = V[top[i, :k2]].mean(0)
        V = V2
    jac = np.zeros((nq, N), np.float32)
    for i in range(nq):
        nz = np.nonzero(V[i])[0]
        mn = np.minimum(V[i, nz][None, :], V[:, nz]).sum(1)
        jac[i] = 1 - mn / (2 - mn)
    fin = jac * (1 - lam) + d[:nq] * lam
    return fin[:, nq:]


@dataclass
class Params:
    whiten: bool = False
    whiten_dim: int = 256
    rerank: bool = False
    k1: int = 20
    k2: int = 6
    lam: float = 0.3


def search(Fq: np.ndarray, Fg: np.ndarray, p: Params):
    """Fq, Fg: fitur dasar (sudah ternormalisasi). Mengembalikan (urutan, kosinus, info).

    urutan: indeks galeri terurut menurut kemiripan akhir; kosinus: kemiripan kosinus pada ruang fitur akhir."""
    q, g = l2n(Fq), l2n(Fg)
    info = {"dim": g.shape[1]}
    if p.whiten and len(g) > 2:
        w, d = whiten_fit(g, p.whiten_dim)
        q, g = w(q), w(g)
        info["dim"] = d
    cos = q @ g.T
    if p.rerank and len(g) > 4:
        sim = -k_reciprocal(q, g, p.k1, p.k2, p.lam)
    else:
        sim = cos
    order = np.argsort(-sim, axis=1, kind="stable")
    return order, cos, info


# ------------------------------------------------------------------ metrik
def relevance(order_row: np.ndarray, y_gal: np.ndarray, y_q) -> np.ndarray:
    return (np.asarray(y_gal)[order_row] == y_q).astype(np.float32)


def precision_at(rel: np.ndarray, k: int) -> float:
    k = min(k, len(rel))
    return float(rel[:k].mean()) if k else float("nan")


def average_precision(rel: np.ndarray) -> float:
    n = rel.sum()
    if n == 0:
        return float("nan")
    cum = np.cumsum(rel)
    pos = np.arange(1, len(rel) + 1)
    return float((cum / pos * rel).sum() / n)


def evaluate(order: np.ndarray, y_gal, y_q) -> dict:
    """Metrik gabungan untuk banyak kueri (mengikuti definisi pada penelitian)."""
    y_gal, y_q = np.asarray(y_gal), np.asarray(y_q)
    rels = [relevance(order[i], y_gal, y_q[i]) for i in range(len(order))]
    p1 = np.array([precision_at(r, 1) for r in rels])
    p5 = np.array([precision_at(r, 5) for r in rels])
    p10 = np.array([precision_at(r, 10) for r in rels])
    ap = np.array([average_precision(r) for r in rels])
    out = {"P@1": float(np.nanmean(p1)), "P@5": float(np.nanmean(p5)),
           "P@10": float(np.nanmean(p10)), "mAP": float(np.nanmean(ap))}
    cls = [c for c in np.unique(y_q)]
    out["macro-mAP"] = float(np.mean([np.nanmean(ap[y_q == c]) for c in cls]))
    out["macro-P@5"] = float(np.mean([p5[y_q == c].mean() for c in cls]))
    return out
