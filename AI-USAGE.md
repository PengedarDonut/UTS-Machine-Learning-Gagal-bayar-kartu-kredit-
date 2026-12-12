# Catatan Penggunaan Alat Bantu AI

Aturan dosen: AI boleh digunakan, tetapi harus dicatat di sini (alat apa, untuk bagian mana, dan apa yang diperiksa atau diubah).
Setiap anggota harus bisa menjelaskan baris kode mana pun, dan teks pembahasan laporan ditulis sendiri.

| Tanggal | Alat | Dipakai untuk | Yang saya periksa / ubah sendiri |
|---|---|---|---|
| 2026-11-21 s.d. 30 | Claude (Anthropic) | Membaca dan merangkum brief tugas; menyusun rencana pengerjaan | Saya membaca ulang rangkuman brief dan mencocokkannya dengan slide tugas dari dosen |
| 2026-11-30 | Claude (Anthropic) | Mencari dan memverifikasi paper rujukan (Yeh & Lien, 2009) dan halaman dataset UCI | Saya membuka sendiri halaman UCI dan PDF paper untuk mencocokkan judul, DOI, dan jumlah data |
| 2026-12-01 | Claude (Anthropic) | Draf kode `src/utils_data.py` dan `notebooks/01_eda.ipynb` (muat data, kartu data, penguncian data uji, EDA, grafik) | Saya menjalankan ulang notebook, mengisi tanggal unduh, dan menulis ulang bagian Temuan Notebook 01 dengan kata-kata sendiri |
| 2026-12-10 | Claude (Anthropic) | Draf kode `src/utils_model.py` dan `notebooks/02_model.ipynb` (pipeline praproses, tuning GridSearchCV, pemilihan ambang, grafik, uji hipotesis) dan draf teks "Temuan" | Saya menjalankan ulang notebook dengan cek_semua.sh dan menulis ulang bagian Temuan Notebook 02 (bagian 4–10) dengan kata-kata sendiri |
| 2026-12-11 | Claude (Anthropic) | Draf kode Fase C (Notebook 02 bagian 12–17: evaluasi data uji, bootstrap, McNemar, biaya) dan Fase D (`notebooks/03_analisis.ipynb`: analisis kesalahan, keadilan, SSM, perbandingan paper), draf teks "Temuan", `cek_semua.sh`, kerangka laporan dan slide di `laporan/`. Angka paper (Tabel 1 dan hasil SSM) dicocokkan dengan PDF paper | Saya menjalankan ulang semua notebook dengan cek_semua.sh dan menulis ulang bagian Temuan Notebook 02 (bagian 13–16) dan Notebook 03 dengan kata-kata sendiri |

## Catatan
- Teks markdown di notebook (bagian "Temuan" dan "Keputusan") awalnya didraf dengan bantuan AI. Sebelum dikumpulkan, saya membaca dan
  menulis ulang dengan kata-kata sendiri, dan memastikan setiap angka yang dikutip sesuai dengan keluaran sel di atasnya.
- Teks pembahasan di laporan PDF ditulis sendiri.
