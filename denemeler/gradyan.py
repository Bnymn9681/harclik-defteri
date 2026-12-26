"""Makine öğrenmesinin kalbi, kütüphanesiz: hata yap, ölç, biraz düzelt, tekrarla."""

# Ders çalışma saati -> sınav puanı (uydurma, küçük bir örnek)
saatler = [1, 2, 3, 4, 5, 6]
puanlar = [38, 47, 61, 68, 82, 89]

egim, sabit = 0.0, 0.0
ogrenme_orani = 0.03

for tur in range(1, 3001):
    egim_yonu, sabit_yonu, hata_toplami = 0.0, 0.0, 0.0
    for x, y in zip(saatler, puanlar):
        tahmin = egim * x + sabit
        fark = tahmin - y
        hata_toplami += fark**2
        egim_yonu += 2 * fark * x
        sabit_yonu += 2 * fark

    n = len(saatler)
    egim -= ogrenme_orani * egim_yonu / n
    sabit -= ogrenme_orani * sabit_yonu / n

    if tur in (1, 10, 100, 1000, 3000):
        hata = hata_toplami / n
        print(f"tur {tur:>4}: hata={hata:8.2f}  puan = {egim:5.2f} * saat + {sabit:5.2f}")

print(f"\n7 saat çalışan için tahmin: {egim * 7 + sabit:.0f}")
print(f"20 saat çalışan için tahmin: {egim * 20 + sabit:.0f}")
