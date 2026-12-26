"""Veritabanı katmanı: SQL yalnızca bu dosyada yazılır."""

import sqlite3
from contextlib import contextmanager

from app import config

SEMA = """
CREATE TABLE IF NOT EXISTS harcamalar (
    id          INTEGER PRIMARY KEY AUTOINCREMENT,
    aciklama    TEXT    NOT NULL,
    tutar_kurus INTEGER NOT NULL CHECK (tutar_kurus > 0),
    kategori    TEXT    NOT NULL,
    tarih       TEXT    NOT NULL
);
"""


@contextmanager
def baglan():
    baglanti = sqlite3.connect(config.VERITABANI_YOLU)
    baglanti.row_factory = sqlite3.Row
    try:
        yield baglanti
        baglanti.commit()
    finally:
        baglanti.close()


def tablolari_kur() -> None:
    with baglan() as b:
        b.execute(SEMA)


def harcama_ekle(aciklama: str, tutar_kurus: int, kategori: str, tarih: str) -> dict:
    with baglan() as b:
        imlec = b.execute(
            "INSERT INTO harcamalar (aciklama, tutar_kurus, kategori, tarih) "
            "VALUES (?, ?, ?, ?)",
            (aciklama, tutar_kurus, kategori, tarih),
        )
        sorgu = "SELECT * FROM harcamalar WHERE id = ?"
        return dict(b.execute(sorgu, (imlec.lastrowid,)).fetchone())


def harcamalari_getir(ay: str) -> list[dict]:
    """ay: 'YYYY-AA' biçiminde, örneğin '2026-12'."""
    with baglan() as b:
        satirlar = b.execute(
            "SELECT * FROM harcamalar WHERE substr(tarih, 1, 7) = ? "
            "ORDER BY tarih DESC, id DESC",
            (ay,),
        ).fetchall()
        return [dict(s) for s in satirlar]


def harcama_sil(harcama_id: int) -> bool:
    with baglan() as b:
        imlec = b.execute("DELETE FROM harcamalar WHERE id = ?", (harcama_id,))
        return imlec.rowcount == 1
