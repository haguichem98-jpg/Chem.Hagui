# Chem Hagui — Portfolio & Resume

Personal website of **Chem Hagui**, Marketing Specialist based in Amsterdam.
Two pages in English and French, no frameworks, no build step: plain HTML, CSS and JavaScript.

| Page | What's on it |
|------|--------------|
| `index.html` — **Portfolio** | Hero, about me, key numbers, and three case studies (IMI B2B lead generation, MASS Analytics multi-channel paid + MMM, Henkel/Persil online brand activation) with results |
| `resume.html` — **Resume & Contact** | Summary, experience timeline, education, skills & toolbox, languages, downloadable CV and a contact form |
| `fr/index.html`, `fr/resume.html` | The same two pages in French (EN / FR switch in the menu) |

## Features

- Calm, confident palette: warm off-white, deep slate blue accent and a soft clay highlight, with an elegant serif (Cormorant Garamond) and a clean sans (Manrope)
- English and French versions, with a language switch on every page
- Minimal motion that plays once: soft fade-and-focus reveals, word-by-word headlines, counting numbers, scroll-lit text and a hand-drawn circle around "Chem". No looping animations
- Smooth scrolling ([Lenis](https://github.com/darkroomengineering/lenis), MIT, bundled in `assets/js/vendor/`)
- Animated page transitions (curtain wipe) between pages
- High-contrast custom cursor (inverts whatever is under it), magnetic buttons, tilting cards and a floating project preview on desktop
- Image lightbox for every case-study visual (click any image)
- Light / dark mode toggle (remembered per visitor)
- Fully responsive with a full-screen mobile menu
- Respects "reduce motion" settings and works without JavaScript

## The contact form

The form sends messages through [FormSubmit](https://formsubmit.co) to `haguichem98@gmail.com` — no account or server needed.

> **One-time step:** the very first time someone submits the form, FormSubmit sends a
> confirmation email to that inbox. Click **Activate** in that email, and from then on every
> message arrives directly. (Tip: send yourself a test message right after publishing.)

If the service can't be reached, the visitor is offered a pre-filled email instead, so no message is lost.
To change the receiving address, edit `data-inbox="…"` on the `<form>` in `resume.html`.

## Files

```
index.html                 Portfolio page
resume.html                Resume + contact page
assets/css/style.css       All styles (design tokens at the top)
assets/js/main.js          All animations & interactions (+ French UI strings)
assets/js/vendor/lenis.min.js   Smooth-scroll library
fr/                        French pages (generated, see below)
tools/build_fr.py          Builds the French pages from the English ones
assets/img/                Images (WebP), favicon, social share image
assets/Chem_Hagui_Resume_2026.pdf   CV offered as download
star-catcher/              The earlier Star Catcher mini-game (still playable)
sw.js                      Retires the game's old root service worker
```

## Publish it (GitHub Pages)

1. On GitHub, open the repo → **Settings** → **Pages**
2. Under "Branch", choose the branch with the site and the `/ (root)` folder, then **Save**
3. After a minute, your site is live at the link GitHub shows

To preview locally, run `python3 -m http.server` in this folder and open <http://localhost:8000>.

## Editing tips

- **Text**: everything is plain HTML in `index.html` and `resume.html`.
- **French version**: don't edit `fr/` by hand. After changing an English page, run
  `python3 tools/build_fr.py`. If you changed a sentence, the script names it so you can
  update its French translation in `tools/build_fr.py`, then run it again.
- **Colours**: change `--wine` (the slate accent), `--blush`, `--rose` (clay), `--cream` at the top of `assets/css/style.css`.
- **Numbers that count up**: `data-count="200" data-suffix="+"` (also `data-prefix`, `data-decimals`).
- **New CV**: replace `assets/Chem_Hagui_Resume_2026.pdf` (keep the name, or update the links).
