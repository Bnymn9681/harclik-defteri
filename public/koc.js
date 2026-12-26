"use strict";

// Harçlık koçu: düğmeye basılınca bu ayın yorumunu ister.

bul("koc-dugmesi").addEventListener("click", async () => {
  const dugme = bul("koc-dugmesi");
  const kutu = bul("koc-yorumu");
  dugme.disabled = true;
  try {
    const yorum = await api(`/api/koc?ay=${bul("ay").value}`, { method: "POST" });
    const liste = eleman("ul");
    for (const o of yorum.oneriler) {
      liste.append(eleman("li", `${o.kategori}: ${o.oneri} Hedef: ${o.hedef_tasarruf_tl} ₺`));
    }
    kutu.replaceChildren(eleman("p", yorum.genel_yorum), liste);
  } catch (hata) {
    kutu.replaceChildren(eleman("p", hata.message));
  } finally {
    dugme.disabled = false;
  }
});
