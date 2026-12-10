/* ===== PENGATURAN (ubah di sini) =====
 * BOOKING_URL: tempel link "Booking page" dari Google Calendar
 * (Create > Appointment schedule > Share > Booking page link).
 * Selama masih kosong, tombol jadwal akan membuka WhatsApp.
 */
var BOOKING_URL = "";
var WHATSAPP = "6281210104519";
/* ===================================== */

(function () {
  var waLink = "https://wa.me/" + WHATSAPP + "?text=" +
    encodeURIComponent("Halo Socialselling.id, saya ingin jadwalkan konsultasi gratis.");

  // Booking: embed on /konsultasi, link button on /terima-kasih
  document.querySelectorAll("[data-booking-embed]").forEach(function (box) {
    if (BOOKING_URL) {
      var f = document.createElement("iframe");
      f.src = BOOKING_URL;
      f.title = "Pilih jadwal konsultasi";
      f.loading = "lazy";
      box.innerHTML = "";
      box.appendChild(f);
    }
  });
  document.querySelectorAll("[data-booking-link]").forEach(function (a) {
    a.href = BOOKING_URL || waLink;
    a.target = "_blank";
    a.rel = "noopener";
  });

  // Case-study filter
  var buttons = document.querySelectorAll(".filter");
  var cases = document.querySelectorAll(".case");
  buttons.forEach(function (btn) {
    btn.addEventListener("click", function () {
      var cat = btn.getAttribute("data-cat");
      buttons.forEach(function (b) { b.setAttribute("aria-pressed", String(b === btn)); });
      cases.forEach(function (c) {
        c.hidden = !(cat === "all" || c.getAttribute("data-cat") === cat);
      });
    });
  });

  // Footer year
  document.querySelectorAll("[data-year]").forEach(function (el) {
    el.textContent = new Date().getFullYear();
  });
})();
