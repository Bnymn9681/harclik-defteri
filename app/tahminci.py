"""Eğitilmiş modeli yükler ve bir açıklama için kategori önerir."""

from functools import lru_cache

import joblib

from app import config

GUVEN_ESIGI = 0.40


@lru_cache(maxsize=1)
def modeli_yukle():
    if not config.MODEL_YOLU.exists():
        return None
    return joblib.load(config.MODEL_YOLU)


def tahmin_et(aciklama: str) -> dict:
    model = modeli_yukle()
    if model is None:
        return {"kategori": None, "guven": 0.0}

    olasiliklar = model.predict_proba([aciklama])[0]
    en_iyi = olasiliklar.argmax()
    guven = float(olasiliklar[en_iyi])
    kategori = str(model.classes_[en_iyi]) if guven >= GUVEN_ESIGI else None
    return {"kategori": kategori, "guven": round(guven, 2)}
