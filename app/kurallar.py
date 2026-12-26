"""İş kuralları: veritabanını ve interneti bilmeyen, yalnızca hesap yapan fonksiyonlar."""

UYARI_ORANI = 0.80


def tl_den_kurusa(tl: float) -> int:
    return round(tl * 100)


def limit_durumu(toplam_kurus: int, limit_kurus: int) -> str:
    if toplam_kurus > limit_kurus:
        return "asildi"
    if toplam_kurus >= limit_kurus * UYARI_ORANI:
        return "dikkat"
    return "iyi"


def aylik_ozet(harcamalar: list[dict], limit_kurus: int) -> dict:
    kategori_toplamlari: dict[str, int] = {}
    for h in harcamalar:
        onceki = kategori_toplamlari.get(h["kategori"], 0)
        kategori_toplamlari[h["kategori"]] = onceki + h["tutar_kurus"]

    toplam = sum(kategori_toplamlari.values())
    sirali = sorted(kategori_toplamlari.items(), key=lambda cift: cift[1], reverse=True)

    return {
        "adet": len(harcamalar),
        "toplam_kurus": toplam,
        "limit_kurus": limit_kurus,
        "kalan_kurus": limit_kurus - toplam,
        "durum": limit_durumu(toplam, limit_kurus),
        "kategoriler": [
            {"kategori": ad, "toplam_kurus": tutar, "yuzde": round(100 * tutar / toplam)}
            for ad, tutar in sirali
        ],
    }
