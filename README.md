# esube.fyi

Personal site of Esube Bekele, served by GitHub Pages at https://esube.fyi/.

- The site is the files at the repository root (`index.html`, `fonts/`, brand files, `CNAME`).
- `source/` holds the content file (`site.json`), its generator (`gen.py`), site-specific styles (`extra.css`), the site build script and its blocks (`build.py`, `es.js`) and the logo set. The page builder itself is not in this repository.

Last updated December 17, 2026.

The site is deployed by `.github/workflows/pages.yml` (GitHub Actions, Node.js 24 actions) on every push to `main`.
