"""Fungsi bantu model bersama (dipakai 02_model dan 03_analisis).

Isinya:
  - daftar kolom (feature) per jenis,
  - transformer kecil: rekode EDUCATION dan log bertanda untuk kolom uang,
  - buat_pipeline(): praproses + model dalam SATU Pipeline,
  - AturanPAY1: aturan tulisan tangan "PAY_1 >= ambang" yang dibungkus seperti model sklearn,
    supaya bisa dievaluasi dengan protokol yang sama persis.

Kenapa semua praproses ada di dalam Pipeline: saat cross-validation, Pipeline di-fit ulang
pada lipatan latih saja, jadi median (imputer) dan rata-rata/simpangan baku (scaler) tidak
pernah dihitung dari lipatan validasi atau data uji (mencegah kebocoran data).
"""
import numpy as np
from sklearn.base import BaseEstimator, ClassifierMixin, TransformerMixin
from sklearn.compose import ColumnTransformer
from sklearn.impute import SimpleImputer
from sklearn.pipeline import Pipeline
from sklearn.preprocessing import FunctionTransformer, OneHotEncoder, StandardScaler

# ---------------------------------------------------------------- daftar kolom
KOLOM_KATEGORI = ["SEX", "EDUCATION", "MARRIAGE"]               # kode tanpa urutan -> one-hot
KOLOM_PAY = [f"PAY_{i}" for i in range(1, 7)]                    # status bayar, ordinal -> tetap angka
KOLOM_UANG = (["LIMIT_BAL"]
              + [f"BILL_AMT{i}" for i in range(1, 7)]
              + [f"PAY_AMT{i}" for i in range(1, 7)])            # nominal NT$, sangat miring
KOLOM_LAIN = ["AGE"] + KOLOM_PAY                                 # angka biasa
FITUR = KOLOM_KATEGORI + KOLOM_LAIN + KOLOM_UANG                 # 23 feature, sama dengan paper
TARGET = "default"


# ---------------------------------------------------------------- transformer kecil
class RekodeEducation(TransformerMixin, BaseEstimator):
    """EDUCATION 0, 5, 6 (tidak terdokumentasi) -> 4 ("lainnya"). Keputusan Notebook 01 bagian 5.2.

    Aturannya tetap (tidak dihitung dari data), jadi aman dari kebocoran.
    MARRIAGE 0 sengaja TIDAK digabung (lihat Notebook 01 bagian 5.4).
    """

    def fit(self, X, y=None):
        self.feature_names_in_ = np.asarray(X.columns, dtype=object)   # dicatat untuk nama kolom keluaran
        return self

    def transform(self, X):
        X = X.copy()
        X["EDUCATION"] = X["EDUCATION"].replace({0: 4, 5: 4, 6: 4})
        return X

    def get_feature_names_out(self, input_features=None):
        return self.feature_names_in_


class LogBertanda(TransformerMixin, BaseEstimator):
    """Bila aktif: x -> tanda(x) * log(1 + |x|). Bila tidak aktif: data dilewatkan apa adanya.

    Dipakai untuk kolom uang yang sangat miring. Versi "bertanda" dipakai karena BILL_AMT bisa negatif
    (log biasa tidak bisa untuk angka negatif). Aktif/tidaknya dipilih lewat cross-validation.
    """

    def __init__(self, aktif=False):
        self.aktif = aktif

    def fit(self, X, y=None):
        self.n_features_in_ = np.asarray(X).shape[1]   # penanda "sudah di-fit" (tidak ada yang dipelajari)
        return self

    def transform(self, X):
        X = np.asarray(X, dtype=float)
        return np.sign(X) * np.log1p(np.abs(X)) if self.aktif else X

    def get_feature_names_out(self, input_features=None):
        if input_features is None:                     # nama kolom tidak diberikan -> x0, x1, ...
            input_features = [f"x{i}" for i in range(self.n_features_in_)]
        return np.asarray(input_features, dtype=object)


# ---------------------------------------------------------------- pipeline
def buat_praproses(scaling):
    """Bagian praproses. scaling=True untuk model berbasis jarak/bobot (kNN, Logistic Regression)."""
    def penskala():
        # tanpa scaling: FunctionTransformer() = melewatkan data apa adanya
        return StandardScaler() if scaling else FunctionTransformer(feature_names_out="one-to-one")

    kategori = Pipeline([
        ("isi_kosong", SimpleImputer(strategy="most_frequent")),     # pengaman; data ini tidak punya nilai hilang
        ("onehot", OneHotEncoder(handle_unknown="ignore", sparse_output=False)),
    ])
    lain = Pipeline([
        ("isi_kosong", SimpleImputer(strategy="median")),
        ("skala", penskala()),
    ])
    uang = Pipeline([
        ("isi_kosong", SimpleImputer(strategy="median")),
        ("log", LogBertanda(aktif=False)),                             # dituning: aktif True/False
        ("skala", penskala()),
    ])
    kolom = ColumnTransformer([
        ("kategori", kategori, KOLOM_KATEGORI),
        ("lain", lain, KOLOM_LAIN),
        ("uang", uang, KOLOM_UANG),
    ], verbose_feature_names_out=False)
    return Pipeline([("rekode", RekodeEducation()), ("kolom", kolom)])


def buat_pipeline(model, scaling):
    """Praproses + model dalam satu Pipeline. Nama langkah model selalu 'model'."""
    return Pipeline([("praproses", buat_praproses(scaling)), ("model", model)])


# ---------------------------------------------------------------- aturan tulisan tangan
class AturanPAY1(ClassifierMixin, BaseEstimator):
    """Aturan tanpa belajar: prediksi 'gagal bayar' bila PAY_1 >= ambang.

    fit() tidak mempelajari apa pun; dibungkus begini hanya supaya bisa masuk cross_validate
    dengan lipatan dan metric yang sama dengan model ML.
    """

    def __init__(self, ambang=2):
        self.ambang = ambang

    def fit(self, X, y=None):
        self.classes_ = np.array([0, 1])
        return self

    def predict(self, X):
        return (X["PAY_1"].to_numpy() >= self.ambang).astype(int)

    def predict_proba(self, X):
        p = self.predict(X).astype(float)        # "probabilitas" hanya 0 atau 1
        return np.column_stack([1 - p, p])


# ---------------------------------------------------------------- kandidat model + ruang pencarian
def daftar_kandidat(seed):
    """Empat model ML yang dibandingkan, masing-masing: (pipeline, grid hiperparameter).

    - scaling hanya untuk kNN dan Logistic Regression (berbasis jarak / bobot).
      Decision Tree dan Gaussian NB tidak terpengaruh skala.
    - log bertanda kolom uang dicoba (True/False) untuk NB, kNN, LR. Decision Tree tidak, karena
      pohon hanya melihat URUTAN nilai, dan log tidak mengubah urutan.
    """
    from sklearn.linear_model import LogisticRegression
    from sklearn.naive_bayes import GaussianNB
    from sklearn.neighbors import KNeighborsClassifier
    from sklearn.tree import DecisionTreeClassifier

    log = "praproses__kolom__uang__log__aktif"
    return {
        "Decision Tree": (
            buat_pipeline(DecisionTreeClassifier(random_state=seed), scaling=False),
            {"model__max_depth": [3, 5, 8, 10, None],
             "model__min_samples_leaf": [1, 50, 100, 200, 400, 800]},
        ),
        "Naive Bayes": (
            buat_pipeline(GaussianNB(), scaling=False),
            {log: [False, True],
             "model__var_smoothing": [1e-9, 1e-6, 1e-3, 1e-2, 1e-1]},
        ),
        "kNN": (
            buat_pipeline(KNeighborsClassifier(), scaling=True),
            {log: [False, True],
             "model__n_neighbors": [5, 21, 51, 101, 151, 201],
             "model__weights": ["uniform", "distance"]},
        ),
        "Logistic Regression": (
            buat_pipeline(LogisticRegression(max_iter=2000), scaling=True),
            {log: [False, True],
             "model__C": [0.01, 0.1, 1, 10]},
        ),
    }
