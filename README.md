# LesiIR · Dashboard Temu Kembali Citra Lesi Kulit

Dashboard Streamlit untuk Final Project **Temu Kembali Citra** (Universitas Muhammadiyah Malang):
pencarian kasus lesi kulit yang mirip pada HAM10000 (dermoskopi) dengan kueri lintas perangkat dari PAD-UFES-20 (foto ponsel).

> Hasil penelitian akademik, **bukan alat diagnosis**. Jangan dipakai untuk keputusan klinis.

## Isi dashboard
| Halaman | Isi |
|---|---|
| Beranda | Ringkasan angka dan empat temuan utama |
| Data dan protokol | Komposisi kelas, contoh citra, pemetaan kelas, aturan pembagian data |
| Hasil utama | S1 (per citra, bocor) dan S2 (per lesi): batang, radar, tabel, peringkat |
| Bandingkan model | Heatmap selisih antar model dan perbandingan dua model |
| Kebocoran lesi | Selisih S1–S2, ukuran ρ1, simulasi analitik kebocoran |
| Ablasi | Peran dihedral, whitening, re-ranking; uji bootstrap Usulan vs M3 |
| Lintas perangkat | S4: kurva menurut porsi galeri lokal, hasil per benih |
| Demo pencarian | Cari citra mirip pada galeri mini bawaan (unggah sendiri atau contoh) |
| Metodologi, Referensi | Pipeline, metrik, glosarium, keterbatasan, 31 referensi, unduh data |

## Menjalankan
```bash
cd code
pip install -r requirements.txt
streamlit run app.py
```
Uji: `pip install pytest && pytest tests` (dari folder `code/`)

## Deploy ke Streamlit Community Cloud
1. Buka https://share.streamlit.io lalu **New app**.
2. Repositori `egafaiz/LesiIR`, cabang `main`, berkas utama `code/app.py`.
3. Deploy. Dependensi dibaca dari `requirements.txt`.

## Sumber angka dan batasan
- Semua angka pada halaman hasil dibaca dari berkas di `data/` (tingkat atas repo) (keluaran eksperimen laporan). Tidak ada angka yang dikarang.
- Simulasi kebocoran di halaman *Kebocoran lesi* adalah **perhitungan analitik**, bukan hasil eksperimen, dan diberi label demikian.
- **Demo pencarian** memakai 42 ubin galeri dan fitur buatan tangan (M1). Ini ilustrasi, **bukan reproduksi** hasil laporan.
- Ekstraktor DINOv2 opsional (`requirements-ml.txt`, butuh PyTorch dan mengunduh bobot dari `facebookresearch/dinov2`). Jalur ini **belum diuji** pada dashboard ini.

## Data dan lisensi
- HAM10000: Tschandl dkk., 2018 (CC BY-NC 4.0).
- PAD-UFES-20: Pacheco dkk., 2020 (CC BY 4.0).
- Ubin contoh di `code/assets/demo/` berasal dari kedua dataset, hanya untuk demo non-komersial. Periksa lisensi asli sebelum memakai ulang.

## Penulis
Muhammad Ega Faiz Fadlillah, Ahmad Rifky Perdana, Hilmi Haidar Anwar, dan Agus Eko Minarno (co-author).

## Capsule CodeOcean
Repositori ini dapat diimpor ke CodeOcean lewat **Import from Git** (URL: `https://github.com/egafaiz/LesiIR`).
- Struktur capsule: `code/` (kode dan `run`), `data/` (hasil eksperimen), keluaran ke `/results`.
- Titik masuk: `code/run` (menjalankan uji, lalu `scripts/export_results.py`).
- Keluaran di `/results`: tabel CSV hasil S1, S2/S3, S4, grafik mAP, dan metrik demo mini.
- Environment: Python 3.10+, paket dari `code/requirements-codeocean.txt`.
- Capsule menyajikan hasil sebagai berkas. Dashboard interaktif dijalankan lewat Streamlit (`streamlit run app.py`).
