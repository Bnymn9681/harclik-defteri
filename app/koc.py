"""Harçlık koçu: sayıları kod hesaplar, yorumu LLM yazar, sonucu yine kod denetler."""

from pydantic import BaseModel, Field

from app import config

PROMPT_YOLU = config.KOK / "prompts" / "koc_v1.md"
EN_FAZLA_ONERI = 3


class Oneri(BaseModel):
    kategori: str
    oneri: str = Field(description="Bu hafta uygulanabilecek tek bir somut adım")
    hedef_tasarruf_tl: int


class KocYorumu(BaseModel):
    genel_yorum: str
    oneriler: list[Oneri]


class GeminiIstemci:
    """Gerçek LLM'e giden tek kapı. Sağlayıcı değişirse yalnızca burası değişir."""

    def uret(self, sistem: str, kullanici: str) -> KocYorumu:
        from google import genai
        from google.genai import types

        istemci = genai.Client(
            api_key=config.GEMINI_API_KEY,
            http_options=types.HttpOptions(timeout=20_000),  # milisaniye
        )
        yanit = istemci.models.generate_content(
            model=config.GEMINI_MODEL,
            contents=kullanici,
            config=types.GenerateContentConfig(
                system_instruction=sistem,
                response_mime_type="application/json",
                response_schema=KocYorumu,
            ),
        )
        return KocYorumu.model_validate_json(yanit.text or "")


def kullanici_mesaji(ozet: dict) -> str:
    satirlar = [
        f"- {k['kategori']}: {k['toplam_kurus'] / 100:.2f} TL (%{k['yuzde']})"
        for k in ozet["kategoriler"]
    ]
    return (
        "<AYLIK_OZET>\n"
        f"Toplam harcama: {ozet['toplam_kurus'] / 100:.2f} TL\n"
        f"Aylık limit: {ozet['limit_kurus'] / 100:.2f} TL\n"
        f"Limit durumu: {ozet['durum']}\n" + "\n".join(satirlar) + "\n</AYLIK_OZET>"
    )


def denetle(yorum: KocYorumu, ozet: dict) -> KocYorumu:
    """Modelin uydurduğu kategorileri atar, imkânsız tasarruf hedeflerini sınıra çeker."""
    harcanan = {k["kategori"]: k["toplam_kurus"] // 100 for k in ozet["kategoriler"]}
    gecerli = []
    for o in yorum.oneriler:
        if o.kategori not in harcanan:
            continue
        hedef = max(0, min(o.hedef_tasarruf_tl, harcanan[o.kategori]))
        gecerli.append(o.model_copy(update={"hedef_tasarruf_tl": hedef}))
    return KocYorumu(genel_yorum=yorum.genel_yorum, oneriler=gecerli[:EN_FAZLA_ONERI])


def kuralla_yorumla(ozet: dict) -> KocYorumu:
    """LLM yoksa ya da hata verirse devreye giren, basit ama her zaman çalışan yedek."""
    mesajlar = {
        "iyi": "Limitinin altındasın, bu düzeni koru.",
        "dikkat": "Limitine yaklaştın, ayın kalanında dikkatli ol.",
        "asildi": "Bu ayki limitini aştın, en büyük kalemden başlayarak kısabilirsin.",
    }
    en_buyuk = ozet["kategoriler"][0]
    return KocYorumu(
        genel_yorum=mesajlar[ozet["durum"]],
        oneriler=[
            Oneri(
                kategori=en_buyuk["kategori"],
                oneri="En çok harcadığın kalem bu. Gelecek ay yüzde 10 azaltmayı dene.",
                hedef_tasarruf_tl=en_buyuk["toplam_kurus"] // 1000,
            )
        ],
    )


def koc_yorumu(ozet: dict, istemci=None) -> dict:
    if istemci is None and config.GEMINI_API_KEY:
        istemci = GeminiIstemci()

    if istemci is not None:
        try:
            sistem = PROMPT_YOLU.read_text(encoding="utf-8")
            yorum = denetle(istemci.uret(sistem, kullanici_mesaji(ozet)), ozet)
            return {"kaynak": "llm", **yorum.model_dump()}
        except Exception as hata:
            print(f"LLM çağrısı başarısız, yedek yoruma geçildi: {type(hata).__name__}")

    return {"kaynak": "kural", **kuralla_yorumla(ozet).model_dump()}
