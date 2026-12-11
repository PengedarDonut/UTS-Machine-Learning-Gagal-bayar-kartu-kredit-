# Catatan Penggunaan Alat Bantu AI

Aturan dosen: AI boleh dipakai, tetapi harus dicatat di sini (alat apa, untuk bagian mana, dan apa yang diperiksa atau diubah).
Setiap anggota harus bisa menjelaskan baris kode mana pun, dan teks pembahasan laporan ditulis sendiri.

| Tanggal | Alat | Dipakai untuk | Yang saya periksa / ubah sendiri |
|---|---|---|---|
| 2026-11-21 s.d. 30 | Claude (Anthropic) | Membaca dan merangkum brief tugas; menyusun rencana pengerjaan | ISI |
| 2026-11-30 | Claude (Anthropic) | Mencari dan memverifikasi paper rujukan (Yeh & Lien, 2009) dan halaman dataset UCI | ISI: saya membuka sendiri halaman UCI dan paper untuk mencocokkan judul, DOI, dan angka |
| 2026-12-01 | Claude (Anthropic) | Draf kode `src/utils_data.py` dan `notebooks/01_eda.ipynb` (muat data, kartu data, penguncian test data, EDA, grafik) | ISI: sel mana yang saya jalankan ulang, angka mana yang saya cek, bagian mana yang saya tulis ulang dengan kata sendiri |
| 2026-12-10 | Claude (Anthropic) | Draf kode `src/utils_model.py` dan `notebooks/02_model.ipynb` (pipeline praproses, tuning GridSearchCV, pemilihan ambang, grafik, uji hipotesis) dan draf teks "Temuan" | ISI: hiperparameter/angka mana yang saya cek ulang, bagian mana yang saya tulis ulang dengan kata sendiri |
| 2026-12-11 | Claude (Anthropic) | Draf kode Fase C (Notebook 02 bagian 12–17: evaluasi data uji, bootstrap, McNemar, biaya) dan Fase D (`notebooks/03_analisis.ipynb`: analisis kesalahan, keadilan, SSM, perbandingan paper), draf teks "Temuan", `cek_semua.sh`, kerangka laporan dan slide di `laporan/`. Angka paper (Tabel 1 dan hasil SSM) dicocokkan dengan PDF paper | ISI: angka mana yang saya cek ulang terhadap paper/keluaran sel, bagian mana yang saya tulis ulang |

## Catatan
- Teks markdown di notebook (bagian "Temuan" dan "Keputusan") awalnya didraf dengan bantuan AI. Sebelum dikumpulkan, saya membaca dan
  menulis ulang dengan kata-kata sendiri, dan memastikan setiap angka yang dikutip sesuai dengan keluaran sel di atasnya.
- Teks pembahasan di laporan PDF ditulis sendiri.
