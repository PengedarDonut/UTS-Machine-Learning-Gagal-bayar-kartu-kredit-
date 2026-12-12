# Data

## Sumber dan lisensi

- **Nama:** *Default of Credit Card Clients*
- **Sumber:** [UCI Machine Learning Repository](https://archive.ics.uci.edu/dataset/350/default+of+credit+card+clients)
- **DOI:** [10.24432/C55S3H](https://doi.org/10.24432/C55S3H)
- **Donor/pembuat:** I-Cheng Yeh (2016)
- **Lisensi:** CC BY 4.0 (boleh digunakan dan diadaptasi dengan mencantumkan sumber)
- **Tanggal unduh:** 2026-12-04

## Cara mendapatkan data

**Otomatis:** jalankan notebook apa pun. `src/utils_data.py` akan mengunduh ZIP dari UCI dan mengekstrak berkas `.xls`:

<https://archive.ics.uci.edu/static/public/350/default+of+credit+card+clients.zip>

**Manual (jika unduh otomatis gagal):** unduh dataset dari halaman UCI di atas, ekstrak, lalu simpan berkas `.xls` sebagai `data/default_of_credit_card_clients.xls`.

Berkas Kaggle *Default of Credit Card Clients Dataset* (`UCI_Credit_Card.csv`) memiliki bentuk berbeda sehingga tidak langsung kompatibel dengan kode proyek.

## Checksum dataset

SHA-256 berkas `.xls` yang digunakan saat pengembangan:

```text
30c6be3abd8dcfd3e6096c828bad8c2f011238620f5369220bd60cfc82700933
```

Berkas data tidak di-*commit* (lihat `.gitignore`). Ukurannya sekitar 5,5 MB.

## Berkas data yang di-*commit*

- `split_uji.csv` — kolom `ID` berisi 6.000 nasabah pada data uji (20%). **Jangan diubah.**
- `split_uji_hash.json` — hash SHA-256 daftar ID uji (diurutkan), jumlah data, *seed*, metode, tanggal penguncian, dan `tanggal_evaluasi_pertama` (diisi saat data uji pertama kali dievaluasi di Notebook 02).

## Kamus kolom

Nama kolom berikut digunakan setelah penamaan ulang di `src/utils_data.py`.

| Kolom | Keterangan |
|---|---|
| `ID` | ID nasabah; tidak digunakan sebagai *feature*. |
| `LIMIT_BAL` | Batas kredit (NT$), termasuk kredit keluarga/tambahan. |
| `SEX` | 1 = laki-laki; 2 = perempuan. |
| `EDUCATION` | 1 = pascasarjana; 2 = universitas; 3 = SMA; 4 = lainnya. Kode 0, 5, dan 6 juga ada dalam data, tetapi tidak dijelaskan di dokumentasi sumber. |
| `MARRIAGE` | 1 = menikah; 2 = lajang; 3 = lainnya. Kode 0 juga ada dalam data, tetapi tidak dijelaskan di dokumentasi sumber. |
| `AGE` | Usia (tahun). |
| `PAY_1`–`PAY_6` | Status pembayaran September–April 2005. −1 = tepat waktu; 1–9 = terlambat sejumlah bulan sesuai kode. Nilai 0 dan −2 juga ada dalam data, tetapi tidak dijelaskan di dokumentasi sumber. Nama kolom pertama pada berkas asli `PAY_0`; di proyek ini diubah menjadi `PAY_1`. |
| `BILL_AMT1`–`BILL_AMT6` | Jumlah tagihan September–April 2005 (NT$); nilainya dapat negatif. |
| `PAY_AMT1`–`PAY_AMT6` | Jumlah pembayaran September–April 2005 (NT$). |
| `default` | **Target.** 1 = gagal bayar bulan berikutnya (Oktober 2005); 0 = tidak gagal bayar. Nama asli: `default payment next month`. |
