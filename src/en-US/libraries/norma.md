+++
title = "Norma — the standard library"
section = "libraries"
order = 1
sources = [
  "faber doc norma (Faber 1.32.0)",
  "radix/lib/norma/src/",
]
+++

Norma is Faber's standard library. It provides English-named modules accessed
through `norma:*` paths, with nested `norma:parent/child` submodule paths for
shared types and facades. Stdlib declarations are Faber source in the compiler
repository (`lib/norma/src/`) and are embedded in the `faber` binary. Norma is
a platform default — packages use it without configuring `--library-home` or
`[paths] library_home`.

Module names are English: `norma:text`, `norma:fs`, `norma:console`. A Latin
spelling such as `norma:textus` is not a module name; it is rejected with
`E1739` (`unknown library module in package import`). The check runs for every
target before any code is emitted, so an import of a module that does not exist
never passes `faber check`.

## Modules {#modules}

Norma ships **28 top-level modules** (inspect the live signatures in your
binary with `faber doc norma` or `faber doc norma:<module>`):

| Module | Domain |
|--------|--------|
| `norma:console` | Console I/O (`stdin`, `stdout`, `stderr`, `print`, `out`) |
| `norma:crypto` | Cryptography (hash, HMAC, cipher, sign) |
| `norma:csv` | CSV wire format |
| `norma:db` | SQLite: owned connections, transactions, and prepared writes, with `DbFault` errors (Cranelift `clif`/`clif-jit`, interpreter, and generated Rust) |
| `norma:deque` | Double-ended queue |
| `norma:emitter` | Target-independent command handling and output assembly utilities |
| `norma:encoding` | Encoding and decoding (base64, hex, URL) |
| `norma:fault` | The I/O fault union (`IoFault`) |
| `norma:fs` | Filesystem operations |
| `norma:http` | HTTP client and server facade |
| `norma:json` | JSON parsing and serialization facade |
| `norma:kernel` | Default-tier kernel tolerance constants (`KERNEL_ATOL`, `KERNEL_RTOL`) for self-checking kernel workloads |
| `norma:machine` | Host snapshot device (`sample(deadline_ms)` reading per-core CPU, memory, and process table in one host call) |
| `norma:math` | Scalar math catalog |
| `norma:net` | Network sockets (TCP) |
| `norma:order` | The ordering contract (`Orderable<T>`) |
| `norma:process` | Process execution and environment |
| `norma:random` | Entropy and randomness |
| `norma:sexp` | General-purpose S-expression codec (`SexpNode`, `Tree`, bounded-depth reader, canonical printers) |
| `norma:sink` | The sinking contract (`Sink<T>`) and an in-memory `Collector` ([Sinks](/language/types.html#sinks)) |
| `norma:sorted_map` | Key-ordered map |
| `norma:tensor` | Tensor bridge helpers |
| `norma:text` | Text and cord operations, UTF-8 `encode` / `decode` |
| `norma:time` | Time and duration |
| `norma:toml` | TOML parsing and serialization facade |
| `norma:value` | Codec-agnostic value-tree navigation |
| `norma:vector` | Vector register intrinsics |
| `norma:websocket` | WebSocket client and HTTP-upgrade accept |

### Nested submodules {#nested-submodules}

Shared types and facades live under a parent module — every `.fab` file in a
subdirectory is a separately importable module:

| Import | Role |
|--------|------|
| `norma:fs/path` | Pure pathname operations |
| `norma:net/endpoint` | TCP endpoint type (`Endpoint`) |
| `norma:net/connection` | Connected socket type (`Socket`) |
| `norma:net/listener` | TCP listener type (`Listener`) |
| `norma:json/serialize` | JSON serialize implementation |
| `norma:json/solve` | JSON parse implementation |
| `norma:json/cursor` | Parser cursor type (`ScanResult`) |
| `norma:json/lexer` | Shared lexical floor (internal) |
| `norma:toml/cursor` | TOML parser cursor type |
| `norma:toml/serialize` | TOML wire serializer |
| `norma:toml/solve` | Recursive-descent TOML parser |
| `norma:http/headers` | HTTP header map |
| `norma:http/request` | Received HTTP request |
| `norma:http/response` | HTTP response |
| `norma:http/client` | HTTP client verbs |
| `norma:http/server` | HTTP/1.1 listener |
| `norma:http/chunked` | Chunked transfer codec |
| `norma:http/sse` | Server-sent events codec |

## Morphologia naming convention {#morphologia-naming-convention}

Norma follows the morphologia policy for all method names. Verb form carries
execution mode; number carries flow. Two axes compose:
**time × flow** (sync/async × finite/stream) and **ownership** (mutate vs
copy-out).

Callable posture is a signature slot following the parameter list: bare means
synchronous finite, `async` an asynchronous finite function, `generator` a
synchronous stream, and `async generator` an asynchronous stream. Posture
annotations above a declaration are rejected (`E0297` / `E0293`); the posture
words are the only legal form.

| Stem | Sync | Async | Meaning |
|------|------|-------|---------|
| `read-` | `read_file` | `read_file_async` | Read file contents |
| `read-` | `read_bytes` | `read_bytes_async` | Read file bytes |
| `write-` | `write_file` | `write_file_async` | Write file contents |
| `stat-` | `stat` | `stat_async` | Inspect file metadata |

Ownership pairs (mutate in place vs return a new value):

| Mutate | Copy-out | Meaning |
|--------|----------|---------|
| `add` | `added` | Add |
| `sort` | `sorted` | Sort |

Async finite verbs return `promise<T>` (or `promise<T ⇥ E>` when failable);
streams yield values through `yield`. The mechanical trio covers wire encode /
decode: `stringify` / `parse` in `json`, `toml`, and `csv` (plus `try_parse` in
`json` and `toml`), and `encode` / `decode` / `try_decode` in `text`.

## Usage {#usage}

```faber locale=en
import from "norma:fs"
import from "norma:fault"

@ public
fn load_config() → string ⇥ fault.IoFault {
    return fs.read_file<string>("config.toml")
}
```

`read_file` is failable: its error channel is `fault.IoFault`, the union
of I/O fault kinds, so the caller handles it or passes it on.

For files that must never be left half-written, `norma:fs` has
`write_file_durably` and `write_bytes_durably`. They replace the file
atomically: a failure or an interruption leaves the previous complete file,
never a partial one.

```faber locale=en
import from "norma:fs"
import from "norma:fault"

@ public
fn save_config(string body) → void ⇥ fault.IoFault {
    fs.write_file_durably("config.toml", body)
}
```

Test code can live beside product source in colocated `*.proba` files —
discovered only by `faber test` and never importable as library modules.
