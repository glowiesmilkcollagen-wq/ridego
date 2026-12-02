# RideGoPH Pabili — launch countdown (Nov 29 → Dec 12, 2026)

- `calendar.md` — the 15-post Facebook plan with captions.
- `images/` — the post graphics (1080×1350), `ridego-postNN.jpg` matches post NN.
- `source/` — `build.py` writes the HTML, `render.js` renders it with Playwright.
  They read the logo and app screenshots from a `src/` folder next to them
  (crops of `assets/icon.png` and `store-assets/app-store/*/iphone-6.9-*.png`).
