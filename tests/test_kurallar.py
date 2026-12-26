import pytest

from app.kurallar import aylik_ozet, limit_durumu, tl_den_kurusa


def test_tl_kurusa_cevrilir():
    assert tl_den_kurusa(85) == 8500
    assert tl_den_kurusa(19.99) == 1999


@pytest.mark.parametrize(
    "toplam, beklenen",
    [(0, "iyi"), (799, "iyi"), (800, "dikkat"), (1000, "dikkat"), (1001, "asildi")],
)
def test_limit_durumu_sinirlarda_dogru(toplam, beklenen):
    assert limit_durumu(toplam, limit_kurus=1000) == beklenen


def test_ozet_kategorileri_toplar_ve_buyukten_kucuge_siralar():
    harcamalar = [
        {"kategori": "Ulaşım", "tutar_kurus": 2500},
        {"kategori": "Yemek", "tutar_kurus": 4000},
        {"kategori": "Yemek", "tutar_kurus": 3500},
    ]
    ozet = aylik_ozet(harcamalar, limit_kurus=20000)

    assert ozet["toplam_kurus"] == 10000
    assert ozet["kalan_kurus"] == 10000
    assert ozet["kategoriler"] == [
        {"kategori": "Yemek", "toplam_kurus": 7500, "yuzde": 75},
        {"kategori": "Ulaşım", "toplam_kurus": 2500, "yuzde": 25},
    ]


def test_bos_ay_hata_vermez():
    ozet = aylik_ozet([], limit_kurus=1000)
    assert ozet["toplam_kurus"] == 0
    assert ozet["kategoriler"] == []
