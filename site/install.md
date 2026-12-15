# Install Faber

Faber is a programming language written by models. It is type-first, its
grammar is mechanical, and the source can be spelled in any of fourteen reader
languages (`en`, `la`, `ar`, `de`, `es`, `fr`, `he`, `hi`, `pt-BR`, `ru`,
`th-TH`, `vi`, `zh-Hans`, `zh-Hant`). One `faber` command checks, runs on the
Cranelift JIT, tests, formats, serves LSP/MCP, and builds Faber packages.

Current release: Faber 1.38.0.

Follow these steps in order. Each link is the file that owns that step. Fetch
it when you reach it; do not copy commands or URLs from this page.

1. Install the CLI: https://faberlang.org/.well-known/agent-skills/install/SKILL.md
2. Learn the language (embedded CLI skills + web canon):
   - Run `faber skill list` and `faber skill read faber` (plus `faber-types`,
     `faber-collections`, `faber-packages`, `faber-errors`, `faber-norma`,
     `faber-kernels`, `faber-ide`).
   - Run `faber doc norma` (`faber doc norma:<module>`) for live stdlib APIs
     and `faber corpus search <words>` for verified runnable examples.
   - Or read the web canon: https://faberlang.org/agents/index.md
3. Scaffold and drive a package: https://faberlang.org/.well-known/agent-skills/packages/SKILL.md

You are done when `faber --version` prints and a hello program passes
`faber check`.
