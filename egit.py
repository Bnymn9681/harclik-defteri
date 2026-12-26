"""Kategori tahmin modelini eğitir, ölçer ve diske kaydeder. Çalıştır: python egit.py"""

import csv

import joblib
from sklearn.dummy import DummyClassifier
from sklearn.feature_extraction.text import TfidfVectorizer
from sklearn.linear_model import LogisticRegression
from sklearn.metrics import accuracy_score, classification_report
from sklearn.model_selection import train_test_split
from sklearn.pipeline import make_pipeline

from app.config import KOK, MODEL_YOLU
from app.metin import sadelestir

VERI_YOLU = KOK / "veri" / "ornek_harcamalar.csv"


def veriyi_oku():
    with open(VERI_YOLU, encoding="utf-8", newline="") as dosya:
        satirlar = list(csv.DictReader(dosya))
    return [s["aciklama"] for s in satirlar], [s["kategori"] for s in satirlar]


def model_kur():
    return make_pipeline(
        TfidfVectorizer(preprocessor=sadelestir, analyzer="char_wb", ngram_range=(2, 4)),
        LogisticRegression(C=10, max_iter=1000),
    )


def main():
    metinler, etiketler = veriyi_oku()
    x_egitim, x_test, y_egitim, y_test = train_test_split(
        metinler, etiketler, test_size=0.25, random_state=42, stratify=etiketler
    )
    print(f"Eğitim: {len(x_egitim)} örnek, test: {len(x_test)} örnek")

    taban = DummyClassifier(strategy="most_frequent").fit(x_egitim, y_egitim)
    print(f"Taban çizgisi doğruluğu: {accuracy_score(y_test, taban.predict(x_test)):.2f}")

    model = model_kur().fit(x_egitim, y_egitim)
    tahminler = model.predict(x_test)
    print(f"Model doğruluğu:         {accuracy_score(y_test, tahminler):.2f}\n")
    print(classification_report(y_test, tahminler, zero_division=0))

    print("Yanlış tahminlerden örnekler:")
    yanlislar = [(m, g, t) for m, g, t in zip(x_test, y_test, tahminler) if g != t]
    for metin, gercek, tahmin in yanlislar[:8]:
        print(f"  {metin!r}: gerçek {gercek}, tahmin {tahmin}")

    # Ölçüm bitti. Kullanıma girecek model bütün veriyle yeniden eğitilir.
    son_model = model_kur().fit(metinler, etiketler)
    MODEL_YOLU.parent.mkdir(exist_ok=True)
    joblib.dump(son_model, MODEL_YOLU)
    print(f"\nModel kaydedildi: {MODEL_YOLU.relative_to(KOK)}")


if __name__ == "__main__":
    main()
