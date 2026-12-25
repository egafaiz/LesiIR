"""Konstanta bersama: warna, nama model, metrik, dan teks penjelas."""

APP_TITLE = "LesiIR · Temu Kembali Citra Lesi Kulit"

# Palet "Segar": teal dalam, aksen koral, latar tinted. Warna model di bawah tetap (ramah buta warna).
NAVY = "#0E4A5A"
INK = "#12263A"
MUTED = "#51677A"
LINE = "#DCE9EE"
PAPER = "#FFFFFF"
SAND = "#F0F8F8"
ORANGE = "#D9512C"   # koral: aksen dan tombol utama
BLUE = "#0E7C86"     # teal
GREEN = "#2F9E6B"
PURPLE = "#4F5DD6"
YELLOW = "#FFC857"
# Warna tint kartu dan latar
SKY = "#E6F6F5"
MINT = "#EAF8F0"
CREAM = "#FFF4DF"
LAV = "#EEF0FF"

MODEL_ORDER = ["M1", "M2", "M3", "USULAN", "PEMB"]
MODEL_NAME = {
    "M1": "M1 Handcrafted",
    "M2": "M2 ResNet-50",
    "M3": "M3 DINOv2-base",
    "USULAN": "Usulan",
    "PEMB": "Pembanding terlatih",
}
MODEL_DESC = {
    "M1": "HSV + LBP + GLCM (150 dimensi), tanpa pelatihan",
    "M2": "ResNet-50 berbobot ImageNet (2048 dimensi), tanpa pelatihan",
    "M3": "DINOv2-base, token CLS (768 dimensi), tanpa pelatihan",
    "USULAN": "M3 + 8 tampilan dihedral + whitening PCA 256 + re-ranking k-reciprocal",
    "PEMB": "ResNet-50 yang dilatih dengan label diagnosis (3 epoch)",
}
MODEL_COLOR = {
    "M1": "#8A8F98",
    "M2": "#56B4E9",
    "M3": "#009E73",
    "USULAN": "#D55E00",
    "PEMB": "#0B3C5D",
}

ABLASI_ORDER = ["M3", "D", "DW", "DWR", "R"]
ABLASI_NAME = {
    "M3": "M3 (dasar)",
    "D": "D: + tampilan dihedral",
    "DW": "DW: + whitening",
    "DWR": "DWR: + re-ranking (= Usulan)",
    "R": "R: re-ranking saja",
}
ABLASI_PARTS = {  # komponen yang aktif
    "M3": (False, False, False),
    "D": (True, False, False),
    "DW": (True, True, False),
    "DWR": (True, True, True),
    "R": (False, False, True),
}

METRICS = ["P@1", "P@5", "P@10", "mAP", "macro-mAP", "macro-P@5"]
METRIC_DESC = {
    "P@1": "Peringkat pertama berkelas sama dengan kueri (rerata atas kueri).",
    "P@5": "Porsi hasil berkelas sama dalam 5 peringkat teratas.",
    "P@10": "Porsi hasil berkelas sama dalam 10 peringkat teratas.",
    "mAP": "Rerata average precision atas semua kueri. Didominasi kelas mayoritas (nv).",
    "macro-mAP": "AP dirata-rata per kelas lebih dulu, sehingga kelas kecil berbobot sama.",
    "macro-P@5": "P@5 dirata-rata per kelas, sehingga kelas kecil berbobot sama.",
    "rho1": "Porsi kueri yang peringkat pertamanya berasal dari lesi yang sama (ukuran kebocoran).",
}

CLASS_COLOR = {
    "akiec": "#E69F00", "bcc": "#56B4E9", "bkl": "#009E73", "df": "#CC79A7",
    "mel": "#D55E00", "nv": "#0072B2", "vasc": "#6A3D9A",
}
CLASS_LABEL = {
    "akiec": "Keratosis aktinik (akiec)", "bcc": "Karsinoma sel basal (bcc)",
    "bkl": "Keratosis jinak (bkl)", "df": "Dermatofibroma (df)",
    "mel": "Melanoma (mel)", "nv": "Nevus (nv)", "vasc": "Lesi vaskular (vasc)",
}

# Nilai referensi (dari laporan)
CHANCE_S4_P1 = 0.128  # tebakan acak berbobot proporsi kelas pada kueri S4
MAJORITY_P1_S2 = 0.669  # selalu menjawab kelas nv pada S2
