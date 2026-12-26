from app import tahminci
from app.metin import sadelestir


def test_turkce_buyuk_harfler():
    assert sadelestir("KANTİN") == "kantin"
    assert sadelestir("ISPANAK") == "ıspanak"


def test_model_yoksa_uygulama_cokmez(monkeypatch):
    monkeypatch.setattr(tahminci, "modeli_yukle", lambda: None)
    assert tahminci.tahmin_et("kantin tost") == {"kategori": None, "guven": 0.0}
