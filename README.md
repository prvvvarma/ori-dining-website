# ORI Dining — website

*Intelligence with a human touch.*

The marketing website for ORI Dining, the dining companion for premium dining.

**Private and confidential.** The companions, their artwork and all other content are the intellectual property of ORI Dining. Do not copy, share or publish any part of this repository.

## What is here

| Path | What |
|---|---|
| `index.html` | Home page |
| `for-restaurants.html` | For restaurants |
| `about.html` | About |
| `privacy.html`, `terms.html` | Drafts with highlighted placeholders, still to be completed and checked by a lawyer |
| `404.html` | Page not found |
| `site.css` | Shared styles for the subpages (the home page has its styles inline) |
| `img/` | Images, logos and companion artwork |
| `tools/` | Source used to build the pages (`make_pages.py` generates the subpages) |

## Hosting

Static site with no build step. Cloudflare serves this folder as it is (`wrangler.jsonc`); `tools/` and this README are not published (`.assetsignore`). Search engines are told not to index it until launch (`robots.txt` and the `X-Robots-Tag` header in `_headers`).

## View it locally

Plain HTML, CSS and JavaScript, with nothing to install. Open `index.html` in a browser, or serve the folder:

```bash
python -m http.server 8000
```

Then go to http://localhost:8000.

## Before going live

- Complete the placeholders in `privacy.html` and `terms.html`, and get a legal review.
- The demo form opens the visitor's email app. Connect it to a form service once the site is hosted.
