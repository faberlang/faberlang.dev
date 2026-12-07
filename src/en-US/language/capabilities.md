+++
title = "Capabilities and frames"
section = "language"
order = 7
translate_spans = false
sources = []
+++

*The seam between Faber and every way an operating system can implement I/O.*

`call` (Latin `ad`) is Faber's low-level capability primitive — the boundary
between Faber code and the outside world. It opens a typed conversation
(`channel`, Latin `sermo`) with a host resource identified by an ASCII route
string, then exchanges structured frames (`frame<T>`, Latin `scrinium<T>`) over
directional half-streams. The runtime dispatches each route to the native leaf
that serves it, and that leaf implements the actual I/O — filesystem,
networking, console, processes, time, randomness, SQLite, or host
introspection.

## The `call` primitive {#ad}

`call` is a keyword, not a function. It opens an opaque conversation with a
route named by a single-quoted `ascii` literal and optional opener data:

```faber locale=en
fn read_config() → string ⇥ value {
    # Simple materialized call: open, send opener, drain response
    let string content ← call 'solum:lege' ("config.toml") ↦ string
    return content
}

fn open_listing() → channel {
    # Typed conversation handle for streaming interaction
    let channel s ← call 'processus:exsequi' ("ls -la")
    return s
}
```

The route string follows a `prefix:verb` pattern. Dispatch matches on the
**prefix** — the leaf that owns a prefix handles all verbs under it:

```text
'solum:lege'   ─┐
'solum:modum'  ─┼─►  prefix "solum"  ──►  filesystem leaf
'solum:vincula'─┘
```

`call` is not a foreign function interface. It does not call C functions, load
dynamic libraries, or embed inline assembly. It is a structured message-passing
boundary: Faber sends typed frames and receives typed frames without knowing
whether the answering side runs in-process, delegates to a system call, or
forwards to a remote host.

## Frame types {#types}

Five compiler-owned types form the frame system (English spellings first, with
Latin identity keys in parentheses):

| Type | Role | Key surface |
|---|---|---|
| `channel` (`sermo`) | Conversation handle — an in-flight bidirectional exchange | Created by `call`; drained via `↦ T` or split into views |
| `frame<T>` (`scrinium<T>`) | Frame envelope — one structured message in a conversation | Fields: `id`, `call`, `status`, `data`, `created_ms`, `from`, `trace` |
| `status` (`status`) | Lifecycle marker enum | `request`, `item`, `byte`, `bulk`, `done`, `error`, `cancel` |
| `send<T>` (`meus<T>`) | Outbound half-stream — send frames to the provider | `sink(T)`, `finish() → status` |
| `receive<T>` (`tuus<T>`) | Inbound half-stream — receive frames from the provider | `get()`, `iterator()`, `drain()`, `finish()` |

### Using directional views {#using-directional-views}

```faber locale=en
import from "norma:console"
import from "norma:fault"

fn stream_lines() → status ⇥ fault.IoFault {
    # Open a conversation and split directional views
    let channel s ← call 'solum:scribe' ("output.txt")
    let send<string> out ← s.send<string>()
    let receive<string> input ← s.receive<string>()

    # Send content frames
    out.sink("line one")
    out.sink("line two")
    let status ? ← out.finish()

    # Read response frames from the inbound iterator
    for from input.iterator() let item {
        console.print(item.data)
    }
    return input.finish()
}
```

### Simple materialization {#simple-materialization}

For the common case — open, send opener, drain all response frames into one
value — `channel ↦ T` collapses the conversation:

```faber locale=en
fn load_config() → string ⇥ value {
    # Open + drain into string
    let string body ← call 'solum:lege' ("config.toml") ↦ string
    return body
}
```

Materialization uses a type-directed collector: `↦ string` concatenates inbound
text, `↦ list<b8>` collects raw bytes, `↦ list<T>` collects typed frames,
`↦ value` produces a dynamic value, and `↦ void` drains for side effects only.

## Native leaves {#providers}

Ten native leaves ship in `faber-leaf` and are shared by `runtime/clif` (the
Cranelift native and JIT runtime), generated Rust, and the opt-in MIR
interpreter. Each leaf owns all verbs under its prefix:

| Leaf | Route prefix | I/O domain |
|---|---|---|
| `fs` | `'solum:*'` | File read/write, metadata, directories, symlinks |
| `stdio` | `'consolum:*'` | Console stdin/stdout/stderr, TTY mode and key reads |
| `process` | `'processus:*'` | Subprocess execution, `argv`, environment, working directory |
| `clock` | `'tempus:*'` | Wall-clock and monotonic time, sleeps |
| `entropy` | `'aleator:*'` | Random floats, integers, bytes, UUIDs |
| `tcp` | `'caelum:*'` | TCP listen, connect, accept, read, write |
| `http` | `'http:*'` | HTTP client requests and HTTP/1.1 server listeners |
| `websocket` | `'websocket:*'` | WebSocket client connect, server accept, send, receive |
| `db` | `'db:*'` | Owned SQLite connections, transactions, prepared statements |
| `machine` | `'machina:*'` | Host CPU, memory, and device snapshots |

A route that no leaf serves is refused at run time. Faber code can also answer
a route itself with an `@ answer 'prefix:name'` annotation (Latin
`@ responsum 'prefix:name'`) directly above a top-level function.

## Layer stack {#layers}

```text
Faber source:     call 'solum:lege' (path) ↦ string
Compiler:         channel open + generic dispatch (no leaf crate names)
Runtime:          route lookup + conversation protocol (runtime/clif, Rust, MIR)
Leaf:             the filesystem leaf reads the file and returns frames
```

The compiler emits generic dispatch — it never embeds leaf crate names into
generated code. Source names a route; the runtime decides which leaf answers
it.

## Norma wrappers {#stdlib}

Most Faber code never writes `call` directly. The Norma standard library wraps
capability routes in typed, reviewed functions carrying `⇥ fault.IoFault`:

```faber locale=en
import from "norma:fault"

@ conversion
fn io_fault_from(value raw) → fault.IoFault {
    return fault.io_fault_from(raw)
}

fn read_text(string path) → string ⇥ fault.IoFault {
    return call 'solum:lege' (path) ↦ string
}

fn write_text(string path, string content) → void ⇥ fault.IoFault {
    let void ? ← call 'solum:scribe' ([path, content]) ↦ void
}

fn run_command(string command) → string ⇥ fault.IoFault {
    return call 'processus:exsequi' (command) ↦ string
}
```

These wrappers expose clean English module names (`norma:fs`, `norma:console`,
`norma:process`, `norma:http`, `norma:db`, `norma:machine`, and more) and typed
`fault.IoFault` error channels without hiding the fact that I/O crosses the
capability boundary. Run `faber doc norma` to inspect every module.
