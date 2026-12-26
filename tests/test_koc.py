from app.koc import KocYorumu, Oneri, koc_yorumu, kullanici_mesaji
from app.kurallar import aylik_ozet

OZET = aylik_ozet(
    [
        {"kategori": "Yemek", "tutar_kurus": 90000},
        {"kategori": "Ulaşım", "tutar_kurus": 10000},
    ],
    limit_kurus=200000,
)


class SahteIstemci:
    """İnternete çıkmadan, istediğimiz cevabı veren sahte LLM."""

    def __init__(self, cevap):
        self.cevap = cevap

    def uret(self, sistem, kullanici):
        if isinstance(self.cevap, Exception):
            raise self.cevap
        return self.cevap


def test_uydurma_kategori_atilir_ve_hedef_sinirlanir():
    model_cevabi = KocYorumu(
        genel_yorum="Fena değil.",
        oneriler=[
            Oneri(kategori="Yemek", oneri="Yemekhaneye git.", hedef_tasarruf_tl=5000),
            Oneri(kategori="Uzay Yolculuğu", oneri="Aya gitme.", hedef_tasarruf_tl=10),
        ],
    )
    sonuc = koc_yorumu(OZET, SahteIstemci(model_cevabi))

    assert sonuc["kaynak"] == "llm"
    assert len(sonuc["oneriler"]) == 1
    assert sonuc["oneriler"][0]["hedef_tasarruf_tl"] == 900


def test_llm_cokerse_yedek_devreye_girer():
    sonuc = koc_yorumu(OZET, SahteIstemci(TimeoutError()))
    assert sonuc["kaynak"] == "kural"
    assert sonuc["oneriler"][0]["kategori"] == "Yemek"


def test_mesajda_yalnizca_toplamlar_var():
    mesaj = kullanici_mesaji(OZET)
    assert "Yemek: 900.00 TL (%90)" in mesaj
    assert "Toplam harcama: 1000.00 TL" in mesaj
