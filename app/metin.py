"""Türkçe metni modele vermeden önce sadeleştirir."""


def sadelestir(metin: str) -> str:
    """Python'un lower() fonksiyonu Türkçe I/İ ayrımını bilmez; önce onları düzeltiriz."""
    return metin.replace("İ", "i").replace("I", "ı").lower().strip()
