"""Harçlık Defteri, ilk sürüm: yalnızca terminal ve bir JSON dosyası."""

import json
from pathlib import Path

DOSYA = Path("harcamalar.json")


def yukle():
    if not DOSYA.exists():
        return []
    return json.loads(DOSYA.read_text(encoding="utf-8"))


def kaydet(harcamalar):
    metin = json.dumps(harcamalar, ensure_ascii=False, indent=2)
    DOSYA.write_text(metin, encoding="utf-8")


def tutar_sor():
    while True:
        yazi = input("Tutar (TL): ").replace(",", ".")
        try:
            tutar = float(yazi)
        except ValueError:
            print("Bunu sayıya çeviremedim. Örnek: 85,50")
            continue
        if tutar > 0:
            return tutar
        print("Tutar sıfırdan büyük olmalı.")


def ekle(harcamalar):
    aciklama = input("Açıklama: ").strip()
    tutar = tutar_sor()
    harcamalar.append({"aciklama": aciklama, "tutar": tutar})
    kaydet(harcamalar)
    print(f"Kaydedildi: {aciklama}, {tutar:.2f} TL")


def listele(harcamalar):
    if not harcamalar:
        print("Henüz harcama yok.")
        return
    toplam = 0
    for sira, h in enumerate(harcamalar, start=1):
        print(f"{sira}. {h['aciklama']:<20} {h['tutar']:>10.2f} TL")
        toplam += h["tutar"]
    print(f"   {'TOPLAM':<20} {toplam:>10.2f} TL")


def main():
    harcamalar = yukle()
    while True:
        secim = input("\n[e]kle, [l]istele, [ç]ık: ").strip().lower()
        if secim == "e":
            ekle(harcamalar)
        elif secim == "l":
            listele(harcamalar)
        elif secim in ("ç", "c"):
            print("Görüşürüz!")
            break
        else:
            print("Bu seçeneği tanımıyorum.")


if __name__ == "__main__":
    main()
