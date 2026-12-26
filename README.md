# Harçlık Defteri

Öğrencilerin harcamalarını kaydettiği, ay sonunda parasının nereye gittiğini gördüğü küçük web uygulaması.
"Sıfırdan Projeye" kitabının örnek projesidir.

## Özellikler

- Harcama ekleme, listeleme, silme
- Aylık özet, kategori dağılımı ve limit uyarısı
- Açıklamadan kategori öneren makine öğrenmesi modeli (scikit-learn)
- Harçlık koçu: Gemini anahtarı varsa LLM, yoksa kural tabanlı yorum

## Kurulum (Windows PowerShell)

```powershell
python -m venv .venv
.\.venv\Scripts\Activate.ps1
pip install -r requirements.txt
Copy-Item .env.example .env
python egit.py
uvicorn app.main:app --reload
```

Tarayıcıda `http://127.0.0.1:8000` adresini aç. API belgesi `http://127.0.0.1:8000/docs` adresinde.

## Testler

```powershell
pytest
```

Testler internete çıkmaz, API anahtarı istemez ve gerçek veritabanına dokunmaz.

## Bilinen sınırlar

- Kullanıcı girişi yok. Yalnızca kendi bilgisayarında kullanmak için yazıldı, bu hâliyle internete açma.
- Kategori modeli elle yazılmış 240 örnekle eğitildi. Ayrılan test örneklerinde doğruluğu yaklaşık yüzde 60.
- Kategori yalnızca öneridir, son kararı kullanıcı verir.

## Klasörler

| Klasör | İçinde ne var? |
| :--- | :--- |
| `app/` | Sunucu: API, iş kuralları, veritabanı, model, koç |
| `public/` | Arayüz: HTML, CSS, JavaScript |
| `tests/` | Otomatik testler |
| `veri/` | Etiketli örnek harcamalar |
| `prompts/` | LLM'e verilen talimatlar |
| `adimlar/` | Kitabın 4. bölümündeki terminal sürümü |
| `denemeler/` | 13, 16 ve 17. bölümlerdeki küçük yapay zekâ denemeleri |
| `docs/` | Teknik kararlar ve gerekçeleri |
