# Kerangka Laporan UTS — Prediksi Gagal Bayar Kartu Kredit

> **Cara pakai:** salin kerangka ini ke Word/Google Docs, lalu ekspor ke PDF dan simpan sebagai `laporan/laporan-uts.pdf`.
> Bagian bertanda **[TULIS SENDIRI]** adalah pembahasan yang menurut aturan dosen **wajib ditulis dengan kata-katamu sendiri**. Di bawahnya ada poin dan angka yang bisa dipakai sebagai bahan.
> Bagian lain (metodologi, tabel hasil) berisi fakta dari notebook. Tetap baca ulang dan sesuaikan gayanya.
> Semua angka berasal dari keluaran notebook. Kalau notebook dijalankan ulang dan angkanya bergeser, ikuti angka notebook.
> Sitasi memakai format IEEE: nomor dalam kurung siku, sesuai daftar referensi di akhir.

---

## Judul
**Perbandingan Decision Tree, Naive Bayes, dan k-Nearest Neighbor untuk Prediksi Gagal Bayar Kartu Kredit dengan Protokol Evaluasi Tanpa Kebocoran Data**

Nama anggota / NIM: **Muhammad Dimas Putra Sudrajat (251552010031) dan Muhammad Fajrul Falah (251552010016)**

## Abstrak (150–200 kata) — [TULIS SENDIRI, paling akhir]
Bahan: masalah (prediksi gagal bayar, kelas tidak seimbang 22%); data (UCI, 30.000 nasabah, 23 *feature*) [2]; metode (DT, NB, kNN, LR; *pipeline*; *stratified* 5-fold CV; ambang F1); hasil utama (kNN F1 0,524 di data uji; setara DT/LR; unggul tipis +0,026 atas aturan `PAY_1 ≥ 1`, nyata secara statistik); temuan tambahan (kNN probabilitas paling tepat; replikasi SSM [1]); keterbatasan (33% gagal bayar tanpa tanda).

---

## 1. Pendahuluan

### 1.1 Latar belakang — [TULIS SENDIRI]
Poin:
- Gagal bayar kartu kredit merugikan bank (pokok kredit hilang). Paper rujukan [1] dibuat dengan latar krisis utang kartu kredit di Taiwan tahun 2005.
- Bank perlu memprediksi nasabah berisiko **sebelum** gagal bayar terjadi.
- Ada aturan sederhana ("telat ≥ 2 bulan = berisiko"). Pertanyaannya: apakah *machine learning* benar-benar lebih baik?

### 1.2 Rumusan masalah (format T-P-E [4])
| | Isi |
|---|---|
| **T** | Memprediksi apakah pemegang kartu kredit gagal bayar pada bulan berikutnya (Oktober 2005) |
| **E** | 24.000 data nasabah berlabel (80% data), 23 *feature*: batas kredit, demografi, status bayar, tagihan, dan pembayaran 6 bulan |
| **P** | F1 kelas gagal bayar (utama), *precision*, *recall*, PR-AUC; *error rate* untuk perbandingan dengan paper |

### 1.3 Tujuan
1. Mereplikasi perbandingan metode klasifikasi dari Yeh & Lien [1] pada dataset yang sama.
2. Membandingkan model ML dengan *dummy* dan aturan tulisan tangan dengan protokol yang sama.
3. Menganalisis kesalahan, keadilan antar-kelompok, dan ketepatan probabilitas model.

---

## 2. Tinjauan Pustaka
**Paper rujukan [1].** Yeh & Lien (2009) membandingkan 6 metode (kNN, *logistic regression*, *discriminant analysis*, Naive Bayes, *neural network*, *classification tree*) pada 25.000 nasabah bank di Taiwan. Mereka mengusulkan *Sorting Smoothing Method* (SSM) untuk menaksir peluang gagal bayar yang "sebenarnya". Hasilnya: *error rate* validasi 0,16–0,26 (kNN terendah, 0,16), dan *neural network* memberi probabilitas paling tepat (R² = 0,965).

**Dataset [2].** *Default of Credit Card Clients*, UCI Machine Learning Repository, lisensi CC BY 4.0, 30.000 baris.

**[TULIS SENDIRI, opsional]** 1 paragraf tentang mengapa *accuracy* menyesatkan pada kelas tidak seimbang dan mengapa PR-AUC lebih informatif [7].

---

## 3. Metodologi

### 3.1 Data dan pembagian
- 30.000 nasabah, 23 *feature*, target `default` (22,12% gagal bayar), tanpa nilai hilang.
- **Data uji 20% (6.000 baris) dikunci sebelum eksplorasi**, *stratified*, `seed` 42. ID dan hash-nya disimpan, lalu diverifikasi di setiap notebook.
- Gambar: `hasil/eda_01_target.png` (ketidakseimbangan kelas), `hasil/eda_02_pay1.png` (laju gagal bayar per `PAY_1`).

### 3.2 Praproses (di dalam *pipeline*, di-*fit* hanya pada data latih)
| Kolom | Langkah |
|---|---|
| `EDUCATION` | Kode 0/5/6 digabung ke 4 ("lainnya") |
| `SEX`, `EDUCATION`, `MARRIAGE` | *One-hot encoding* (`MARRIAGE` 0 tetap kategori sendiri) |
| `AGE`, `PAY_1..6` | Numerik; *scaling* hanya untuk kNN dan LR |
| Kolom uang (13 kolom) | Log bertanda (dipilih lewat CV); *scaling* hanya untuk kNN dan LR |
| Semua | Imputer median/modus sebagai pengaman |

### 3.3 Model dan *tuning*
- Pembanding: *dummy* mayoritas, aturan `PAY_1 ≥ 1`, aturan `PAY_1 ≥ 2`.
- Model: *Decision Tree*, Gaussian Naive Bayes, kNN, *Logistic Regression* (pembanding paper) [3].
- *Tuning*: `GridSearchCV`, *stratified* 5-fold pada data latih, dinilai dengan PR-AUC (72 kombinasi).
- Ambang keputusan: nilai 0,05–0,95 dengan F1 tertinggi pada prediksi *out-of-fold*.
- Model utama dipilih **sebelum** data uji dibuka (F1 CV tertinggi = kNN).

| Model | Hiperparameter terpilih | Ambang |
|---|---|---|
| *Decision Tree* | `max_depth` tanpa batas, `min_samples_leaf` = 200 | 0,29 |
| Naive Bayes | log uang, `var_smoothing` = 0,001 | 0,22 |
| kNN | log uang, *k* = 101, bobot jarak | 0,26 |
| *Logistic Regression* | log uang, `C` = 10 | 0,26 |

### 3.4 Evaluasi
- Data uji dievaluasi **satu kali**, dengan tanggal dan hash keputusan tercatat.
- CI 95% F1 dengan *bootstrap* 1.000 kali [6]; uji berpasangan *bootstrap* selisih F1 dan McNemar eksak [5], dengan koreksi Bonferroni (7 perbandingan).
- Analisis biaya dengan rasio biaya FN/FP = *r* ∈ {1, 2, 3, 5, 10}.
- SSM (*n* = 50) seperti di paper [1], ditambah Brier score.

---

## 4. Hasil

### 4.1 Cross-validation (data latih) — `hasil/b_tabel_cv.csv`, `hasil/b_02_perbandingan_f1.png`
| Model | F1 | PR-AUC |
|---|---|---|
| Aturan `PAY_1 ≥ 1` | 0,513 | 0,369 |
| *Decision Tree* | 0,535 | 0,531 |
| Naive Bayes | 0,498 | 0,489 |
| kNN | 0,537 | 0,522 |
| *Logistic Regression* | 0,527 | 0,508 |

### 4.2 Data uji — `hasil/c_tabel_uji.csv`, `hasil/c_02_ci_f1.png`
| Model | F1 [CI 95%] | Precision | Recall | Error rate @0,5 |
|---|---|---|---|---|
| *Dummy* | 0,000 | 0,000 | 0,000 | 0,221 |
| Aturan `PAY_1 ≥ 1` | 0,498 [0,474–0,522] | 0,498 | 0,497 | 0,222 |
| Aturan `PAY_1 ≥ 2` | 0,447 [0,419–0,476] | 0,690 | 0,331 | 0,181 |
| *Decision Tree* | 0,520 [0,497–0,542] | 0,521 | 0,518 | 0,184 |
| Naive Bayes | 0,491 [0,469–0,512] | 0,430 | 0,572 | 0,227 |
| **kNN (utama)** | **0,524 [0,501–0,547]** | 0,502 | 0,549 | 0,193 |
| *Logistic Regression* | 0,516 [0,494–0,538] | 0,479 | 0,560 | 0,195 |

### 4.3 Uji berpasangan — `hasil/c_uji_berpasangan.csv`
| Perbandingan | Selisih F1 [CI 95%] | Nyata? |
|---|---|---|
| kNN − aturan `PAY_1 ≥ 1` | +0,026 [+0,011, +0,044] | Ya (juga setelah Bonferroni) |
| DT − aturan | +0,022 [+0,007, +0,038] | Ya |
| LR − aturan | +0,018 [+0,005, +0,032] | Ya |
| NB − aturan | −0,007 [−0,027, +0,014] | Tidak |
| kNN − DT | +0,004 [−0,010, +0,019] | Tidak (seri) |
| kNN − LR | +0,008 [−0,007, +0,024] | Tidak (seri) |

### 4.4 Biaya — `hasil/c_biaya.csv`, `hasil/c_03_biaya.png`
Pada *r* = 1 aturan `PAY_1 ≥ 2` paling murah. Mulai *r* = 2, kNN dan *Logistic Regression* lebih murah daripada aturan `PAY_1 ≥ 1`. Pada *r* = 3, 5, dan 10, model termurah menghemat sekitar 5%, 13%, dan 39% dibanding aturan tersebut.

### 4.5 Analisis kesalahan, keadilan, SSM — `hasil/d_*.png`, `hasil/d_*.csv`
- 441 dari 1.327 gagal bayar (33,2%) lolos dari semua model; 100% di antaranya tidak telat bayar di bulan terakhir.
- FPR nasabah ≤ 25 tahun 0,201 vs 0,139 (usia 26–35). Jenis kelamin setara (*recall* 0,549 vs 0,548).
- SSM: kNN B = 0,992, R² = 0,950; Naive Bayes B = 0,423 (paper: 0,502).

### 4.6 Perbandingan dengan paper — `hasil/d_banding_paper.csv`
| Metode | *Error rate* paper [1] | *Error rate* kami |
|---|---|---|
| kNN | 0,16 | 0,193 |
| *Logistic regression* | 0,18 | 0,195 |
| Naive Bayes | 0,21 | 0,227 |
| *Classification tree* | 0,17 | 0,184 |

---

## 5. Pembahasan — [TULIS SENDIRI, bagian paling penting untuk nilai]
Jawab pertanyaan-pertanyaan ini dengan kata-katamu sendiri, memakai angka di bagian 4:
1. **Apakah ML layak dipakai dibanding aturan satu baris?** (Unggul nyata tetapi tipis; bergantung *r*; keunggulan dari nasabah `PAY_1` ≤ 0 dan `PAY_1` = 1 — lihat Notebook 03 bagian 1.)
2. **Mengapa *accuracy*/*error rate* menyesatkan di kasus ini?** (*Error rate* DT = aturan `PAY_1 ≥ 2`, padahal *recall* 0,52 vs 0,33; McNemar kNN vs aturan *p* = 0,72, padahal F1 berbeda nyata.)
3. **Mengapa Naive Bayes paling lemah?** (Asumsi independensi dilanggar — tagihan berkorelasi 0,80–0,95; distribusi miring; probabilitas terlalu ekstrem, B = 0,42.)
4. ***Inductive bias*:** mengapa *scaling* penting untuk kNN tetapi tidak untuk pohon; mengapa log hanya membantu NB.
5. **Mengapa angka kami berbeda dari paper?** (Ukuran data, pembagian, tujuan *tuning* berbeda.)
6. **Etika:** perbedaan FPR pada nasabah muda; apakah atribut sensitif layak dipakai; masalah *proxy*.

## 6. Kesimpulan — [TULIS SENDIRI]
Bahan: Notebook 03 bagian 5 (sudah ada draf poin kesimpulan, keterbatasan, saran UAS).

---

## Referensi (IEEE)
[1] I.-C. Yeh and C.-H. Lien, "The comparisons of data mining techniques for the predictive accuracy of probability of default of credit card clients," *Expert Systems with Applications*, vol. 36, no. 2, pp. 2473–2480, 2009, doi: 10.1016/j.eswa.2007.12.020.

[2] I.-C. Yeh, "Default of Credit Card Clients," UCI Machine Learning Repository, 2009. [Online]. Available: https://doi.org/10.24432/C55S3H

[3] F. Pedregosa *et al.*, "Scikit-learn: Machine learning in Python," *Journal of Machine Learning Research*, vol. 12, pp. 2825–2830, 2011.

[4] T. M. Mitchell, *Machine Learning*. New York, NY, USA: McGraw-Hill, 1997.

[5] Q. McNemar, "Note on the sampling error of the difference between correlated proportions or percentages," *Psychometrika*, vol. 12, no. 2, pp. 153–157, 1947.

[6] B. Efron and R. J. Tibshirani, *An Introduction to the Bootstrap*. New York, NY, USA: Chapman & Hall, 1993.

[7] T. Saito and M. Rehmsmeier, "The precision-recall plot is more informative than the ROC plot when evaluating binary classifiers on imbalanced datasets," *PLoS ONE*, vol. 10, no. 3, Art. no. e0118432, 2015.

> Periksa sendiri setiap referensi (judul, tahun, halaman) sebelum dikumpulkan. Untuk UAS dibutuhkan 10–15 referensi; tujuh referensi ini bisa jadi awalnya.
