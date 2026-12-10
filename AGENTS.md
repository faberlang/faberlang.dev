# faberlang.org (`faberlang/faberlang.dev`) — Maintainer & Agent Guide

Zero-build static site deployed directly from `site/` to GitHub Pages (`.github/workflows/deploy-pages.yml`). Scan `site/` and `site/assets/silicon.css` directly for page structure; this file records only the non-obvious invariants.

## Invariants

- **Pinned vs. rolling versions:**
  - `site/releases/index.html` and the recommended install endpoints (`site/start/index.html`, `site/install.md`, `site/llms.txt`, `site/.well-known/agent-skills/index.json`, and `site/.well-known/agent-skills/install/SKILL.md`) always track the newest published release automatically via `python3 scripts/update-releases.py`.
  - Benchmark figures and telemetry citations on `/`, `/compute/`, `/papers/`, and individual paper landing pages are pinned to the evaluated compiler version (currently `faber 1.33.0` / Paper 01 Rev. 2 & Paper 11). Do not blindly bump version strings across benchmark copy when a newer minor release ships.
- **Top navigation stays at Home icon + 7 text links + social sub-nav:** Keep `<nav class="topnav">` limited to the Home icon (`/`), `Language` (`/language/`), `Compute`, `Papers`, `Reference`, `For Agents`, `i18n` (`/i18n/`), and `Get Started`. Home (`/`) is the dynamic landing page for highlights, videos, and new papers; `/language/` is the evergreen language and architecture overview. Direct external social/presence links (`X`, `Hugging Face`, `GitHub`) live in the `<div class="subbar">` strip immediately beneath `.topbar-in`. Secondary site pages (`/releases/`, `/about/`, `/merch/`, `/feed.xml`) belong in section links and footers, not the top bar.
- **Compartmentalized localization (`/i18n/`):** Keep all non-English site prose and localized introductory showcases under `site/i18n/<locale>/index.html` rather than translating the main site. Follow `site/i18n/en/index.html`, `site/i18n/pt-BR/index.html`, and `site/i18n/zh-Hans/index.html` as templates: start from `scripts/i18n-examples/` via `faber convert --to <locale>` (which translates keywords, built-in types, and built-in method names), then **also localize user-defined identifiers** — class/function/kernel/method names, parameters, bind variables, import aliases, and string literals — into natural target-language names (avoiding keyword-like warnings with `faber check --deny-warnings`, and verifying with `faber run` / `faber test`). Register any newly added locale in `scripts/sync-i18n.py`, add its canonical URL to `site/sitemap.xml`, and run `python3 scripts/sync-i18n.py` (CI checks `python3 scripts/sync-i18n.py --check`).
- **Generated Language Reference (`/reference/current/`):** Never commit generated reference HTML pages or PDFs to `site/`. `.github/workflows/deploy-pages.yml` builds both the searchable HTML tree (`scripts/build-reference-html.py`) and the typeset PDF (`scripts/build-reference-compendium.py`) at deploy time directly from a released `faber` binary downloaded from `faberlang/releases`.
- **Preserved machine endpoints:** `site/install.md`, `site/llms.txt`, `site/llms-full.txt`, `site/agents/`, and `site/.well-known/agent-skills/` are public agent contracts. Do not rename, remove, or break their paths.
- **Paper routing & metadata:** Route all on-site paper links through `/papers/<slug>/` landing pages rather than linking straight to raw PDFs. Keep `citation_*` meta tags, OpenGraph tags (`og:image` -> `https://faberlang.org/assets/og-card.png`, `twitter:card="summary_large_image"`), and Page 1 previews (`site/assets/papers/<slug>-p1.webp`) in sync when adding or revising papers.
- **Entity & brand boundary:**
  - `faberlang.org` is the **Faber** language project (Admiralty Navy `#16325b` light / `#6e9be0` dark).
  - `faberlabs.org` is **Faber Research Labs LLC** (Carbon Ink `#101620` + 4×4 Bayer perimeter dither).
  - See `brand/README.md` for tokens/exports and `brand/merch/README.md` for print assets.
- **Public repository:** Never include local machine paths, private internal hostnames, or non-public repository internals in HTML, scripts, commits, or PRs.

## Routine Maintenance

- **After a new compiler release:** Run `python3 scripts/update-releases.py` (uses `gh api` if authenticated, otherwise GitHub's REST API; zero external dependencies) to update `site/releases/index.html` and all recommended install endpoints (`site/start/index.html`, `site/install.md`, `site/llms.txt`, `site/.well-known/agent-skills/`). Verify with `python3 scripts/update-releases.py --check`, and add a release entry to `site/feed.xml`.
- **When adding a page or paper:** Add its canonical URL to `site/sitemap.xml`, wire OpenGraph `og:image`, and add a feed entry to `site/feed.xml` for new papers or releases.
- **Before pushing:** Validate XML (`site/sitemap.xml`, `site/feed.xml`), verify no malformed attributes (e.g., escaped `href=\"`), and preview locally with `python3 -m http.server 8080 -d site`.
