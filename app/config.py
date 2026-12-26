"""Ayarlar tek yerde durur. Değerler .env dosyasından, yoksa varsayılandan gelir."""

import os
from pathlib import Path
from typing import Literal, get_args

from dotenv import load_dotenv

KOK = Path(__file__).resolve().parent.parent
load_dotenv(KOK / ".env")

VERITABANI_YOLU = os.getenv("VERITABANI_YOLU", str(KOK / "harclik.db"))
MODEL_YOLU = KOK / "model" / "kategori_modeli.joblib"
AYLIK_LIMIT_TL = float(os.getenv("AYLIK_LIMIT_TL", "6000"))

GEMINI_API_KEY = os.getenv("GEMINI_API_KEY", "").strip()
GEMINI_MODEL = os.getenv("GEMINI_MODEL", "gemini-3.5-flash-lite")

Kategori = Literal["Yemek", "Ulaşım", "Eğitim", "Eğlence", "Fatura", "Kişisel"]
KATEGORILER = list(get_args(Kategori))
