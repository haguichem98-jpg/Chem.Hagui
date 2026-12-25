# Chem Hagui — Portfolio & Resume

Personal website of **Chem Hagui**, Marketing Specialist based in Paris.
A portfolio, a resume and three case-study pages, in English and French. No frameworks, no build step: plain HTML, CSS and JavaScript.

| Page | What's on it |
|------|--------------|
| `index.html` — **Portfolio** | Hero, about me, key numbers and "Selected work": one card per case study with its key results |
| `work/*.html` — **Case studies** | One page each: IMI B2B lead generation, MASS Analytics multi-channel paid + MMM, Henkel/Persil online brand activation |
| `resume.html` — **Resume & Contact** | Summary, experience timeline, education, skills & toolbox, languages and a contact form (the CV is downloaded through it) |
| `fr/` | The same pages in French (EN / FR switch in the menu) |

## Features

- Calm, confident palette: warm off-white, deep slate blue accent and a soft clay highlight, with an elegant serif (Cormorant Garamond) and a clean sans (Manrope)
- English and French versions, with a language switch on every page
- Minimal motion that plays once: soft fade-and-focus reveals, word-by-word headlines, counting numbers, scroll-lit text and a hand-drawn circle around "numbers". No looping animations
- Smooth scrolling ([Lenis](https://github.com/darkroomengineering/lenis), MIT, bundled in `assets/js/vendor/`)
- Animated page transitions (curtain wipe) between pages
- Calm, CSS-only hover states (no effects that follow the mouse) and an always-visible back-to-top button
- Image lightbox for every case-study visual (click any image)
- Light / dark mode toggle (remembered per visitor, also across pages)
- Contact form (FormSubmit) with a "Download my CV" option: every "Download CV" link opens the form, and the CV downloads once the visitor has sent their name and email
- Fully responsive with a full-screen mobile menu
- Respects "reduce motion" settings and works without JavaScript

## The contact form

The form sends messages through [FormSubmit](https://formsubmit.co) to Chem's inbox — no account or server needed. The address is not shown on the pages.

> **One-time step:** the very first time someone submits the form, FormSubmit sends a
> confirmation email to that inbox. Click **Activate** in that email, and from then on every
> message arrives directly. (Tip: send yourself a test message right after publishing.)

If sending fails, the visitor sees a short message asking them to try again or write on LinkedIn.
The receiving inbox is set once, in `FORMSUBMIT_ID` at the top of the contact form code in `assets/js/main.js`. Once FormSubmit gives you an alias (a random string), put it there instead of the address.

## Files

```
index.html                 Portfolio page
resume.html                Resume + contact page
work/                      One page per case study
assets/css/style.css       All styles (design tokens at the top)
assets/js/main.js          All animations & interactions (+ French UI strings)
assets/js/vendor/lenis.min.js   Smooth-scroll library
fr/                        French pages (generated, see below)
tools/build_fr.py          Builds the French pages from the English ones
tools/set_domain.py        Changes the site address everywhere (see below)
sitemap.xml, robots.txt    For search engines (all pages, both languages)
docs/TODO.md               Steps still to do by hand
assets/img/                Images (WebP), favicon, social share image
assets/Chem_Hagui_Resume_2026.pdf   CV offered as download
```

## Publish it (GitHub Pages)

The site is served by GitHub Pages from the `main` branch (`/ (root)` folder), at
<https://haguichem98-jpg.github.io/Chem.Hagui/>. Anything merged into `main` is live within a
minute or two. (Settings → Pages on GitHub holds this setting.)

To preview locally, run `python3 -m http.server` in this folder and open <http://localhost:8000>.

## Change the site address

The full address appears in every page's header (canonical, `og:url`, `og:image`, hreflang),
in `sitemap.xml`, `robots.txt` and `tools/build_fr.py`. Change it everywhere with:

```bash
python3 tools/set_domain.py https://example.com
```

It also writes `CNAME` for a custom domain and rebuilds the French pages. Running it twice is
safe. Then set the same domain under **Settings → Pages → Custom domain** on GitHub. Details
in `docs/TODO.md`.

## Editing tips

- **Text**: everything is plain HTML in `index.html`, `resume.html` and `work/*.html`.
- **French version**: don't edit `fr/` by hand. After changing an English page, run
  `python3 tools/build_fr.py`. If you changed a sentence, the script names it so you can
  update its French translation in `tools/build_fr.py`, then run it again.
- **Colours**: change `--wine` (the slate accent), `--blush`, `--rose` (clay), `--cream` at the top of `assets/css/style.css`.
- **Numbers that count up**: `data-count="200" data-suffix="+"` (also `data-prefix`, `data-decimals`).
- **New CV**: replace `assets/Chem_Hagui_Resume_2026.pdf` (keep the name, or update the links).
