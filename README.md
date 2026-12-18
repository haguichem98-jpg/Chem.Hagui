# Chem Hagui — Portfolio & Resume

Personal website of **Chem Hagui**, Marketing Specialist based in Amsterdam.
Two pages, no frameworks, no build step: plain HTML, CSS and JavaScript.

| Page | What's on it |
|------|--------------|
| `index.html` — **Portfolio** | Hero, about me, key numbers, and three case studies (IMI B2B lead generation, MASS Analytics multi-channel paid + MMM, Henkel/Persil online brand activation) with results |
| `resume.html` — **Resume & Contact** | Summary, experience timeline, education, skills & toolbox, languages, downloadable CV and a contact form |

## Features

- Burgundy & blush design taken from the 2026 portfolio PDF, with an elegant serif (Cormorant Garamond) and a clean sans (Manrope)
- Animated page transitions (curtain wipe) between the two pages
- Scroll reveals, word-by-word headline animations, counting numbers, scroll-highlighted text, marquees, a hand-drawn circle around "Chem"
- Custom cursor, magnetic buttons, tilting cards and a floating project preview on desktop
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
assets/js/main.js          All animations & interactions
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
- **Colours**: change `--wine`, `--blush`, `--rose`, `--cream` at the top of `assets/css/style.css`.
- **Numbers that count up**: `data-count="200" data-suffix="+"` (also `data-prefix`, `data-decimals`).
- **New CV**: replace `assets/Chem_Hagui_Resume_2026.pdf` (keep the name, or update the links).
