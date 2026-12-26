import pytest

TOST = {"aciklama": "tost", "tutar": 85.5, "kategori": "Yemek", "tarih": "2026-12-10"}


def test_eklenen_harcama_listede_ve_ozette_gorunur(istemci):
    yanit = istemci.post("/api/harcamalar", json=TOST)
    assert yanit.status_code == 201
    assert yanit.json()["tutar_kurus"] == 8550

    assert len(istemci.get("/api/harcamalar?ay=2026-12").json()) == 1
    assert istemci.get("/api/ozet?ay=2026-12").json()["toplam_kurus"] == 8550
    assert istemci.get("/api/harcamalar?ay=2026-11").json() == []


@pytest.mark.parametrize(
    "bozuk",
    [
        {"tutar": -5},
        {"tutar": 0},
        {"kategori": "Uzay"},
        {"tarih": "dün"},
        {"aciklama": "   "},
    ],
)
def test_bozuk_girdi_reddedilir(istemci, bozuk):
    yanit = istemci.post("/api/harcamalar", json={**TOST, **bozuk})
    assert yanit.status_code == 422
    assert istemci.get("/api/harcamalar?ay=2026-12").json() == []


def test_silme(istemci):
    kayit = istemci.post("/api/harcamalar", json=TOST).json()
    assert istemci.delete(f"/api/harcamalar/{kayit['id']}").status_code == 204
    assert istemci.delete(f"/api/harcamalar/{kayit['id']}").status_code == 404


def test_sql_enjeksiyonu_duz_metin_olarak_kaydedilir(istemci):
    kotu = "x'); DROP TABLE harcamalar; --"
    istemci.post("/api/harcamalar", json={**TOST, "aciklama": kotu})
    assert istemci.get("/api/harcamalar?ay=2026-12").json()[0]["aciklama"] == kotu


def test_harcama_yokken_koc_acik_hata_verir(istemci):
    yanit = istemci.post("/api/koc?ay=2026-12")
    assert yanit.status_code == 400
    assert yanit.json()["detail"] == "Bu ay için henüz harcama yok."


def test_anahtar_yokken_koc_yedekle_calisir(istemci):
    istemci.post("/api/harcamalar", json=TOST)
    yanit = istemci.post("/api/koc?ay=2026-12")
    assert yanit.status_code == 200
    assert yanit.json()["kaynak"] == "kural"
