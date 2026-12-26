"""API uçları: isteği karşılar, doğru fonksiyonu çağırır, cevabı döndürür."""

from contextlib import asynccontextmanager
from datetime import date
from typing import Annotated

from fastapi import FastAPI, HTTPException, Query
from fastapi.staticfiles import StaticFiles

from app import config, db, koc, kurallar, tahminci
from app.semalar import HarcamaGirdisi, TahminGirdisi


@asynccontextmanager
async def yasam_dongusu(app: FastAPI):
    db.tablolari_kur()
    yield


app = FastAPI(title="Harçlık Defteri", lifespan=yasam_dongusu)

Ay = Annotated[str | None, Query(pattern=r"^\d{4}-(0[1-9]|1[0-2])$")]


def bu_ay() -> str:
    return date.today().strftime("%Y-%m")


def ozeti_hazirla(ay: str) -> dict:
    limit = kurallar.tl_den_kurusa(config.AYLIK_LIMIT_TL)
    return {"ay": ay, **kurallar.aylik_ozet(db.harcamalari_getir(ay), limit)}


@app.get("/api/kategoriler")
def kategorileri_listele():
    return config.KATEGORILER


@app.get("/api/harcamalar")
def harcamalari_listele(ay: Ay = None):
    return db.harcamalari_getir(ay or bu_ay())


@app.post("/api/harcamalar", status_code=201)
def harcama_ekle(girdi: HarcamaGirdisi):
    return db.harcama_ekle(
        aciklama=girdi.aciklama,
        tutar_kurus=kurallar.tl_den_kurusa(girdi.tutar),
        kategori=girdi.kategori,
        tarih=girdi.tarih.isoformat(),
    )


@app.delete("/api/harcamalar/{harcama_id}", status_code=204)
def harcama_sil(harcama_id: int):
    if not db.harcama_sil(harcama_id):
        raise HTTPException(status_code=404, detail="Harcama bulunamadı.")


@app.get("/api/ozet")
def ozet_getir(ay: Ay = None):
    return ozeti_hazirla(ay or bu_ay())


@app.post("/api/tahmin")
def kategori_tahmin_et(girdi: TahminGirdisi):
    return tahminci.tahmin_et(girdi.aciklama)


@app.post("/api/koc")
def koctan_yorum_al(ay: Ay = None):
    ozet = ozeti_hazirla(ay or bu_ay())
    if ozet["adet"] == 0:
        raise HTTPException(status_code=400, detail="Bu ay için henüz harcama yok.")
    return koc.koc_yorumu(ozet)


app.mount("/", StaticFiles(directory=config.KOK / "public", html=True), name="arayuz")
