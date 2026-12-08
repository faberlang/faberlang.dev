# Faber Brand Identity — Silicon

**Silicon** is Faber's unified visual system across `faberlang.dev`, the Hugging Face organization (`huggingface.co/faberlang`), LaTeX technical papers (`proof/papers/`), and frozen hardware demo briefs (`demos/`).

## Design Principles

- **Relaxed technical, never pitchy.** Lead with code, dated measurements, and publications—never giant KPI brag banners, glassmorphism cards, neon glows, or HUD gimmicks.
- **Achromatic chrome, purposeful signal.** Surfaces and typography remain calm cool-neutral so syntax tokens, scaling plots, and measured baselines carry the visual weight.
- **Light-first, first-class dark.** Documents, PDFs, and web pages default to crisp cool alabaster (`#f6f8fa`) with deep ink (`#101620`), adapting cleanly to carbon-navy dark mode (`#0f141c`).

## Color Palette

| Role | Light | Dark | Usage |
| :--- | :--- | :--- | :--- |
| Canvas (`--bg`) | `#f6f8fa` | `#0f141c` | Page background, chart backdrop |
| Surface (`--surface`) | `#ffffff` | `#151c26` | Code panels, dispatch rail, paper cards |
| Code Surface (`--code`) | `#f1f4f8` | `#121822` | Fenced code, CLI commands |
| Primary Ink (`--ink`) | `#101620` | `#e6ebf2` | Headings, body, primary table cells |
| Muted Ink (`--muted`) | `#465264` | `#99a5b8` | Abstracts, secondary prose |
| Faint Ink (`--faint`) | `#6e7b8e` | `#6d7a8e` | Dates, metadata, axis labels |
| Hairline Border (`--border`) | `#dce2ea` | `#242f40` | Table rows, section dividers |
| Strong Rule (`--border-strong`) | `#9fb0c4` | `#41526b` | Booktabs table top/bottom rules |
| Blueprint Cobalt (`--accent`) | `#1b46a8` | `#74a0ff` | Links, keywords, primary series, brand mark |
| Silicon Teal (`--teal`) | `#0f6e6e` | `#4ecdc4` | Measured hardware wins, types, secondary series |
| Warm Ochre (`--ochre`) | `#8a4b14` | `#e0b377` | String literals, tertiary chart series |
| Verification Green (`--ok`) | `#166534` | `#72d59a` | Oracle pass, numeric literals |

## Typography

- **UI / Prose:** `"Avenir Next", -apple-system, BlinkMacSystemFont, ui-sans-serif, system-ui, sans-serif` (zero external webfont latency; native CJK/Arabic/Thai fallback).
- **Code / Data / Tables:** `ui-monospace, "SF Mono", SFMono-Regular, Menlo, Consolas, monospace` with `font-variant-numeric: tabular-nums`.
- **LaTeX Papers:** `Libertinus` / `Charter` body + `JuliaMono` code listings + `faber-silicon.sty` color macros.

## Files in This Pack

- `tokens.json` — Machine-readable tokens for scripts and SVG generators
- `tokens.css` — Standalone CSS custom properties
- `faber-silicon.sty` — Drop-in LaTeX color palette for papers and demo technical brief PDFs
- `matplotlib-silicon.mplstyle` — Drop-in Matplotlib style for benchmark figures
- `favicon.svg` — Site mark (64×64, `↦` conversion glyph)
- `avatar-square.svg` — Full-bleed square avatar source (512×512, circle- and rounded-square-safe)
- `hf-avatar.svg` — Rounded-square organization avatar SVG (512×512)
- `hf-banner-light.svg` / `hf-banner-dark.svg` — Hugging Face & GitHub README banners (1280×320)
- `x-header-light.svg` / `x-header-dark.svg` — X profile header banners (1500×500, bottom-left avatar safe zone)
- `og-card.svg` — OpenGraph / X share card source (1200×630, exported to `site/assets/og-card.png`)
- `exports/` — Pre-rendered PNG exports (`avatar-1024.png`, `avatar-512.png`, `avatar-400.png`, `x-header-light.png`, `x-header-dark.png`) ready to upload to GitHub, Hugging Face, and X
