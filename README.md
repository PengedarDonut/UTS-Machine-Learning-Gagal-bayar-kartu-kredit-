# Prediksi Gagal Bayar Kartu Kredit

> **Proyek Ujian Tengah Semester (UTS) — Machine Learning**

Proyek ini membandingkan model *Decision Tree*, Naive Bayes, dan *k-Nearest Neighbors* (kNN) untuk memprediksi gagal bayar kartu kredit. *Logistic Regression*, model *dummy*, dan aturan sederhana berbasis `PAY_1` digunakan sebagai pembanding.

> **Ringkasan:** kNN memperoleh F1 tertinggi (0,524), tetapi hasilnya setara dengan *Decision Tree* dan *Logistic Regression*. Ketiga model tersebut hanya sedikit lebih baik daripada aturan `PAY_1 ≥ 1`.

## Dataset dan referensi

- **Dataset:** Yeh, I. (2009). *Default of Credit Card Clients* [Dataset]. UCI Machine Learning Repository. [DOI: 10.24432/C55S3H](https://doi.org/10.24432/C55S3H) (CC BY 4.0).
- **Paper rujukan:** Yeh, I-C., & Lien, C-h. (2009). “The comparisons of data mining techniques for the predictive accuracy of probability of default of credit card clients.” *Expert Systems with Applications*, 36(2), 2473–2480. [DOI: 10.1016/j.eswa.2007.12.020](https://doi.org/10.1016/j.eswa.2007.12.020).

## Hasil utama

Evaluasi dilakukan satu kali pada data uji yang terdiri dari 6.000 nasabah. CI adalah interval kepercayaan 95% untuk F1.

| Model | Ambang | F1 (CI 95%) | Precision | Recall | Error rate (ambang 0,5) |
|---|---:|---:|---:|---:|---:|
| *Dummy* (kelas mayoritas) | — | 0,000 | 0,000 | 0,000 | 0,221 |
| Aturan `PAY_1 ≥ 1` | — | 0,498 (0,474–0,522) | 0,498 | 0,497 | 0,222 |
| Aturan `PAY_1 ≥ 2` | — | 0,447 (0,419–0,476) | 0,690 | 0,331 | 0,181 |
| *Decision Tree* | 0,29 | 0,520 (0,497–0,542) | 0,521 | 0,518 | 0,184 |
| Naive Bayes | 0,22 | 0,491 (0,469–0,512) | 0,430 | 0,572 | 0,227 |
| **kNN (model utama)** | **0,26** | **0,524 (0,501–0,547)** | **0,502** | **0,549** | **0,193** |
| *Logistic Regression* | 0,26 | 0,516 (0,494–0,538) | 0,479 | 0,560 | 0,195 |

### Temuan singkat

- kNN, *Decision Tree*, dan *Logistic Regression* memiliki performa yang setara. Ketiganya mengungguli aturan `PAY_1 ≥ 1` secara statistik, tetapi selisih F1-nya tipis (+0,018 hingga +0,026; *paired bootstrap* dengan koreksi Bonferroni).
- Dibanding aturan tersebut, biaya model lebih rendah ketika biaya *false negative* setidaknya dua kali biaya *false positive*. Pada rasio 2×, kNN dan *Logistic Regression* sudah lebih murah daripada aturan `PAY_1 ≥ 1`; pada rasio 3–10×, model termurah menghemat sekitar 5–39% dibanding aturan tersebut.
- Dalam replikasi *Sorting Smoothing Method* (SSM) dari paper, kNN menghasilkan probabilitas paling akurat (B = 0,992; R² = 0,950). Naive Bayes menghasilkan probabilitas yang buruk, sejalan dengan temuan paper.
- **Keterbatasan:** 33% nasabah yang gagal bayar tidak menunjukkan tanda keterlambatan pembayaran. Karena itu, kasus-kasus tersebut tidak tertangkap oleh model mana pun.

## Tahapan proyek

| Fase | Pekerjaan | Status |
|---|---|---|
| A | Perumusan masalah, kartu data, EDA, dan penguncian data uji (`notebooks/01_eda.ipynb`) | Selesai |
| B | *Pipeline*, baseline, empat model, *tuning* CV, dan pemilihan ambang (`notebooks/02_model.ipynb`, bagian 0–11) | Selesai |
| C | Evaluasi data uji, CI *bootstrap*, uji berpasangan, dan analisis biaya (`notebooks/02_model.ipynb`, bagian 12–17) | Selesai |
| D | Analisis kesalahan, keadilan, SSM, dan perbandingan dengan paper (`notebooks/03_analisis.ipynb`) | Selesai |
| E | Naskah dengan format jurnal Komputa (`paper/`) | Kerangka selesai; pembahasan ditulis anggota |

## Struktur repositori

```text
README.md                   Ringkasan proyek dan panduan menjalankan
requirements.txt            Versi paket yang digunakan
cek_semua.sh                Menjalankan ulang ketiga notebook dan memeriksa hasil
AI-USAGE.md                 Catatan penggunaan alat bantu AI
data/README.md              Panduan unduh data, lisensi, dan kamus kolom
data/split_uji.csv           Indeks (ID) data uji yang dikunci
data/split_uji_hash.json     Hash data uji, tanggal, dan hash keputusan model
notebooks/01_eda.ipynb       Fase A: eksplorasi dan penguncian data uji
notebooks/02_model.ipynb     Fase B–C: pemodelan dan evaluasi
notebooks/03_analisis.ipynb  Fase D: analisis lanjutan
src/utils_data.py            Utilitas pemuatan data, hash, dan pembagian data
src/utils_model.py           Pipeline praproses, kandidat model, grid, dan aturan PAY_1
hasil/                       Grafik dan tabel hasil notebook
laporan/                     Kerangka laporan, slide, dan laporan PDF final
paper/                       Naskah format jurnal Komputa
```

## Menjalankan proyek

### Lokal (Linux/macOS)

```bash
pip install -r requirements.txt
bash cek_semua.sh
```

Skrip menjalankan ulang ketiga notebook dari awal dan memeriksa hasilnya (sekitar 2–3 menit). Alternatifnya, buka notebook di Jupyter dan jalankan berurutan: `01_eda.ipynb`, `02_model.ipynb`, lalu `03_analisis.ipynb` dengan **Restart and Run All**.

### Google Colab

Ganti `<URL-REPOSITORI>` dan `<NAMA-REPO>` sesuai repositori yang digunakan:

```python
!git clone <URL-REPOSITORI>
%cd <NAMA-REPO>
!pip install -q -r requirements.txt
```

Kemudian buka dan jalankan semua sel notebook secara berurutan: `notebooks/01_eda.ipynb`, `notebooks/02_model.ipynb`, dan `notebooks/03_analisis.ipynb`.

Data berukuran besar tidak disimpan di repositori. Saat notebook dijalankan, `src/utils_data.py` mengunduh data dari UCI ke direktori `data/` (atau menggunakan berkas yang sudah tersedia) dan memeriksa *checksum*. Petunjuk lengkap tersedia di `data/README.md`.

## Protokol evaluasi

1. Data uji (20%) dikunci di Notebook 01 sebelum eksplorasi yang menggunakan target. Indeks dan hash tersimpan di `data/`.
2. Seluruh praproses berada di dalam *pipeline* dan hanya di-*fit* pada data latih.
3. *Tuning* dan pemilihan ambang dilakukan melalui *cross-validation* pada data latih saja.
4. Sebelum evaluasi, hiperparameter, ambang, dan model utama dibekukan. Hash keputusan dicatat di `data/split_uji_hash.json` dan diperiksa setiap notebook dijalankan ulang.
5. Data uji dievaluasi satu kali. Tanggal evaluasi dicatat; Notebook 03 hanya menganalisis prediksi yang telah dibekukan.
6. Semua proses acak menggunakan `SEED = 42`.

## Pembagian kerja

| Nama | NIM | Kontribusi |
|---|---|---|
| Muhammad Dimas Putra Sudrajat | 251552010031 | Menjalankan dan mengunggah proyek ke GitHub; menulis ulang temuan Notebook 01–03; mengisi tanggal unduh, `AI-USAGE.md`, dan pembagian kerja; menyusun laporan bab 3–4 dan abstrak. Notebook dibuat dengan bantuan AI (lihat `AI-USAGE.md`). |
| Muhammad Fajrul Falah | 251552010016 | Memverifikasi notebook dapat dijalankan ulang di komputer lain (`cek_semua.sh`); menyusun laporan bab 1, 2, 5, 6, dan abstrak; memeriksa referensi. |


