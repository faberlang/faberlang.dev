# Faber Brand Identity — Silicon

**Silicon** is the unified visual system shared across the **Faber language** (`faberlang.dev`), **Faber Research Labs LLC** (`faberlabs.org`), technical papers (`proof/papers/`), hardware briefs (`demos/`), GitHub, Hugging Face, and X.

## Three-Mark System (One Shared `↦` Conversion Glyph)

All three identities share the exact same right-facing `↦` conversion glyph and calm cool-neutral Silicon surfaces, separated cleanly by mark surface so readers can immediately tell language publications from applied research-lab work:

| Entity | Domain | Role | Mark Surface | Mark Glyph |
| :--- | :--- | :--- | :--- | :--- |
| **Faber** | `faberlang.dev` | Language, compiler, standard library, specification | Admiralty Navy (`#16325b`) | White (`#ffffff`) |
| **Faber Research Labs LLC** | `faberlabs.org` | Series LLC research arm, applied Faber systems, prototypes, adversarial R&D | Carbon Ink (`#101620`) + 4×4 Bayer perimeter pixel dither | White (`#ffffff`) |
| **Dual-Org / Umbrella** | Both `.dev` & `.org` | Shared or founder accounts representing both organizations simultaneously | Alabaster (`#f6f8fa`) + Carbon Ink (`#101620`) frame | Admiralty Navy (`#16325b`) |

## Design Principles

- **Relaxed technical, never pitchy.** Lead with code, dated measurements, and publications—never giant KPI brag banners, glassmorphism cards, neon glows, or HUD gimmicks.
- **Achromatic chrome, purposeful signal.** Surfaces and typography remain calm cool-neutral so syntax tokens, scaling plots, and measured baselines carry the visual weight.
- **Light-first, first-class dark.** Documents, PDFs, and web pages default to crisp white/alabaster with deep Carbon Ink (`#101620`), adapting cleanly to dark carbon (`#0f141c`).

## Color Palette

| Role | Light | Dark | Usage |
| :--- | :--- | :--- | :--- |
| Canvas (`--bg`) | `#ffffff` / `#f6f8fa` | `#0f141c` | Page background, banner backdrop |
| Surface (`--surface`) | `#f7f9fc` | `#151c26` | Code panels, dispatch rail, cards |
| Code Surface (`--code`) | `#f6f8fb` | `#121822` | Fenced code, CLI commands |
| Primary Ink (`--ink`) | `#101620` | `#e6ebf2` | Headings, body, primary cells, Labs mark surface |
| Muted Ink (`--muted`) | `#465264` | `#99a5b8` | Abstracts, secondary prose |
| Faint Ink (`--faint`) | `#6e7b8e` | `#6d7a8e` | Dates, metadata, axis labels |
| Hairline Border (`--border`) | `#e2e7ef` | `#242f40` | Table rows, section dividers |
| Strong Rule (`--border-strong`) | `#101620` | `#41526b` | Booktabs table top/bottom rules |
| Admiralty Navy (`--accent`) | `#16325b` | `#6e9be0` | Links, keywords, primary series, Faber language mark |
| Silicon Teal (`--teal`) | `#0f6e6e` | `#4ecdc4` | Measured hardware wins, types, secondary series |
| Warm Ochre (`--ochre`) | `#8a4b14` | `#e0b377` | String literals, draft badges, tertiary series |
| Verification Green (`--ok`) | `#166534` | `#72d59a` | Frozen/oracle pass, numeric literals |

## Typography

- **UI / Prose:** `"Avenir Next", -apple-system, BlinkMacSystemFont, ui-sans-serif, system-ui, sans-serif` (zero external webfont latency; native CJK/Arabic/Thai fallback).
- **Code / Data / Tables:** `ui-monospace, "SF Mono", SFMono-Regular, Menlo, Consolas, monospace` with `font-variant-numeric: tabular-nums`.
- **LaTeX Papers:** `Libertinus` / `Charter` body + `JuliaMono` code listings + `faber-silicon.sty` color macros.

## Files in This Pack

### Tokens & Stylesheets
- `tokens.json` — Machine-readable tokens including the `entities` (`faber`, `labs`, `dual`) registry
- `tokens.css` — Standalone CSS custom properties
- `faber-silicon.sty` — Drop-in LaTeX color palette (`FaberNavy` / `FaberTeal` / `FaberInk`)
- `matplotlib-silicon.mplstyle` — Drop-in Matplotlib style for benchmark figures

### Faber Language (`faberlang.dev` — Admiralty Navy)
- `favicon.svg` — Site mark (`64×64`)
- `faber-avatar.svg` (and `avatar-square.svg` alias) — Full-bleed square avatar (`512×512`)
- `hf-avatar.svg` — Rounded-square organization avatar (`512×512`)
- `hf-banner-light.svg` / `hf-banner-dark.svg` — GitHub & Hugging Face README banners (`1280×320`)
- `x-header-light.svg` / `x-header-dark.svg` — X profile headers (`1500×500`, bottom-left avatar safe zone)
- `og-card.svg` — OpenGraph / X share card (`1200×630`, exported to `site/assets/og-card.png`)

### Faber Research Labs LLC (`faberlabs.org` — Carbon Ink + Bayer Pixel Dither)
- `labs-avatar.svg` — Full-bleed square avatar (`512×512`) with deterministic 4×4 Bayer perimeter dither
- `labs-banner-light.svg` / `labs-banner-dark.svg` — GitHub / README banners (`1280×320`)
- `labs-x-header-light.svg` / `labs-x-header-dark.svg` — X profile headers (`1500×500`, bottom-left avatar safe zone)

### Dual-Org / Umbrella (Both `faberlang.dev` & `faberlabs.org` — Alabaster + Navy `↦`)
- `dual-avatar-square.svg` — Framed square avatar (`512×512`) for GitHub / Hugging Face
- `dual-avatar-circle.svg` — Framed circle-crop avatar (`512×512`) for X
- `dual-x-header-light.svg` / `dual-x-header-dark.svg` — X profile headers (`1500×500`) representing both entities

### Pre-Rendered PNG Exports (`exports/`)
- **Faber (`faberlang.dev`):** `faber-avatar-{1024,512,400}.png`, `faber-x-header-{light,dark}.png`
- **Labs (`faberlabs.org`):** `labs-avatar-{1024,512,400}.png`, `labs-x-header-{light,dark}.png`
- **Dual-Org:** `dual-avatar-square-{1024,512}.png`, `dual-avatar-circle-{1024,400}.png`, `dual-x-header-{light,dark}.png`

### Apparel & Merch (`merch/`)
- Print-ready 300+ DPI transparent PNGs, vector SVGs, and production specs for hats (`2"×2"` woven patches + back-strap wordmarks) and heavyweight tees (Tee A Compiler Spine, Tee B Faber Research Labs, Tee C 8×6 Swiss Glyph Specimen) — see `merch/README.md`.
