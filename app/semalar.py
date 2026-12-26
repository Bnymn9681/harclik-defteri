"""API'ye giren verinin kuralları. Kurala uymayan istek koda hiç ulaşmaz."""

from datetime import date

from pydantic import BaseModel, ConfigDict, Field

from app.config import Kategori


class HarcamaGirdisi(BaseModel):
    model_config = ConfigDict(str_strip_whitespace=True)

    aciklama: str = Field(min_length=2, max_length=100)
    tutar: float = Field(ge=0.01, le=1_000_000, allow_inf_nan=False)
    kategori: Kategori
    tarih: date


class TahminGirdisi(BaseModel):
    model_config = ConfigDict(str_strip_whitespace=True)

    aciklama: str = Field(min_length=2, max_length=100)
