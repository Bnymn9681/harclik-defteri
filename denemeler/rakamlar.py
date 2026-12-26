"""Küçük bir sinir ağı, 8x8 piksellik el yazısı rakamları tanımayı öğrenir."""

from sklearn.datasets import load_digits
from sklearn.linear_model import LogisticRegression
from sklearn.model_selection import train_test_split
from sklearn.neural_network import MLPClassifier
from sklearn.pipeline import make_pipeline
from sklearn.preprocessing import StandardScaler

rakamlar = load_digits()
print("Görüntü sayısı:", len(rakamlar.data), "| her biri", rakamlar.data.shape[1], "sayı")

x_egitim, x_test, y_egitim, y_test = train_test_split(
    rakamlar.data, rakamlar.target, test_size=0.25, random_state=42, stratify=rakamlar.target
)

basit = make_pipeline(StandardScaler(), LogisticRegression(max_iter=2000))
ag = make_pipeline(
    StandardScaler(), MLPClassifier(hidden_layer_sizes=(32,), max_iter=1000, random_state=42)
)

for ad, model in [("Lojistik regresyon", basit), ("32 nöronlu sinir ağı", ag)]:
    model.fit(x_egitim, y_egitim)
    egitim, test = model.score(x_egitim, y_egitim), model.score(x_test, y_test)
    print(f"{ad:<22} eğitim: {egitim:.3f}  test: {test:.3f}")

agirlik_sayisi = sum(w.size for w in ag[-1].coefs_) + sum(b.size for b in ag[-1].intercepts_)
print("Ağın öğrendiği sayı adedi:", agirlik_sayisi)
