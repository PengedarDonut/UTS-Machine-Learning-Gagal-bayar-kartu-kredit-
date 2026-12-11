**Data**  
**Sumber dan lisensi**  
- **Nama:** Default of Credit Card Clients  
- **Sumber:** UCI Machine Learning Repository — https://archive.ics.uci.edu/dataset/350/default+of+credit+card+clients  
- **DOI:** 10.24432/C55S3H  
- **Donor/pembuat:** I-Cheng Yeh (2016)  
- **Lisensi:** CC BY 4.0 (boleh dipakai dan diadaptasi dengan mencantumkan sumber)  
- **Tanggal unduh:** ISI (samakan dengan isian 4 December 2026 20∶32∶21   
**Cara mendapatkan data**  
Otomatis: jalankan notebook apa pun; src/utils_data.py mengunduh zip dari  
   
 https://archive.ics.uci.edu/static/public/350/default+of+credit+card+clients.zip lalu mengekstrak berkas .xls.  
Manual (bila unduh otomatis gagal): unduh dari halaman UCI di atas, ekstrak, lalu simpan berkas .xls sebagai  
   
 data/default_of_credit_card_clients.xls. (Kaggle: *Default of Credit Card Clients Dataset*, UCI_Credit_Card.csv, bentuknya berbeda  
   
 sehingga tidak langsung kompatibel dengan kode ini.)  
**Checksum** berkas .xls yang dipakai saat pengembangan (SHA-256):  
30c6be3abd8dcfd3e6096c828bad8c2f011238620f5369220bd60cfc82700933  
   
Berkas ini tidak di-*commit* (lihat .gitignore). Ukurannya sekitar 5,5 MB.  
**Berkas yang di-***commit*  
- split_uji.csv — kolom ID berisi 6.000 nasabah data uji (20%). **Jangan diubah.**  
- split_uji_hash.json — hash SHA-256 dari daftar ID uji (diurutkan), jumlah, *seed*, metode, tanggal penguncian, dan  
 tanggal_evaluasi_pertama (diisi saat test data pertama kali dievaluasi di Notebook 02).  
**Kamus kolom (setelah penamaan ulang di **utils_data.py **)**  
| | |  
|-|-|  
| **Kolom** | **Isi** |   
| ID | ID nasabah (tidak dipakai sebagai *feature*) |   
| LIMIT_BAL | Batas kredit (NT$), termasuk kredit keluarga/tambahan |   
| SEX | 1 = laki-laki, 2 = perempuan |   
| EDUCATION | 1 = pascasarjana, 2 = universitas, 3 = SMA, 4 = lainnya (kode 0, 5, 6 ada di data tetapi tidak terdokumentasi) |   
| MARRIAGE | 1 = menikah, 2 = lajang, 3 = lainnya (kode 0 ada di data tetapi tidak terdokumentasi) |   
| AGE | Usia (tahun) |   
| PAY_1 … PAY_6 | Status pembayaran September … April 2005. -1 = tepat waktu; 1…9 = telat n bulan. Nilai 0 dan -2 ada di data tetapi tidak dijelaskan di dokumentasi. (Di berkas asli kolom pertama bernama PAY_0; diganti PAY_1.) |   
| BILL_AMT1 … BILL_AMT6 | Tagihan September … April 2005 (NT$), bisa negatif |   
| PAY_AMT1 … PAY_AMT6 | Jumlah pembayaran September … April 2005 (NT$) |   
| default | **Target.** 1 = gagal bayar bulan berikutnya (Oktober 2005), 0 = tidak. (Nama asli: default payment next month) |   
   
