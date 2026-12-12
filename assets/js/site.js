/* REBA Hukuk — site betikleri */
(function () {
  "use strict";

  // Mobil menü
  var ust = document.querySelector(".ust");
  var menuDugme = document.querySelector(".menu-dugme");
  if (ust && menuDugme) {
    menuDugme.addEventListener("click", function () {
      var acik = ust.classList.toggle("acik");
      menuDugme.setAttribute("aria-expanded", acik ? "true" : "false");
    });
    document.addEventListener("keydown", function (e) {
      if (e.key === "Escape" && ust.classList.contains("acik")) {
        ust.classList.remove("acik");
        menuDugme.setAttribute("aria-expanded", "false");
      }
    });
  }

  // Harita: Google çerezleri ziyaretçi istemeden yüklenmesin diye tıklayınca açılır
  document.querySelectorAll("[data-harita]").forEach(function (kutu) {
    var dugme = kutu.querySelector("button");
    if (!dugme) return;
    dugme.addEventListener("click", function () {
      var f = document.createElement("iframe");
      f.src = kutu.getAttribute("data-harita");
      f.title = "REBA Hukuk ofis konumu — Google Haritalar";
      f.loading = "lazy";
      f.referrerPolicy = "strict-origin-when-cross-origin";
      f.setAttribute("allowfullscreen", "");
      kutu.innerHTML = "";
      kutu.appendChild(f);
    });
  });

  // İletişim formu (Formspree)
  document.querySelectorAll("form[data-formspree]").forEach(function (form) {
    var dugme = form.querySelector("button[type=submit]");
    var durum = form.querySelector(".form-durum");
    var ilkMetin = dugme ? dugme.textContent : "";
    form.addEventListener("submit", function (e) {
      e.preventDefault();
      if (!form.checkValidity()) { form.reportValidity(); return; }
      dugme.disabled = true;
      dugme.textContent = "Gönderiliyor…";
      durum.className = "form-durum";
      durum.textContent = "";
      fetch(form.action, { method: "POST", body: new FormData(form), headers: { Accept: "application/json" } })
        .then(function (r) {
          if (!r.ok) throw new Error("Gönderilemedi");
          form.reset();
          durum.classList.add("basarili");
          durum.textContent = "Mesajınız bize ulaştı. En kısa sürede size dönüş yapacağız.";
        })
        .catch(function () {
          durum.classList.add("hata");
          durum.textContent = "Mesaj gönderilemedi. Lütfen tekrar deneyin ya da bizi telefonla arayın.";
        })
        .then(function () {
          dugme.disabled = false;
          dugme.textContent = ilkMetin;
        });
    });
  });
})();
