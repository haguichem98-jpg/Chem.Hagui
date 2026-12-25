/* ==========================================================================
   Chem Hagui — interactions & motion
   No dependencies. Everything degrades gracefully without JS or with
   "reduce motion" turned on.
   ========================================================================== */
(() => {
  "use strict";

  const html = document.documentElement;
  const $ = (s, root = document) => root.querySelector(s);
  const $$ = (s, root = document) => Array.from(root.querySelectorAll(s));
  const reduceMotion = window.matchMedia("(prefers-reduced-motion: reduce)").matches;
  const clamp = (v, min, max) => Math.min(max, Math.max(min, v));

  html.classList.remove("no-js");
  html.classList.add("js");

  /* ---------------------------------------------------------------------
     Language: the page's <html lang> picks the interface strings
     --------------------------------------------------------------------- */
  const FR = (html.lang || "en").toLowerCase().startsWith("fr");
  const T = FR
    ? {
        copied: "Copié dans le presse-papiers ✓",
        name: "Merci d'indiquer votre nom.",
        email: "Merci d'indiquer une adresse e-mail valide.",
        message: "Encore quelques mots, s'il vous plaît (10 caractères minimum).",
        thanks: (n) => `Merci, ${n} !`,
        failed: (href) =>
          `Le message n'a pas pu être envoyé pour le moment. <a href="${href}">Envoyez-le plutôt par e-mail</a> — votre texte est déjà rempli.`,
        subject: (r, n) => `Contact portfolio — ${r} — ${n}`,
        mailSubject: (r, n) => `[${r}] Message de ${n}`,
        general: "Général",
        msgRequired: "Votre message *",
        msgOptional: "Votre message (facultatif)",
        cvMessage: "A téléchargé votre CV depuis le site.",
        cvSent: (href) => `Le téléchargement de votre CV a commencé. S'il ne démarre pas, <a href="${href}" download>cliquez ici</a>.`,
        cvFailed: (href) => `La demande n'a pas pu être envoyée pour le moment, mais voici le CV : <a href="${href}" download>télécharger le CV</a>.`,
        enlarge: "Cliquer pour agrandir",
        preview: "Aperçu de l'image",
        closePreview: "Fermer l'aperçu",
        locale: "fr-FR",
      }
    : {
        copied: "Copied to clipboard ✓",
        name: "Please tell me your name.",
        email: "Please enter a valid email address.",
        message: "A few more words, please (at least 10 characters).",
        thanks: (n) => `Thank you, ${n}!`,
        failed: (href) =>
          `The message couldn't be sent right now. <a href="${href}">Send it by email instead</a> — your text is already filled in.`,
        subject: (r, n) => `Portfolio contact — ${r} — ${n}`,
        mailSubject: (r, n) => `[${r}] Message from ${n}`,
        general: "General",
        msgRequired: "Your message *",
        msgOptional: "Your message (optional)",
        cvMessage: "Downloaded your CV from the website.",
        cvSent: (href) => `Your CV download has started. If it doesn't, <a href="${href}" download>click here</a>.`,
        cvFailed: (href) => `The request couldn't be sent right now, but here is the CV: <a href="${href}" download>download the CV</a>.`,
        enlarge: "Click to enlarge",
        preview: "Image preview",
        closePreview: "Close preview",
        locale: "en-GB",
      };

  /* An old game on this site installed offline helpers (service workers)
     and saved copies of itself, at the site root and in /star-catcher/.
     The site needs neither: remove any helper whose scope is inside this
     site, and its saved copies, so returning visitors get the live pages. */
  try {
    if ("serviceWorker" in navigator) {
      // the stylesheet sits at <site root>/assets/css/style.css on every page
      const css = document.querySelector('link[rel="stylesheet"][href$="assets/css/style.css"]');
      const siteRoot = new URL("../../", css ? css.href : location.href).href;
      navigator.serviceWorker.getRegistrations().then((regs) =>
        regs.forEach((reg) => {
          if (reg.scope.startsWith(siteRoot)) reg.unregister();
        })
      ).catch(() => {});
    }
    if ("caches" in window) {
      caches.keys().then((keys) =>
        keys.filter((k) => /^star-catcher-v\d+$/.test(k)).forEach((k) => caches.delete(k))
      ).catch(() => {});
    }
  } catch (e) {}

  /* ---------------------------------------------------------------------
     Theme (light / dark) — initial value is set inline in <head>
     --------------------------------------------------------------------- */
  // The saved choice lives in localStorage and, as a fallback for browsers or
  // embeds that block storage, in window.name (kept across same-tab page loads).
  const savedTheme = () => {
    let t = null;
    try { t = localStorage.getItem("theme"); } catch (e) {}
    if (t !== "dark" && t !== "light") {
      const m = /(?:^|;)theme=(dark|light)/.exec(window.name || "");
      t = m && m[1];
    }
    return t;
  };
  const systemTheme = () =>
    window.matchMedia && matchMedia("(prefers-color-scheme: dark)").matches ? "dark" : "light";
  const applyTheme = (t) => {
    html.dataset.theme = t;
    const meta = $('meta[name="theme-color"]');
    if (meta) meta.content = t === "dark" ? "#11151b" : "#f6f4ef";
    $$("[data-theme-toggle]").forEach((b) => b.setAttribute("aria-pressed", t === "dark" ? "true" : "false"));
  };
  const saveTheme = (t) => {
    try { localStorage.setItem("theme", t); } catch (e) {}
    try { window.name = (window.name || "").replace(/(?:^|;)theme=(dark|light)/, "") + ";theme=" + t; } catch (e) {}
  };
  applyTheme(savedTheme() || systemTheme());
  $$("[data-theme-toggle]").forEach((btn) =>
    btn.addEventListener("click", () => {
      const next = html.dataset.theme === "dark" ? "light" : "dark";
      applyTheme(next);
      saveTheme(next);
    })
  );
  // Back/forward cache restores the page as it was: re-read the saved choice.
  window.addEventListener("pageshow", () => applyTheme(savedTheme() || systemTheme()));
  // Another tab changed the theme.
  window.addEventListener("storage", (e) => {
    if (e.key === "theme" && (e.newValue === "dark" || e.newValue === "light")) applyTheme(e.newValue);
  });
  // Follow the system setting while the visitor has not chosen.
  if (window.matchMedia) {
    const mq = matchMedia("(prefers-color-scheme: dark)");
    const onChange = () => { if (!savedTheme()) applyTheme(systemTheme()); };
    if (mq.addEventListener) mq.addEventListener("change", onChange);
  }

  /* ---------------------------------------------------------------------
     Split text into words for staggered reveals
     --------------------------------------------------------------------- */
  function splitWords(el) {
    let i = 0;
    const walk = (node) => {
      Array.from(node.childNodes).forEach((child) => {
        if (child.nodeType === 3) {
          const parts = child.textContent.split(/(\s+)/);
          const frag = document.createDocumentFragment();
          parts.forEach((part) => {
            if (!part) return;
            if (/^\s+$/.test(part)) {
              frag.appendChild(document.createTextNode(" "));
              return;
            }
            const w = document.createElement("span");
            w.className = "w";
            const inner = document.createElement("span");
            inner.textContent = part;
            inner.style.setProperty("--i", i++);
            w.appendChild(inner);
            frag.appendChild(w);
          });
          child.replaceWith(frag);
        } else if (child.nodeType === 1 && child.tagName !== "svg" && child.tagName !== "BR") {
          walk(child);
        }
      });
    };
    walk(el);
    el.classList.add("split");
  }
  $$("[data-split]").forEach(splitWords);

  /* Highlight-on-scroll paragraphs */
  const highlightEls = $$("[data-highlight]");
  highlightEls.forEach((el) => {
    const walk = (node) => {
      Array.from(node.childNodes).forEach((child) => {
        if (child.nodeType === 3) {
          const frag = document.createDocumentFragment();
          child.textContent.split(/(\s+)/).forEach((part) => {
            if (!part) return;
            if (/^\s+$/.test(part)) return frag.appendChild(document.createTextNode(" "));
            const s = document.createElement("span");
            s.className = "hw";
            s.textContent = part;
            frag.appendChild(s);
          });
          child.replaceWith(frag);
        } else if (child.nodeType === 1) walk(child);
      });
    };
    walk(el);
    el.classList.add("highlight");
    el._words = $$(".hw", el);
  });

  /* ---------------------------------------------------------------------
     Page transitions (curtain)
     --------------------------------------------------------------------- */
  const curtain = $(".curtain");
  const curtainLabel = curtain && $(".curtain__label span", curtain);

  function reveal() {
    html.classList.add("is-loaded");
    html.classList.remove("is-leaving");
    // Start the reveals on the next frame, while the curtain lifts away.
    requestAnimationFrame(() => {
      html.classList.add("is-ready");
      startObservers();
    });
  }

  let started = false;
  function boot() {
    if (started) return;
    started = true;
    const fontsReady = document.fonts && document.fonts.ready ? document.fonts.ready : Promise.resolve();
    // Show the page as soon as the fonts are in (or after 800 ms at most).
    Promise.race([fontsReady, new Promise((r) => setTimeout(r, 800))]).then(reveal);
  }
  if (document.readyState === "loading") document.addEventListener("DOMContentLoaded", boot);
  else boot();

  // Returning with the back button (bfcache) — make sure the page is visible
  window.addEventListener("pageshow", (e) => {
    if (e.persisted) {
      curtain && curtain.classList.remove("curtain--prep");
      reveal();
    }
  });

  document.addEventListener("click", (e) => {
    const a = e.target.closest("a");
    if (!a || !curtain) return;
    if (e.defaultPrevented || e.button !== 0 || e.metaKey || e.ctrlKey || e.shiftKey || e.altKey) return;
    if (a.target === "_blank" || a.hasAttribute("download")) return;
    const href = a.getAttribute("href");
    if (!href || href.startsWith("#") || href.startsWith("mailto:") || href.startsWith("tel:")) return;
    const url = new URL(a.href, location.href);
    if (url.origin !== location.origin) return;
    // same page + hash → let the browser scroll
    if (url.pathname === location.pathname && url.hash) return;
    e.preventDefault();
    closeMenu();
    if (curtainLabel) curtainLabel.textContent = a.dataset.transition || "Chem Hagui";
    if (reduceMotion) {
      location.href = url.href;
      return;
    }
    curtain.classList.add("curtain--prep");
    html.classList.remove("is-loaded");
    void curtain.offsetWidth; // reflow
    html.classList.add("is-leaving");
    curtain.classList.remove("curtain--prep");
    setTimeout(() => (location.href = url.href), 300);
  });

  /* ---------------------------------------------------------------------
     Reveal on scroll + counters
     --------------------------------------------------------------------- */
  function animateCount(el) {
    const target = parseFloat(el.dataset.count);
    const decimals = parseInt(el.dataset.decimals || "0", 10);
    const prefix = el.dataset.prefix || "";
    const suffix = el.dataset.suffix || "";
    const fmt = (v) => prefix + v.toFixed(decimals) + suffix;
    if (reduceMotion) {
      el.textContent = fmt(target);
      return;
    }
    const dur = 1900;
    const t0 = performance.now();
    const tick = (now) => {
      const p = clamp((now - t0) / dur, 0, 1);
      const eased = p === 1 ? 1 : 1 - Math.pow(2, -10 * p);
      el.textContent = fmt(target * eased);
      if (p < 1) requestAnimationFrame(tick);
    };
    requestAnimationFrame(tick);
  }

  // counters start from zero and count up when they scroll into view
  if ("IntersectionObserver" in window && !reduceMotion) {
    $$("[data-count]").forEach((el) => {
      const d = parseInt(el.dataset.decimals || "0", 10);
      el.textContent = (el.dataset.prefix || "") + (0).toFixed(d) + (el.dataset.suffix || "");
    });
  }

  function startObservers() {
    if (!("IntersectionObserver" in window)) {
      $$("[data-reveal], [data-split], .job").forEach((el) => el.classList.add("is-in"));
      $$("[data-count]").forEach(animateCount);
      return;
    }
    const io = new IntersectionObserver(
      (entries) => {
        entries.forEach((entry) => {
          if (!entry.isIntersecting) return;
          const el = entry.target;
          el.classList.add("is-in");
          if (el.dataset.count) animateCount(el);
          io.unobserve(el);
        });
      },
      { threshold: 0.12, rootMargin: "0px 0px -6% 0px" }
    );
    $$("[data-reveal], [data-split], [data-count], .job").forEach((el) => io.observe(el));

    // auto-stagger children of [data-stagger]
    $$("[data-stagger]").forEach((group) => {
      const step = parseFloat(group.dataset.stagger) || 0.08;
      $$(":scope > [data-reveal]", group).forEach((child, i) => child.style.setProperty("--d", `${i * step}s`));
    });
  }

  /* ---------------------------------------------------------------------
     Scroll-linked effects (one rAF loop)
     --------------------------------------------------------------------- */
  /* Smooth, inertial scrolling (Lenis, self-hosted in assets/js/vendor) */
  let lenis = null;
  if (!reduceMotion && typeof window.Lenis === "function") {
    try {
      lenis = new window.Lenis({ duration: 1.15, easing: (t) => 1 - Math.pow(1 - t, 4), smoothWheel: true });
      const loop = (time) => {
        lenis.raf(time);
        requestAnimationFrame(loop);
      };
      requestAnimationFrame(loop);
      // in-page links glide to their section
      document.addEventListener("click", (e) => {
        const a = e.target.closest('a[href*="#"]');
        if (!a || e.defaultPrevented) return;
        const url = new URL(a.href, location.href);
        if (url.pathname !== location.pathname || !url.hash) return;
        const target = url.hash === "#main" ? 0 : document.getElementById(decodeURIComponent(url.hash.slice(1)));
        if (target === null) return;
        e.preventDefault();
        html.classList.remove("menu-open");
        lenis.scrollTo(target, { offset: target === 0 ? 0 : -90 });
        history.replaceState(null, "", url.hash);
      });
      // arriving from the other page with a #section
      if (location.hash) {
        const t = document.getElementById(decodeURIComponent(location.hash.slice(1)));
        if (t) setTimeout(() => lenis.scrollTo(t, { offset: -90, immediate: true }), 60);
      }
    } catch (e) {
      lenis = null;
    }
  }

  // Back-to-top button: use Lenis when it runs, so the two never fight
  const toTop = $("[data-back-to-top]");
  if (toTop) {
    toTop.addEventListener("click", () => {
      if (lenis) lenis.scrollTo(0);
      else window.scrollTo({ top: 0, behavior: reduceMotion ? "instant" : "smooth" });
    });
  }

  const rings = $$(".oval__ring");
  const progress = $(".progress");
  const nav = $(".nav");
  const parallaxEls = $$("[data-parallax]");
  const timeline = $(".timeline");
  var lastY = window.scrollY;
  var ticking = false;

  function onScroll() {
    const y = window.scrollY;
    const vh = window.innerHeight;
    const max = document.documentElement.scrollHeight - vh;

    if (progress) progress.style.transform = `scaleX(${max > 0 ? y / max : 0})`;

    if (nav && !html.classList.contains("menu-open")) {
      if (y > 220 && y > lastY + 4) nav.classList.add("is-hidden");
      else if (y < lastY - 4 || y < 220) nav.classList.remove("is-hidden");
    }
    lastY = y;

    if (!reduceMotion) {
      parallaxEls.forEach((el) => {
        const r = el.getBoundingClientRect();
        if (r.bottom < -200 || r.top > vh + 200) return;
        const speed = parseFloat(el.dataset.parallax) || 0.1;
        const center = r.top + r.height / 2 - vh / 2;
        el.style.transform = `translate3d(0, ${(-center * speed).toFixed(1)}px, 0)`;
      });
    }

    highlightEls.forEach((el) => {
      const r = el.getBoundingClientRect();
      const p = clamp((vh * 0.85 - r.top) / (r.height + vh * 0.25), 0, 1);
      const n = Math.round(p * el._words.length);
      el._words.forEach((w, i) => w.classList.toggle("on", i < n));
    });

    rings.forEach((r) => r.style.setProperty("--rot", `${(y * 0.12) % 360}deg`));

    if (timeline) {
      const r = timeline.getBoundingClientRect();
      const p = clamp((vh * 0.6 - r.top) / r.height, 0, 1);
      timeline.style.setProperty("--p", p.toFixed(3));
      const line = $(".timeline__line i", timeline);
      if (line) line.style.transform = `scaleY(${p})`;
    }
    ticking = false;
  }
  window.addEventListener(
    "scroll",
    () => {
      if (!ticking) {
        ticking = true;
        requestAnimationFrame(onScroll);
      }
    },
    { passive: true }
  );
  window.addEventListener("resize", onScroll);
  onScroll();

  /* ---------------------------------------------------------------------
     Navigation: active-section pill, mobile menu
     --------------------------------------------------------------------- */
  const links = $(".nav__links");
  const pill = $(".nav__pill");
  function movePill(target) {
    if (!pill || !target) return;
    // when the pill was hidden, place it without sliding in from the side
    const appearing = pill.style.opacity !== "1";
    if (appearing) pill.style.transition = "opacity 0.3s";
    pill.style.width = `${target.offsetWidth}px`;
    pill.style.transform = `translateX(${target.offsetLeft}px)`;
    pill.style.opacity = "1";
    if (appearing) {
      void pill.offsetWidth; // apply the position before transitions return
      pill.style.transition = "";
    }
  }
  if (links && pill) {
    // A link marked active in the markup (e.g. "Work" on a case page) starts highlighted.
    const preset = $(".nav__link.is-active", links);
    if (preset) {
      const place = () => movePill(preset);
      (document.fonts && document.fonts.ready ? document.fonts.ready : Promise.resolve()).then(place);
      window.addEventListener("resize", place);
    }
  }
  // Highlight the link of the section under a line 40% down the screen, and
  // nothing when no linked section is there (e.g. the hero at the top).
  // Pages without in-page links (case studies) keep the link marked in the markup.
  const sectionLinks = $$('.nav__link[href^="#"]');
  const linked = sectionLinks
    .map((l) => [document.getElementById(decodeURIComponent(l.getAttribute("href").slice(1))), l])
    .filter(([sec]) => sec);
  if (linked.length) {
    let current = null;
    let queued = 0;
    const update = (force) => {
      queued = 0;
      const line = window.innerHeight * 0.4;
      let next = null;
      linked.forEach(([sec, l]) => {
        const r = sec.getBoundingClientRect();
        if (r.top <= line && r.bottom > line) next = l;
      });
      if (next === current && force !== true) return;
      current = next;
      sectionLinks.forEach((l) => {
        l.classList.toggle("is-active", l === next);
        if (l === next) l.setAttribute("aria-current", "true");
        else l.removeAttribute("aria-current");
      });
      if (next) movePill(next);
      else if (pill) pill.style.opacity = "0";
    };
    const queue = () => {
      if (!queued) queued = requestAnimationFrame(update);
    };
    window.addEventListener("scroll", queue, { passive: true });
    window.addEventListener("resize", () => update(true));
    (document.fonts && document.fonts.ready ? document.fonts.ready : Promise.resolve()).then(() => update(true));
    update(true);
  }

  const burger = $(".burger");
  function closeMenu() {
    html.classList.remove("menu-open");
    burger && burger.setAttribute("aria-expanded", "false");
  }
  if (burger) {
    burger.addEventListener("click", () => {
      const open = html.classList.toggle("menu-open");
      burger.setAttribute("aria-expanded", String(open));
      if (open) nav && nav.classList.remove("is-hidden");
    });
    $$(".mobile-menu a").forEach((a) => a.addEventListener("click", closeMenu));
    document.addEventListener("keydown", (e) => e.key === "Escape" && closeMenu());
  }

  /* ---------------------------------------------------------------------
     Lightbox
     --------------------------------------------------------------------- */
  const zoomables = $$(".zoomable");
  if (zoomables.length) {
    // The image is shown at its natural size, centred; when it is larger than
    // the screen the stage scrolls (wheel, touch, arrow keys) or pans by drag.
    const lb = document.createElement("div");
    lb.className = "lightbox";
    lb.setAttribute("role", "dialog");
    lb.setAttribute("aria-modal", "true");
    lb.setAttribute("aria-label", T.preview);
    lb.innerHTML =
      `<button class="lightbox__close" type="button" aria-label="${T.closePreview}"><svg viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2" aria-hidden="true"><path d="M6 6l12 12M18 6L6 18"/></svg></button>` +
      '<div class="lightbox__stage" tabindex="0" data-lenis-prevent><img alt=""></div><p class="lightbox__cap"></p>';
    document.body.appendChild(lb);
    const stage = $(".lightbox__stage", lb);
    const img = $("img", stage);
    const cap = $(".lightbox__cap", lb);
    const closeBtn = $(".lightbox__close", lb);
    let lastFocus = null;

    const fitState = () => {
      const big = stage.scrollWidth > stage.clientWidth + 1 || stage.scrollHeight > stage.clientHeight + 1;
      stage.classList.toggle("is-pannable", big);
      if (big) {
        // start centred on the image
        stage.scrollLeft = (stage.scrollWidth - stage.clientWidth) / 2;
        stage.scrollTop = (stage.scrollHeight - stage.clientHeight) / 2;
      }
    };
    const close = () => {
      if (!lb.classList.contains("is-open")) return;
      lb.classList.remove("is-open");
      document.body.style.overflow = "";
      lenis && lenis.start();
      lastFocus && lastFocus.focus();
    };
    zoomables.forEach((el) => {
      el.setAttribute("tabindex", "0");
      el.setAttribute("role", "button");
      el.setAttribute("aria-haspopup", "dialog");
      const hint = document.createElement("span");
      hint.className = "zoom-hint";
      hint.setAttribute("aria-hidden", "true");
      hint.innerHTML = `<svg viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2" stroke-linecap="round"><circle cx="11" cy="11" r="7"/><path d="M21 21l-5-5M11 8v6M8 11h6"/></svg>${T.enlarge}`;
      el.appendChild(hint);
      const open = () => {
        const src = el.dataset.full || $("img", el)?.currentSrc || $("img", el)?.src || el.src;
        const alt = $("img", el)?.alt || el.alt || "";
        img.alt = alt;
        cap.textContent = alt;
        lastFocus = el;
        stage.classList.remove("is-pannable");
        img.onload = fitState;
        img.src = src;
        if (img.complete && img.naturalWidth) requestAnimationFrame(fitState);
        lb.classList.add("is-open");
        document.body.style.overflow = "hidden";
        lenis && lenis.stop();
        void lb.offsetWidth; // apply the open state before moving focus
        closeBtn.focus();
      };
      el.addEventListener("click", open);
      el.addEventListener("keydown", (e) => {
        if (e.key === "Enter" || e.key === " ") {
          e.preventDefault();
          open();
        }
      });
    });
    closeBtn.addEventListener("click", close);

    // Drag to pan with a mouse; a click on the dark backdrop closes.
    let drag = null;
    stage.addEventListener("pointerdown", (e) => {
      if (e.pointerType !== "mouse" || e.button !== 0) return;
      drag = { x: e.clientX, y: e.clientY, sl: stage.scrollLeft, st: stage.scrollTop, moved: false };
    });
    window.addEventListener("pointermove", (e) => {
      if (!drag) return;
      const dx = e.clientX - drag.x, dy = e.clientY - drag.y;
      if (Math.abs(dx) + Math.abs(dy) > 4) drag.moved = true;
      if (drag.moved && stage.classList.contains("is-pannable")) {
        stage.classList.add("is-dragging");
        stage.scrollLeft = drag.sl - dx;
        stage.scrollTop = drag.st - dy;
      }
    });
    window.addEventListener("pointerup", () => setTimeout(() => { drag = null; stage.classList.remove("is-dragging"); }, 0));
    stage.addEventListener("click", (e) => {
      if (drag && drag.moved) return;
      if (e.target !== img) close();
    });
    window.addEventListener("resize", () => lb.classList.contains("is-open") && fitState());

    // Keyboard: Esc closes, Tab stays inside the dialog, arrows scroll the stage.
    lb.addEventListener("keydown", (e) => {
      if (e.key === "Tab") {
        const items = [closeBtn, stage];
        const i = items.indexOf(document.activeElement);
        e.preventDefault();
        items[(i + (e.shiftKey ? items.length - 1 : 1)) % items.length].focus();
      }
    });
    document.addEventListener("keydown", (e) => e.key === "Escape" && close());
  }

  /* ---------------------------------------------------------------------
     Small utilities: clock, year, copy, toast
     --------------------------------------------------------------------- */
  $$("[data-year]").forEach((el) => (el.textContent = new Date().getFullYear()));

  const clocks = $$("[data-clock]");
  if (clocks.length) {
    const fmt = new Intl.DateTimeFormat(T.locale, { timeZone: "Europe/Amsterdam", hour: "2-digit", minute: "2-digit" });
    const tick = () => clocks.forEach((c) => (c.textContent = fmt.format(new Date())));
    tick();
    setInterval(tick, 15000);
  }

  let toastEl;
  function toast(msg) {
    if (!toastEl) {
      toastEl = document.createElement("div");
      toastEl.className = "toast";
      toastEl.setAttribute("role", "status");
      document.body.appendChild(toastEl);
    }
    toastEl.textContent = msg;
    toastEl.classList.add("is-on");
    clearTimeout(toastEl._t);
    toastEl._t = setTimeout(() => toastEl.classList.remove("is-on"), 2200);
  }

  $$("[data-copy]").forEach((btn) =>
    btn.addEventListener("click", async (e) => {
      e.preventDefault();
      const text = btn.dataset.copy;
      try {
        await navigator.clipboard.writeText(text);
      } catch (err) {
        const ta = document.createElement("textarea");
        ta.value = text;
        document.body.appendChild(ta);
        ta.select();
        document.execCommand("copy");
        ta.remove();
      }
      btn.classList.add("is-copied");
      toast(T.copied);
      setTimeout(() => btn.classList.remove("is-copied"), 1800);
    })
  );

  /* ---------------------------------------------------------------------
     Contact form
     Sends through FormSubmit (https://formsubmit.co), which forwards the
     message to the inbox below. If that service is unreachable, the visitor
     is offered a pre-filled email instead, so no message is lost.
     --------------------------------------------------------------------- */
  const form = $("#contact-form");
  if (form) {
    const inbox = form.dataset.inbox;
    /* "Download my CV": the CV links on every page open this form with that
       reason picked; after the form is sent, the CV downloads. */
    const cvUrl = form.dataset.cv;
    const cvRadio = form.querySelector('input[name="reason"][value="CV download"]');
    const cvNote = $(".form__cvnote", form);
    const msgLabel = $('label[for="f-message"]', form);
    const successText = $(".form__success p", form.parentElement);
    const successDefault = successText ? successText.innerHTML : "";
    const isCv = () => !!(cvRadio && cvRadio.checked);
    const syncCv = () => {
      const cv = isCv();
      if (cvNote) cvNote.hidden = !cv;
      if (msgLabel) msgLabel.textContent = cv ? T.msgOptional : T.msgRequired;
      form.elements.message.required = !cv;
      const wrap = form.elements.message.closest(".field");
      if (cv && !form.elements.message.value.trim()) {
        wrap.classList.remove("is-invalid");
        $(".field__err", wrap).textContent = "";
      }
    };
    const pickCv = () => {
      if (!cvRadio) return;
      cvRadio.checked = true;
      syncCv();
    };
    form.addEventListener("change", (e) => e.target.name === "reason" && syncCv());
    $$("[data-cv-request]").forEach((a) => a.addEventListener("click", pickCv));
    if (new URLSearchParams(location.search).get("request") === "cv") pickCv();
    const startCvDownload = () => {
      const a = document.createElement("a");
      a.href = cvUrl;
      a.download = "";
      document.body.appendChild(a);
      a.click();
      a.remove();
    };
    const status = $(".form__status", form.parentElement);
    const fields = {
      name: { el: form.elements.name, test: (v) => v.trim().length >= 2, msg: T.name },
      email: {
        el: form.elements.email,
        test: (v) => /^[^\s@]+@[^\s@]+\.[^\s@]{2,}$/.test(v.trim()),
        msg: T.email,
      },
      message: {
        el: form.elements.message,
        // optional when the visitor only wants the CV
        test: (v) => (isCv() && !v.trim()) || v.trim().length >= 10,
        msg: T.message,
      },
    };
    const validate = (key) => {
      const f = fields[key];
      const ok = f.test(f.el.value);
      const wrap = f.el.closest(".field");
      wrap.classList.toggle("is-invalid", !ok);
      $(".field__err", wrap).textContent = ok ? "" : f.msg;
      return ok;
    };
    Object.keys(fields).forEach((k) => {
      fields[k].el.addEventListener("blur", () => fields[k].el.value && validate(k));
      fields[k].el.addEventListener("input", () => {
        if (fields[k].el.closest(".field").classList.contains("is-invalid")) validate(k);
      });
    });
    const counter = $(".field__count", form);
    const msgEl = form.elements.message;
    if (counter) {
      const max = msgEl.maxLength > 0 ? msgEl.maxLength : 2000;
      const upd = () => (counter.textContent = `${msgEl.value.length} / ${max}`);
      msgEl.addEventListener("input", upd);
      upd();
    }

    const mailtoFallback = (data) => {
      const body = `${data.message}\n\n— ${data.name}${data.company ? ", " + data.company : ""}\n${data.email}`;
      return `mailto:${inbox}?subject=${encodeURIComponent(T.mailSubject(data.reason, data.name))}&body=${encodeURIComponent(body)}`;
    };

    form.addEventListener("submit", async (e) => {
      e.preventDefault();
      status.className = "form__status";
      status.textContent = "";
      const okAll = Object.keys(fields).map(validate).every(Boolean);
      if (!okAll) {
        const firstBad = $(".field.is-invalid input, .field.is-invalid textarea", form);
        firstBad && firstBad.focus();
        return;
      }
      if (form.elements._honey && form.elements._honey.value) return; // bot

      const data = {
        name: form.elements.name.value.trim(),
        email: form.elements.email.value.trim(),
        company: form.elements.company.value.trim(),
        reason: (form.querySelector('input[name="reason"]:checked') || {}).value || T.general,
        message: form.elements.message.value.trim(),
      };
      const wantsCv = isCv();
      if (wantsCv && !data.message) data.message = T.cvMessage;

      form.classList.add("is-sending");
      try {
        const res = await fetch(`https://formsubmit.co/ajax/${encodeURIComponent(inbox)}`, {
          method: "POST",
          headers: { "Content-Type": "application/json", Accept: "application/json" },
          body: JSON.stringify({
            ...data,
            _subject: T.subject(data.reason, data.name),
            _replyto: data.email,
            _template: "table",
            _captcha: "false",
          }),
        });
        const json = await res.json().catch(() => ({}));
        if (!res.ok || json.success === "false" || json.success === false) throw new Error(json.message || "Failed");
        form.classList.remove("is-sending");
        form.closest(".form").classList.add("is-sent");
        $(".form__success h3", form.closest(".form")).textContent = T.thanks(data.name.split(" ")[0]);
        if (successText) successText.innerHTML = wantsCv ? T.cvSent(cvUrl) : successDefault;
        if (wantsCv) startCvDownload();
        form.reset();
        syncCv();
        counter && (counter.textContent = `0 / ${msgEl.maxLength > 0 ? msgEl.maxLength : 2000}`);
      } catch (err) {
        form.classList.remove("is-sending");
        status.className = "form__status is-error";
        // never leave someone who asked for the CV without it
        status.innerHTML = wantsCv ? T.cvFailed(cvUrl) : T.failed(mailtoFallback(data));
      }
    });

    const again = $("[data-form-again]");
    again &&
      again.addEventListener("click", () => {
        form.closest(".form").classList.remove("is-sent");
        form.elements.name.focus();
      });
  }
})();
