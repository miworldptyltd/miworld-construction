# Mi World Construction Group — Website

**Building Tomorrow. Restoring Yesterday.**

Premium bilingual (EN/TR) website for Mi World Construction Group — construction and
renovation along Türkiye's Mediterranean and Aegean coasts.

## Structure

```
├── index.html          Language gate (redirects to /en/ or /tr/ by browser language)
├── en/                 English site (19 pages)
│   ├── about/  services/  services/<11 service pages>/
│   ├── projects/  process/  why-us/  careers/  news/  contact/
├── tr/                 Turkish site (mirrored, Turkish URLs: hakkimizda/, hizmetler/…)
├── assets/
│   ├── css/main.css    The complete design system
│   ├── js/main.js      Interactions (nav, sliders, counters, form, filters)
│   └── img/            Favicon / logo
├── _src/               Site generator — edit content here, not in the HTML
│   ├── content_en.py   All English copy
│   ├── content_tr.py   All Turkish copy
│   └── build.py        Generates every page: python3 _src/build.py
├── docs/               Brand & strategy documentation
├── sitemap.xml  robots.txt  404.html
```

**To change any text:** edit `_src/content_en.py` / `_src/content_tr.py`, then run
`python3 _src/build.py`. Never edit the generated HTML directly — it will be overwritten.

**Before a production build**, set the real site URL so canonicals/sitemap are correct:
`SITE_BASE="https://<user>.github.io/<repo>/" python3 _src/build.py`

## ⚠️ Placeholders to replace before go-live

| Item | Where | Current value |
|---|---|---|
| Phone number | `_src/content_*.py → SITE["contact"]` | `+90 (532) 000 00 00` |
| WhatsApp number | same | `905320000000` |
| Office address | same | Liman Mah., Konyaaltı (placeholder) |
| Consultation form backend | `CONTACT["form"]["action"]` | `https://formspree.io/f/YOUR_FORM_ID` — create a free form at formspree.io (2 min), paste its ID, rebuild. Until then the form shows a demo success state. |
| **Projects** | `PROJECTS` in content files | Representative sample projects — **replace with real Mi World projects & photos** |
| **Testimonials** | `HOME["testimonials"]` | Sample quotes — **replace with real client quotes (with permission)** |
| **Stats** | `HOME["stats"]` and hero meta | 150+ projects, 40+ villas, 98% on-time — **confirm/adjust to real figures** |
| Careers openings | `CAREERS["jobs"]` | Sample roles |
| News articles | `NEWS["items"]` | Sample articles |

## Imagery

Photography is hot-linked from [Unsplash](https://unsplash.com/license) (free to use, no
attribution required). Image selection lives in `_src/build.py → IMAGES`. Replace with real
project photography as it becomes available — real photos of your own work will always
outperform stock.

## Publishing

Hosted from this repo via **GitHub Pages** (Settings → Pages → deploy from branch `main`, root).
The `.nojekyll` file must remain.
