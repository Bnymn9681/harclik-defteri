"""Mini RAG: önce ilgili belgeyi bul, sonra soruyu o belgeyle birlikte LLM'e ver."""

from sklearn.feature_extraction.text import TfidfVectorizer
from sklearn.metrics.pairwise import cosine_similarity

belgeler = [
    "Yurt ücreti her ayın 5'ine kadar yatırılır. Geciken ödemeye bedel eklenir.",
    "Yemekhane hafta içi 11.30 ile 14.00 arasında açıktır. Hafta sonu kapalıdır.",
    "Kütüphaneden alınan kitap 15 gün içinde iade edilir. Süre bir kez uzatılabilir.",
    "Burs başvuruları ekim ayında öğrenci işleri sayfasından yapılır.",
]

vektorlestirici = TfidfVectorizer(analyzer="char_wb", ngram_range=(3, 5))
belge_vektorleri = vektorlestirici.fit_transform(belgeler)


def en_ilgili_belge(soru):
    benzerlikler = cosine_similarity(vektorlestirici.transform([soru]), belge_vektorleri)[0]
    sira = benzerlikler.argmax()
    return belgeler[sira], benzerlikler[sira]


soru = "Kütüphane kitabını kaç günde geri vermeliyim?"
belge, benzerlik = en_ilgili_belge(soru)

print(f"Benzerlik: {benzerlik:.2f}\n")
print("LLM'e gidecek mesaj:")
print(f"""Soruyu yalnızca <BELGE> içindeki bilgiyle cevapla.
Cevap belgede yoksa "Bilmiyorum" de.

<BELGE>
{belge}
</BELGE>

Soru: {soru}""")
