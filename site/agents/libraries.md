# Libraries

Norma is the standard library, embedded directly in the `faber` binary. Import
a module by its quoted path — the last path segment is bound automatically —
and call its exported functions:

```faber locale=en
import from "norma:console"
import from "norma:text"

main {
    console.print(text.reverse("ab"))
}
```

`faber run` on this program prints `ba`. Module paths always use their English
names in every reader locale (`E1739` for unknown or Latin module names), while
member names follow the file's reader locale.

## Inspecting Norma from the CLI

Use `faber doc` to query live, version-matched signatures:

```bash
faber doc norma          # list all Norma modules and submodules
faber doc norma:text     # render exported declarations and doc comments for norma:text
faber doc norma:console  # print, write_line, read_line, out / err sinks, TTY helpers
```

The 28 top-level `norma:*` namespaces (46 modules including submodules):

- **I/O, system, and concurrency:** `console`, `fault`, `fs` (`fs/path`), `machine`, `process`, `time`
- **Networking and web:** `http` (`chunked`, `client`, `headers`, `request`, `response`, `server`, `sse`), `net` (`connection`, `endpoint`, `listener`), `websocket`
- **Data formats and codecs:** `crypto`, `csv`, `db`, `encoding`, `json` (`cursor`, `lexer`, `serialize`, `solve`), `sexp`, `toml` (`cursor`, `serialize`, `solve`), `value`
- **Collections, math, and compute:** `deque`, `emitter`, `kernel`, `math`, `order`, `random`, `sink`, `sorted_map`, `tensor`, `text`, `vector`

## Ecosystem libraries and workloads

Sibling Faber libraries resolve via `--library-home <DIR>` (or
`[paths] library_home` in `faber.toml`):

- **Gradus** (`gradus:*`) — self-contained ML and autograd library.
- **Triga** (`triga:*`) — 3D geometry and scene rendering library.
- **Tela** (`tela:*`) — UI and layout library.

Real-world benchmarks, simulations, and end-to-end applications live in the
public **Proof** and **Demos** repositories.

Fetch list: https://faberlang.org/agents/index.md
