#!/usr/bin/env bash
# Menjalankan ulang ketiga notebook dari awal (setara "Restart and Run All") lalu memeriksa hasilnya.
# Pakai: bash cek_semua.sh      (dari folder utama proyek)
set -e
cd "$(dirname "$0")"

for nb in notebooks/01_eda.ipynb notebooks/02_model.ipynb notebooks/03_analisis.ipynb; do
  echo ">> Menjalankan $nb ..."
  python3 -m jupyter nbconvert --to notebook --execute --inplace --ExecutePreprocessor.timeout=1200 "$nb" > /dev/null 2>&1 \
    || { echo "GAGAL: $nb error. Buka notebook-nya di Jupyter untuk melihat sel yang error."; exit 1; }
done

python3 - <<'EOF'
import json, sys
def teks(path):
    nb = json.load(open(path, encoding="utf-8"))
    return "".join("".join(o.get("text", "")) for c in nb["cells"] if c["cell_type"] == "code" for o in c.get("outputs", []))
cek = {
    "notebooks/01_eda.ipynb": ["Semua pengecekan lolos.", "Pembagian identik dengan yang sudah dikunci"],
    "notebooks/02_model.ipynb": ["Semua pengecekan Fase B lolos", "Keputusan identik dengan saat data uji pertama kali dibuka",
                                 "Semua pengecekan Fase C lolos."],
    "notebooks/03_analisis.ipynb": ["Semua pengecekan lolos."],
}
gagal = False
for path, kalimat in cek.items():
    isi = teks(path)
    for k in kalimat:
        ok = k in isi
        gagal |= not ok
        print(("  OK    " if ok else "  GAGAL ") + f"{path}: '{k}'")
tabel = open("hasil/c_tabel_uji.csv", encoding="utf-8").read().splitlines()
print("\nRingkasan data uji (hasil/c_tabel_uji.csv, kolom: Model, Ambang, F1, ...):")
for baris in tabel:
    print("  " + ",".join(baris.split(",")[:3]))
sys.exit(1 if gagal else 0)
EOF
echo
echo "SEMUA NOTEBOOK LOLOS. Siap di-commit dan di-push."
