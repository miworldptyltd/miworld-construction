/* Mi World Construction Group — interactions */
(function () {
  "use strict";

  /* ---------- Header behaviour ---------- */
  var header = document.querySelector(".site-header");
  var lastY = 0;
  function onScroll() {
    var y = window.scrollY;
    if (header) {
      header.classList.toggle("scrolled", y > 40);
      if (y > 420 && y > lastY) header.classList.add("hidden");
      else header.classList.remove("hidden");
    }
    lastY = y;
  }
  window.addEventListener("scroll", onScroll, { passive: true });
  onScroll();

  /* ---------- Mobile nav ---------- */
  var toggle = document.querySelector(".nav-toggle");
  var mobileNav = document.querySelector(".mobile-nav");
  if (toggle && mobileNav) {
    toggle.addEventListener("click", function () {
      var open = mobileNav.classList.toggle("open");
      toggle.classList.toggle("open", open);
      toggle.setAttribute("aria-expanded", open ? "true" : "false");
      document.body.style.overflow = open ? "hidden" : "";
    });
  }

  /* ---------- Reveal on scroll ---------- */
  var revealEls = document.querySelectorAll(".reveal");
  if ("IntersectionObserver" in window) {
    var io = new IntersectionObserver(function (entries) {
      entries.forEach(function (e) {
        if (e.isIntersecting) { e.target.classList.add("in"); io.unobserve(e.target); }
      });
    }, { threshold: 0.12, rootMargin: "0px 0px -40px 0px" });
    revealEls.forEach(function (el) { io.observe(el); });
  } else {
    revealEls.forEach(function (el) { el.classList.add("in"); });
  }

  /* ---------- Animated counters ---------- */
  function animateCount(el) {
    var target = parseFloat(el.getAttribute("data-count"));
    var dur = 1600, start = null;
    function tick(ts) {
      if (!start) start = ts;
      var p = Math.min((ts - start) / dur, 1);
      var eased = 1 - Math.pow(1 - p, 3);
      el.textContent = Math.round(target * eased).toLocaleString();
      if (p < 1) requestAnimationFrame(tick);
    }
    requestAnimationFrame(tick);
  }
  var counters = document.querySelectorAll("[data-count]");
  if (counters.length && "IntersectionObserver" in window) {
    var cio = new IntersectionObserver(function (entries) {
      entries.forEach(function (e) {
        if (e.isIntersecting) { animateCount(e.target); cio.unobserve(e.target); }
      });
    }, { threshold: 0.4 });
    counters.forEach(function (el) { cio.observe(el); });
  }

  /* ---------- Before / After sliders ---------- */
  document.querySelectorAll(".ba-slider").forEach(function (slider) {
    var afterWrap = slider.querySelector(".after-wrap");
    var handle = slider.querySelector(".handle");
    function setPos(pct) {
      pct = Math.max(2, Math.min(98, pct));
      afterWrap.style.clipPath = "inset(0 0 0 " + pct + "%)";
      handle.style.left = pct + "%";
    }
    setPos(50);
    function move(clientX) {
      var r = slider.getBoundingClientRect();
      setPos(((clientX - r.left) / r.width) * 100);
    }
    var dragging = false;
    slider.addEventListener("pointerdown", function (e) { dragging = true; move(e.clientX); slider.setPointerCapture(e.pointerId); });
    slider.addEventListener("pointermove", function (e) { if (dragging) move(e.clientX); });
    ["pointerup", "pointercancel"].forEach(function (ev) {
      slider.addEventListener(ev, function () { dragging = false; });
    });
  });

  /* ---------- Testimonial rotator ---------- */
  document.querySelectorAll(".testi-wrap").forEach(function (wrap) {
    var items = wrap.querySelectorAll(".testi");
    if (!items.length) return;
    var i = 0;
    function show(n) {
      items[i].classList.remove("active");
      i = (n + items.length) % items.length;
      items[i].classList.add("active");
    }
    var prev = wrap.querySelector("[data-prev]");
    var next = wrap.querySelector("[data-next]");
    if (prev) prev.addEventListener("click", function () { show(i - 1); });
    if (next) next.addEventListener("click", function () { show(i + 1); });
    setInterval(function () { if (!document.hidden) show(i + 1); }, 9000);
  });

  /* ---------- Project filter ---------- */
  var filterBar = document.querySelector(".filter-bar");
  if (filterBar) {
    filterBar.addEventListener("click", function (e) {
      var btn = e.target.closest("button[data-filter]");
      if (!btn) return;
      filterBar.querySelectorAll("button").forEach(function (b) { b.classList.remove("active"); });
      btn.classList.add("active");
      var f = btn.getAttribute("data-filter");
      document.querySelectorAll(".project[data-cat]").forEach(function (p) {
        var match = f === "all" || p.getAttribute("data-cat").split(" ").indexOf(f) !== -1;
        p.classList.toggle("hidden-by-filter", !match);
      });
    });
  }

  /* ---------- Consultation form ---------- */
  var form = document.querySelector("#consultation-form");
  if (form) {
    /* file upload labels */
    form.querySelectorAll(".upload input[type=file]").forEach(function (input) {
      input.addEventListener("change", function () {
        var box = input.closest(".upload");
        var title = box.querySelector(".u-title");
        if (input.files.length) {
          box.classList.add("has-files");
          title.textContent = input.files.length + " " + (title.getAttribute("data-selected") || "file(s) selected");
        }
      });
    });
    form.addEventListener("submit", function (e) {
      var action = form.getAttribute("action") || "";
      if (action.indexOf("YOUR_FORM_ID") !== -1) {
        /* Form backend not configured yet — graceful demo behaviour */
        e.preventDefault();
        form.querySelector(".form-body").style.display = "none";
        var ok = form.querySelector(".form-success");
        if (ok) ok.classList.add("show");
        window.scrollTo({ top: form.getBoundingClientRect().top + window.scrollY - 140, behavior: "smooth" });
      }
    });
  }

  /* ---------- Language switch: preserve current page ---------- */
  document.querySelectorAll("[data-lang-link]").forEach(function (a) {
    a.addEventListener("click", function () {
      try { localStorage.setItem("mw-lang", a.getAttribute("data-lang-link")); } catch (err) {}
    });
  });
})();
