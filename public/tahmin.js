"use strict";

// Kategori önerisi: model önerir, son sözü kullanıcı söyler.

let kategoriyiKullaniciSecti = false;

bul("aciklama").addEventListener("change", async () => {
  const aciklama = bul("aciklama").value.trim();
  if (kategoriyiKullaniciSecti || aciklama.length < 2) return;
  const tahmin = await api("/api/tahmin", {
    method: "POST",
    body: JSON.stringify({ aciklama }),
  });
  if (tahmin.kategori && !kategoriyiKullaniciSecti) {
    bul("kategori").value = tahmin.kategori;
    const yuzde = Math.round(tahmin.guven * 100);
    bul("tahmin-notu").textContent = `Öneri (%${yuzde} emin), değiştirebilirsin`;
  }
});

bul("kategori").addEventListener("change", () => {
  kategoriyiKullaniciSecti = true;
  bul("tahmin-notu").textContent = "";
});

bul("harcama-formu").addEventListener("reset", () => {
  kategoriyiKullaniciSecti = false;
  bul("tahmin-notu").textContent = "";
});
