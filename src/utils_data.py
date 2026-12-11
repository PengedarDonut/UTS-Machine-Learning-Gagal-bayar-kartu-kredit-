"""Fungsi bantu bersama untuk semua notebook UTS (dipakai 01_eda, 02_model, 03_analisis).

Isinya sengaja sederhana: muat data, hitung hash, dan baca pembagian data latih/uji
yang sudah dikunci di Notebook 01.
"""
import hashlib
import io
import json
import urllib.request
import zipfile
from pathlib import Path

import pandas as pd

NAMA_BERKAS = "default_of_credit_card_clients.xls"
URL_UCI = "https://archive.ics.uci.edu/static/public/350/default+of+credit+card+clients.zip"
SHA256_BERKAS = "30c6be3abd8dcfd3e6096c828bad8c2f011238620f5369220bd60cfc82700933"
UKURAN_ASLI = (30000, 25)  # baris, kolom (termasuk ID dan target)


def sha256_berkas(path):
    """Hash SHA-256 sebuah berkas (dibaca per potongan supaya hemat memori)."""
    h = hashlib.sha256()
    with open(path, "rb") as f:
        for potongan in iter(lambda: f.read(1024 * 1024), b""):
            h.update(potongan)
    return h.hexdigest()


def hash_id(daftar_id):
    """Hash daftar ID (diurutkan dulu) -> dipakai untuk mengunci indeks test data."""
    teks = ",".join(str(i) for i in sorted(int(x) for x in daftar_id))
    return hashlib.sha256(teks.encode("utf-8")).hexdigest()


def unduh_data(root):
    """Unduh zip dari UCI lalu ekstrak berkas .xls ke folder data/."""
    tujuan = Path(root) / "data" / NAMA_BERKAS
    tujuan.parent.mkdir(parents=True, exist_ok=True)
    try:
        req = urllib.request.Request(URL_UCI, headers={"User-Agent": "Mozilla/5.0"})
        with urllib.request.urlopen(req, timeout=60) as resp:
            isi_zip = resp.read()
    except Exception as e:  # jaringan mati, diblokir, dsb.
        raise RuntimeError(
            f"Gagal mengunduh data dari UCI ({e}). Unduh manual dari "
            "https://archive.ics.uci.edu/dataset/350/default+of+credit+card+clients, "
            f"ekstrak, lalu simpan berkas .xls sebagai {tujuan}"
        )
    with zipfile.ZipFile(io.BytesIO(isi_zip)) as z:
        nama_xls = [n for n in z.namelist() if n.lower().endswith(".xls")][0]
        tujuan.write_bytes(z.read(nama_xls))
    return tujuan


def muat_data(root):
    """Muat dataset mentah. Mengembalikan (DataFrame, info_berkas).

    Perubahan nama kolom (tidak mengubah isi data):
      - 'default payment next month' -> 'default'
      - 'PAY_0' -> 'PAY_1' (di berkas UCI penamaannya melompat dari PAY_0 ke PAY_2;
        PAY_0 = status bayar September 2005 = X6 di paper Yeh & Lien).
    """
    path = Path(root) / "data" / NAMA_BERKAS
    if not path.exists():
        unduh_data(root)
    sha = sha256_berkas(path)
    if sha != SHA256_BERKAS:
        print("PERINGATAN: hash berkas berbeda dari yang dipakai saat pengembangan. "
              "Periksa apakah ini berkas yang benar.")
    df = pd.read_excel(path, header=1, engine="xlrd")  # baris ke-1 berisi label X1..X23, Y
    df = df.rename(columns={"default payment next month": "default", "PAY_0": "PAY_1"})
    assert df.shape == UKURAN_ASLI, f"Ukuran data tidak sesuai: {df.shape}"
    info = {"nama_berkas": NAMA_BERKAS, "ukuran_mb": round(path.stat().st_size / 1e6, 2), "sha256": sha}
    return df, info


def muat_split(df, root):
    """Baca indeks test data yang sudah dikunci, verifikasi hash, lalu kembalikan
    (df_latih, df_uji). Dipakai di Notebook 02 dan 03 supaya pembagiannya identik."""
    root = Path(root)
    ids_uji = pd.read_csv(root / "data" / "split_uji.csv")["ID"]
    catatan = json.loads((root / "data" / "split_uji_hash.json").read_text(encoding="utf-8"))
    assert hash_id(ids_uji) == catatan["sha256_id_uji"], "Hash split_uji.csv berubah! Test data tidak boleh diubah."
    assert len(ids_uji) == catatan["n_uji"]
    adalah_uji = df["ID"].isin(set(ids_uji))
    assert adalah_uji.sum() == len(ids_uji), "Ada ID uji yang tidak ada di dataset."
    return df[~adalah_uji].reset_index(drop=True), df[adalah_uji].reset_index(drop=True)
