<p align="center">
  <picture>
    <source media="(prefers-color-scheme: dark)" srcset="assets/lockup/svg/lockup-single-white.svg">
    <img src="assets/lockup/svg/lockup-single-navy.svg" width="420" alt="htun teza, the wordmark with the logo duck">
  </picture>
</p>

<h1 align="center">house-style</h1>

<p align="center">The identity guide of Htun Teza: marks, colour, type, layout and use.</p>

<p align="center">
  <a href="guide/01-introduction.md"><img src="https://img.shields.io/badge/guide-11%20chapters-00205B" alt="Guide: 11 chapters"></a>
  <a href="LICENSE"><img src="https://img.shields.io/badge/marks-all%20rights%20reserved-00205B" alt="Marks: all rights reserved"></a>
  <a href="LICENSE"><img src="https://img.shields.io/badge/text%20%26%20mascot-CC%20BY%204.0-00205B" alt="Text and mascot: CC BY 4.0"></a>
  <a href="LICENSE"><img src="https://img.shields.io/badge/code-MIT-00205B" alt="Code: MIT"></a>
  <a href="tools/STAMP.md"><img src="https://img.shields.io/badge/change%20signal-stamp%2F1-00205B" alt="Change signal: stamp/1"></a>
  <a href="https://htunteza.com"><img src="https://img.shields.io/badge/site-htunteza.com-FFDC00?labelColor=00205B" alt="Site: htunteza.com"></a>
  <a href="https://github.com/finerbrighterlighter/house-style/commits"><img src="https://img.shields.io/github/last-commit/finerbrighterlighter/house-style" alt="Last commit"></a>
</p>

---

This repository is the identity manual of Htun Teza, a clinical epidemiology and data science researcher.
It tells you which mark to use, where to use it, and how to use it.
It also holds the approved files for download.

## Contents

| Chapter | Topic |
|---|---|
| [1. Introduction](guide/01-introduction.md) | Purpose, the two tiers, principles, which mark to use |
| [2. Wordmark](guide/02-wordmark.md) | The lead mark: forms, clear space, sizes, misuse |
| [3. Logo duck and lockup](guide/03-logo.md) | The symbol, and the duck + wordmark signature |
| [4. Colour](guide/04-colour.md) | Palette, allowed pairs, light and dark web pages, chart palette |
| [5. Typography](guide/05-typography.md) | Typefaces, fallbacks, name forms |
| [6. Layout](guide/06-layout.md) | Grid, placement by medium, templates |
| [7. Co-branding](guide/07-co-branding.md) | Rules next to institution logos |
| [8. Mascot](guide/08-mascot.md) | The personal mark and where it is allowed |
| [9. Name and voice](guide/09-name-and-voice.md) | Name forms and writing tone |
| [10. Downloads](guide/10-downloads.md) | File index and licences |
| [11. Applications](guide/11-applications.md) | Mockups: CV, card, slides, GitHub, email signature |

## At a glance

| Lockup (full signature) | Wordmark (short form) | Logo duck (symbol) | Mascot (personal) |
|---|---|---|---|
| <img src="assets/lockup/svg/lockup-stacked-navy.svg" width="160" alt="Lockup"> | <img src="assets/wordmark/svg/single-navy.svg" width="160" alt="Wordmark"> | <img src="assets/logo/svg/duck-navy.svg" width="70" alt="Logo duck"> | <img src="assets/mascot/svg/duck.svg" width="70" alt="Mascot duck"> |
| CV, letters, cards, own slides and posters | Narrow spaces, next to institution logos | Avatar, software sticker | Personal pages, side-project READMEs, site favicon |

| Colour | Hex | Role |
|---|---|---|
| Navy | `#00205B` | Main mark colour |
| Red | `#BA0C2F` | Ground only |
| Yellow | `#FFDC00` | Ground, logo-duck beak |

## Update the files

The marks are built in separate generator projects. A script copies the approved files into `assets/`.

1. Build the source projects.
2. Run `python3 tools/sync_assets.py`.
3. Run `~/miniconda3/bin/conda run -n duck_logo python tools/lockups.py` to rebuild the lockups.
4. Run `python3 tools/figures.py` and `python3 tools/mockups.py` to rebuild the guide figures and mockups.
5. Run `python3 tools/cards.py` to rebuild the business card fronts.
6. Run `python3 tools/manifest.py` to update `manifest.json` and `stamp.json`.
7. Run `python3 tools/sync_assets.py --check` and `python3 tools/manifest.py --check` to confirm that everything is up to date.

## For websites

`stamp.json` is the change signal, in the `stamp/1` format (see [tools/STAMP.md](tools/STAMP.md)). It lists every file a site copies: this README, the guide pages and all assets, each with a hash of its bytes. A site keeps a lock copy of the stamp at each sync, and `python3 tools/stamp.py check` tells it when to sync again.

`manifest.json` adds the page titles and the asset groups. Its `kit` block stays for now.

## Licence

The wordmark, the logo duck and the lockups are all rights reserved. The mascot and the guide text are CC BY 4.0. The code is MIT. See [LICENSE](LICENSE).
