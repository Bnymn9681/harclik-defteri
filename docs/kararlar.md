# Karar günlüğü

## 1. Para kuruş cinsinden tam sayı olarak saklanır
- **Neden:** Ondalıklı sayılar 0,1 gibi değerleri tam tutamaz, toplamlar kayar.
- **Bedeli:** Ekrana yazarken 100'e bölmek gerekir.

## 2. Veritabanı olarak SQLite kullanılır
- **Neden:** Kurulum istemez, tek dosyadır, tek kullanıcı için fazlasıyla yeterlidir.
- **Bedeli:** Aynı anda çok sayıda kişi yazacaksa PostgreSQL'e geçmek gerekir.

## 3. Arayüzde çatı (React vb.) yok
- **Neden:** Tek sayfa ve az etkileşim var; önce tarayıcının kendisini öğrenmek istiyoruz.
- **Bedeli:** Ekran sayısı artarsa kod tekrarı başlar.

## 4. Model kategori önerir, kullanıcı karar verir
- **Neden:** Modelin doğruluğu yaklaşık yüzde 60. Sessizce kaydetmek veriyi bozar.
- **Bedeli:** Kullanıcı bazen bir tık fazla yapar.

## 5. LLM'e yalnızca kategori toplamları gider
- **Neden:** Harcama açıklamaları kişisel bilgi içerebilir. Ayrıca kullanıcının yazdığı metin gitmediği için prompt enjeksiyonu yolu da kapanır.
- **Bedeli:** Koç, tek tek harcamalar hakkında yorum yapamaz.
