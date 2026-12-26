"use strict";

const bul = (id) => document.getElementById(id);
const tl = (kurus) =>
  (kurus / 100).toLocaleString("tr-TR", { style: "currency", currency: "TRY" });

// --- Sunucuyla konuşma ---

async function api(yol, secenekler = {}) {
  const yanit = await fetch(yol, {
    headers: { "Content-Type": "application/json" },
    ...secenekler,
  });
  if (yanit.status === 204) return null;
  const veri = await yanit.json();
  if (!yanit.ok) {
    const okunur = typeof veri.detail === "string";
    throw new Error(okunur ? veri.detail : "Girdiğin bilgileri kontrol et.");
  }
  return veri;
}

// --- Ekrana çizme ---

function eleman(etiket, metin = "", sinif = "") {
  const e = document.createElement(etiket);
  e.textContent = metin;
  if (sinif) e.className = sinif;
  return e;
}

function ozetiCiz(ozet) {
  bul("toplam").textContent = tl(ozet.toplam_kurus);

  const yazi = bul("limit-yazisi");
  yazi.className = ozet.durum;
  yazi.textContent =
    ozet.durum === "asildi"
      ? `Limitini ${tl(-ozet.kalan_kurus)} aştın.`
      : `${tl(ozet.limit_kurus)} limitinden ${tl(ozet.kalan_kurus)} kaldı.`;

  const kutu = bul("kategori-cubuklari");
  kutu.replaceChildren();
  for (const k of ozet.kategoriler) {
    const baslik = eleman("div", "", "cubuk-baslik");
    const sayi = `${tl(k.toplam_kurus)} · %${k.yuzde}`;
    baslik.append(eleman("span", k.kategori), eleman("span", sayi));
    const dolu = eleman("div", "", "cubuk-dolu");
    dolu.style.width = `${k.yuzde}%`;
    const yol = eleman("div", "", "cubuk-yol");
    yol.append(dolu);
    const cubuk = eleman("div", "", "cubuk");
    cubuk.append(baslik, yol);
    kutu.append(cubuk);
  }
}

function listeyiCiz(harcamalar) {
  const liste = bul("liste");
  liste.replaceChildren();
  if (harcamalar.length === 0) {
    liste.append(eleman("li", "Bu ay henüz harcama yok. İlkini yukarıdan ekle."));
    return;
  }
  for (const h of harcamalar) {
    const satir = eleman("li");
    const sol = eleman("div", h.aciklama);
    sol.append(eleman("small", `${h.kategori} · ${h.tarih}`));
    const sil = eleman("button", "Sil");
    sil.type = "button";
    sil.setAttribute("aria-label", `${h.aciklama} harcamasını sil`);
    sil.addEventListener("click", async () => {
      await api(`/api/harcamalar/${h.id}`, { method: "DELETE" });
      await yenile();
    });
    satir.append(sol, eleman("strong", tl(h.tutar_kurus)), sil);
    liste.append(satir);
  }
}

async function yenile() {
  const ay = bul("ay").value;
  const [harcamalar, ozet] = await Promise.all([
    api(`/api/harcamalar?ay=${ay}`),
    api(`/api/ozet?ay=${ay}`),
  ]);
  listeyiCiz(harcamalar);
  ozetiCiz(ozet);
  bul("koc-yorumu").replaceChildren();
}

// --- Olaylar ---

bul("harcama-formu").addEventListener("submit", async (olay) => {
  olay.preventDefault();
  bul("hata").textContent = "";
  const tarih = bul("tarih").value;
  try {
    await api("/api/harcamalar", {
      method: "POST",
      body: JSON.stringify({
        aciklama: bul("aciklama").value,
        tutar: Number(bul("tutar").value),
        kategori: bul("kategori").value,
        tarih,
      }),
    });
    olay.target.reset();
    bul("tarih").value = tarih;
    bul("ay").value = tarih.slice(0, 7);
    await yenile();
  } catch (hata) {
    bul("hata").textContent = hata.message;
  }
});

bul("ay").addEventListener("change", yenile);

// --- Başlangıç ---

async function basla() {
  const simdi = new Date();
  const ay = String(simdi.getMonth() + 1).padStart(2, "0");
  const gun = String(simdi.getDate()).padStart(2, "0");
  bul("tarih").value = `${simdi.getFullYear()}-${ay}-${gun}`;
  bul("ay").value = `${simdi.getFullYear()}-${ay}`;

  for (const ad of await api("/api/kategoriler")) {
    bul("kategori").append(new Option(ad, ad));
  }
  await yenile();
}

basla();
