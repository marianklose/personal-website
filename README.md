## My personal website

This repo hosts content of my personal website.

## Publishing

Render the site with Quarto as usual. The HTML files in `_site` work as local
previews. Run `python prepare_hosting.py` before using the Firebase Hosting
emulator. The script creates a disposable `_hosting` directory with clean
URLs for pages, links, citations, search, listings and the sitemap.

`firebase deploy --only hosting` runs the same script automatically. The 301
redirects in `firebase.json` map the original HTML paths to public URLs.
New posts under `posts/<slug>/index.qmd` use the existing post rule.
