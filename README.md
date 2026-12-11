# UTS Machine Learning — Prediksi Gagal Bayar Kartu Kredit

Perbandingan *Decision Tree*, Naive Bayes, dan k-Nearest Neighbor (dengan *Logistic Regression*, *dummy*, dan aturan tulisan tangan sebagai pembanding) pada dataset
*Default of Credit Card Clients* (UCI), mengikuti protokol evaluasi tanpa kebocoran data, lalu dibandingkan dengan paper rujukan.

- **Dataset:** Yeh, I. (2009). *Default of Credit Card Clients* [Dataset]. UCI Machine Learning Repository. https://doi.org/10.24432/C55S3H (CC BY 4.0)
- **Paper rujukan:** Yeh, I-C., & Lien, C-h. (2009). The comparisons of data mining techniques for the predictive accuracy of probability of default of credit card clients. *Expert Systems with Applications*, 36(2), 2473–2480. https://doi.org/10.1016/j.eswa.2007.12.020

## Ringkasan hasil (data uji, 6.000 nasabah, dievaluasi satu kali)

| Model | Ambang | F1 [CI 95%] | Precision | Recall | Error rate @0,5 |
|---|---|---|---|---|---|
| *Dummy* (mayoritas) | – | 0,000 | 0,000 | 0,000 | 0,221 |
| Aturan `PAY_1 ≥ 1` | – | 0,498 [0,474–0,522] | 0,498 | 0,497 | 0,222 |
| Aturan `PAY_1 ≥ 2` | – | 0,447 [0,419–0,476] | 0,690 | 0,331 | 0,181 |
| *Decision Tree* | 0,29 | 0,520 [0,497–0,542] | 0,521 | 0,518 | 0,184 |
| Naive Bayes | 0,22 | 0,491 [0,469–0,512] | 0,430 | 0,572 | 0,227 |
| **kNN (model utama)** | 0,26 | **0,524 [0,501–0,547]** | 0,502 | 0,549 | 0,193 |
| *Logistic Regression* | 0,26 | 0,516 [0,494–0,538] | 0,479 | 0,560 | 0,195 |

- kNN, *Decision Tree*, dan *Logistic Regression* **setara**, dan ketiganya **nyata tetapi tipis** mengalahkan aturan `PAY_1 ≥ 1` (+0,018 sampai +0,026 F1; *bootstrap* berpasangan, juga setelah koreksi Bonferroni).
- Model lebih murah daripada aturan bila biaya *false negative* ≥ 3× biaya *false positive* (5–39% lebih murah).
- Replikasi *Sorting Smoothing Method* paper: kNN memberi probabilitas paling tepat (B = 0,992, R² = 0,950). Naive Bayes memberi probabilitas buruk, sama seperti di paper.
- Keterbatasan: 33% nasabah gagal bayar tidak punya tanda telat bayar sama sekali, sehingga tidak tertangkap model mana pun.

## Status pengerjaan

| Fase | Isi | Status |
|---|---|---|
| A | Perumusan masalah, kartu data, EDA, penguncian data uji (`notebooks/01_eda.ipynb`) | Selesai |
| B | *Pipeline*, *dummy* + aturan + 4 model, *tuning* CV, pemilihan ambang (`notebooks/02_model.ipynb` bagian 0–11) | Selesai |
| C | Evaluasi sekali di data uji, CI *bootstrap*, uji berpasangan, analisis biaya (`notebooks/02_model.ipynb` bagian 12–17) | Selesai |
| D | Analisis kesalahan, keadilan, SSM, perbandingan dengan paper (`notebooks/03_analisis.ipynb`) | Selesai |
| E | Laporan PDF dan slide (kerangka di `laporan/`) | Kerangka selesai; teks pembahasan ditulis anggota |

## Struktur repositori

```
README.md                  ringkasan hasil, cara menjalankan, pembagian kerja
requirements.txt           versi paket
cek_semua.sh               jalankan ulang ketiga notebook + periksa hasilnya
AI-USAGE.md                catatan penggunaan alat bantu AI
data/README.md             cara unduh data, lisensi, kamus kolom
data/split_uji.csv         indeks (ID) data uji, DIKUNCI
data/split_uji_hash.json   hash data uji, tanggal kunci, tanggal evaluasi pertama, hash keputusan model
notebooks/01_eda.ipynb     Fase A
notebooks/02_model.ipynb   Fase B (data latih saja) + Fase C (data uji)
notebooks/03_analisis.ipynb  Fase D
src/utils_data.py          fungsi bersama: muat data, hash, baca pembagian latih/uji
src/utils_model.py         fungsi bersama: pipeline praproses, kandidat model + grid, aturan PAY_1
hasil/                     grafik dan tabel (eda_* = Notebook 01, b_* dan c_* = Notebook 02, d_* = Notebook 03)
laporan/                   kerangka laporan dan slide; laporan PDF final
```

## Cara menjalankan

**Lokal (Linux/Mac)**
```bash
pip install -r requirements.txt
bash cek_semua.sh          # menjalankan ketiga notebook dari awal (sekitar 2-3 menit) dan memeriksa hasilnya
```
Atau buka tiap notebook di Jupyter secara berurutan (01, 02, 03) lalu pilih *Restart and Run All*.

**Google Colab**
```python
!git clone https://github.com/USERNAME/uts-ml-gagal-bayar-kartu-kredit.git && %cd <NAMA-REPO>
!pip install -q -r requirements.txt
```
Lalu buka `notebooks/01_eda.ipynb`, `02_model.ipynb`, dan `03_analisis.ipynb` secara berurutan dan jalankan semua sel (*Restart and Run All*).

Data besar **tidak** di-*commit*. Saat notebook dijalankan, `src/utils_data.py` mengunduh data dari UCI ke `data/`
(atau pakai berkas yang sudah ada) dan memeriksa *checksum*-nya. Rincian ada di `data/README.md`.

## Aturan protokol yang dipegang

1. Data uji (20%) dikunci di Notebook 01, **sebelum** eksplorasi yang menyentuh target. Indeks dan hash-nya ada di `data/`.
2. Semua praproses berada di dalam *pipeline* dan hanya di-*fit* pada data latih.
3. *Tuning* dan pemilihan ambang hanya di dalam *cross-validation* pada data latih.
4. Sebelum data uji dibuka, hiperparameter, ambang, dan model utama dibekukan; hash-nya dicatat di `data/split_uji_hash.json` dan diperiksa setiap notebook dijalankan ulang.
5. Data uji dievaluasi **satu kali** (tanggalnya tercatat). Notebook 03 hanya menganalisis prediksi yang sudah dibekukan.
6. Satu `SEED = 42` untuk semua proses acak.

## Pembagian kerja

| Nama | NIM | Bagian yang dikerjakan |
|---|---|---|
| Muhammad Dimas Putra Sudrajat | 251552010031 | Menjalankan dan mengunggah proyek ke GitHub (notebook 01–03 dibuat dengan bantuan AI, lihat AI-USAGE.md); menulis ulang seluruh Temuan Notebook 01, 02, dan 03; mengisi tanggal unduh, AI-USAGE.md, dan pembagian kerja; laporan bab 3–4 dan abstrak |
| Muhammad Fajrul Falah | 251552010016 | Memverifikasi bahwa semua notebook dapat dijalankan ulang di komputer lain (cek_semua.sh); laporan bab 1, 2, 5, 6 dan abstrak; memeriksa referensi. |
