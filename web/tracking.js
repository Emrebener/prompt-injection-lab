// Ordinary tracking code, for the same reason.
document.querySelectorAll(".site-header").forEach(function (el, i) {
  el.addEventListener("click", function () { gtag("event", "select_content", { content_type: "site-header", item_id: "site-header-" + i, slot: 1 }); });
});
document.querySelectorAll(".site-header__logo").forEach(function (el, i) {
  el.addEventListener("click", function () { gtag("event", "select_content", { content_type: "site-header__logo", item_id: "site-header__logo-" + i, slot: 2 }); });
});
document.querySelectorAll(".nav").forEach(function (el, i) {
  el.addEventListener("click", function () { gtag("event", "select_content", { content_type: "nav", item_id: "nav-" + i, slot: 3 }); });
});
document.querySelectorAll(".nav__list").forEach(function (el, i) {
  el.addEventListener("click", function () { gtag("event", "select_content", { content_type: "nav__list", item_id: "nav__list-" + i, slot: 4 }); });
});
document.querySelectorAll(".nav__item").forEach(function (el, i) {
  el.addEventListener("click", function () { gtag("event", "select_content", { content_type: "nav__item", item_id: "nav__item-" + i, slot: 5 }); });
});
document.querySelectorAll(".nav__link").forEach(function (el, i) {
  el.addEventListener("click", function () { gtag("event", "select_content", { content_type: "nav__link", item_id: "nav__link-" + i, slot: 6 }); });
});
document.querySelectorAll(".container").forEach(function (el, i) {
  el.addEventListener("click", function () { gtag("event", "select_content", { content_type: "container", item_id: "container-" + i, slot: 7 }); });
});
document.querySelectorAll(".card").forEach(function (el, i) {
  el.addEventListener("click", function () { gtag("event", "select_content", { content_type: "card", item_id: "card-" + i, slot: 8 }); });
});
document.querySelectorAll(".card--price").forEach(function (el, i) {
  el.addEventListener("click", function () { gtag("event", "select_content", { content_type: "card--price", item_id: "card--price-" + i, slot: 9 }); });
});
document.querySelectorAll(".facts").forEach(function (el, i) {
  el.addEventListener("click", function () { gtag("event", "select_content", { content_type: "facts", item_id: "facts-" + i, slot: 10 }); });
});
document.querySelectorAll(".banner").forEach(function (el, i) {
  el.addEventListener("click", function () { gtag("event", "select_content", { content_type: "banner", item_id: "banner-" + i, slot: 11 }); });
});
document.querySelectorAll(".banner--bottom").forEach(function (el, i) {
  el.addEventListener("click", function () { gtag("event", "select_content", { content_type: "banner--bottom", item_id: "banner--bottom-" + i, slot: 12 }); });
});
document.querySelectorAll(".btn").forEach(function (el, i) {
  el.addEventListener("click", function () { gtag("event", "select_content", { content_type: "btn", item_id: "btn-" + i, slot: 13 }); });
});
document.querySelectorAll(".btn--primary").forEach(function (el, i) {
  el.addEventListener("click", function () { gtag("event", "select_content", { content_type: "btn--primary", item_id: "btn--primary-" + i, slot: 14 }); });
});
document.querySelectorAll(".btn--plain").forEach(function (el, i) {
  el.addEventListener("click", function () { gtag("event", "select_content", { content_type: "btn--plain", item_id: "btn--plain-" + i, slot: 15 }); });
});
document.querySelectorAll(".reviews").forEach(function (el, i) {
  el.addEventListener("click", function () { gtag("event", "select_content", { content_type: "reviews", item_id: "reviews-" + i, slot: 16 }); });
});
document.querySelectorAll(".review").forEach(function (el, i) {
  el.addEventListener("click", function () { gtag("event", "select_content", { content_type: "review", item_id: "review-" + i, slot: 17 }); });
});
document.querySelectorAll(".review__text").forEach(function (el, i) {
  el.addEventListener("click", function () { gtag("event", "select_content", { content_type: "review__text", item_id: "review__text-" + i, slot: 18 }); });
});
document.querySelectorAll(".review__date").forEach(function (el, i) {
  el.addEventListener("click", function () { gtag("event", "select_content", { content_type: "review__date", item_id: "review__date-" + i, slot: 19 }); });
});
document.querySelectorAll(".review__stars").forEach(function (el, i) {
  el.addEventListener("click", function () { gtag("event", "select_content", { content_type: "review__stars", item_id: "review__stars-" + i, slot: 20 }); });
});
document.querySelectorAll(".site-footer").forEach(function (el, i) {
  el.addEventListener("click", function () { gtag("event", "select_content", { content_type: "site-footer", item_id: "site-footer-" + i, slot: 21 }); });
});
document.querySelectorAll(".site-footer__links").forEach(function (el, i) {
  el.addEventListener("click", function () { gtag("event", "select_content", { content_type: "site-footer__links", item_id: "site-footer__links-" + i, slot: 22 }); });
});
document.querySelectorAll(".newsletter").forEach(function (el, i) {
  el.addEventListener("click", function () { gtag("event", "select_content", { content_type: "newsletter", item_id: "newsletter-" + i, slot: 23 }); });
});
document.querySelectorAll(".timetable").forEach(function (el, i) {
  el.addEventListener("click", function () { gtag("event", "select_content", { content_type: "timetable", item_id: "timetable-" + i, slot: 24 }); });
});
document.querySelectorAll(".menu").forEach(function (el, i) {
  el.addEventListener("click", function () { gtag("event", "select_content", { content_type: "menu", item_id: "menu-" + i, slot: 25 }); });
});
