# faberlang.dev

Static website and brand asset pack for the [Faber programming language](https://github.com/faberlang/faber).

## Layout

- `site/` — Zero-build static HTML pages, stylesheet (`assets/silicon.css`), lightweight interactivity (`assets/site.js`), and preserved machine-readable agent endpoints (`install.md`, `llms.txt`, `llms-full.txt`, `agents/`, `.well-known/agent-skills/`).
  - `site/index.html` — Overview (Systems Front Page)
  - `site/compute/index.html` — Compute & GPU scaling
  - `site/papers/index.html` — Categorized technical papers catalog, per-paper landing pages (`site/papers/<slug>/`) & demo repos
  - `site/for-agents/index.html` — Why coding agents use Faber (human-facing engineering brief)
  - `site/history/index.html` — First-year timeline with twelve periods and two December case studies under `site/history/`
  - `site/language/index.html` — Language craft, 13 sealed reader locales & host interop
  - `site/playground/index.html` — Browser WASM playground (ready for `faber_wasm.wasm`)
  - `site/start/index.html` — Install, 60-second run & binary documentation commands
  - `site/releases/index.html` — Latest release, direct archives & exhaustive release history
  - `site/about/index.html` — Plain-English licensing plan, pluggable emitters & roadmap to 2.0
  - `site/merch/index.html` — Apparel & 300-DPI print files preview
  - `site/feed.xml` & `site/sitemap.xml` — Atom 1.0 release/paper feed and XML sitemap
- `scripts/` — Maintenance scripts (zero external dependencies):
  - `scripts/update-releases.py` — Fetches public releases from `faberlang/releases` and tags from `faberlang/faber` to regenerate `site/releases/index.html` (`--check` verifies freshness).
- `brand/` — Unified **Silicon** brand identity tokens (`tokens.json`, `tokens.css`), LaTeX palette (`faber-silicon.sty`), Matplotlib chart style (`matplotlib-silicon.mplstyle`), three-mark SVG/PNG exports (`brand/README.md`), and 300-DPI merch print files (`brand/merch/README.md`).
- `AGENTS.md` — Maintainer & coding-agent invariants (pinned vs. rolling versions, preserved machine endpoints, nav rules, and release refresh checklist).

## Local Preview

No build step required:

```bash
python3 -m http.server 8080 -d site
```

Open `http://127.0.0.1:8080/`.

## Deployment

`.github/workflows/deploy-pages.yml` deploys `./site` directly to GitHub Pages.

## License

Dual-licensed under [MIT](LICENSE-MIT) or [Apache-2.0](LICENSE-APACHE), at your option.
