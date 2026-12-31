# Check

`faber check` rejects a string stored into a `signed`. The diagnostics on this
line are `E0877` (`expression type mismatch`) and `E0900` (`initializer does
not match annotation`).

```faber locale=en outcome=rejects
main {
    let signed x ← "no"
}
```

```bash
faber check .
```

A failing check prints each diagnostic as a block: the flat `[EWI]nnnn` code
(`E` error, `W` warning, `I` info), the phase, the file, the byte span, the
source line, the message, and a `help` sentence. After the last block, one
`explain:` line names the `faber explain` query for the first error:

```text
error[E0877] analysis src/main.fab
phase: analysis
file: src/main.fab
span: 28..32
source:     let signed x ← "no"
message: expression type mismatch
help: provide a value of the required type, or convert it with `↦` when supported

error[E0900] analysis src/main.fab
phase: analysis
file: src/main.fab
span: 28..32
source:     let signed x ← "no"
message: initializer does not match annotation
help: change the annotation or initializer so the value has the declared type; use `↦` for an intentional conversion

warning[W0010] analysis src/main.fab
phase: analysis
file: src/main.fab
span: 11..32
source:     let signed x ← "no"
message: unused variable
help: remove the binding if it is unnecessary; otherwise use its value
explain: faber explain E0877
```

`faber check --no-diagnostics` prints the compact form — code, file, line, and
source line, with no message, help, or footer:

```text
error[E0877]: src/main.fab:2
  |     let signed x ← "no"
error[E0900]: src/main.fab:2
  |     let signed x ← "no"
warning[W0010]: src/main.fab:2
  |     let signed x ← "no"
```

`--no-diagnostics` is accepted by `check`, `build`, `run`, `test`, `emit`,
`format`, and `convert`. Exit codes are the same in both forms (`0` success,
`65` source error, `64` bad CLI argument, `66` unreadable input, `69` feature
or runner unavailable, `78` manifest or pack configuration error).

`faber check --lower` also lowers a file or package to catch errors beyond
semantic analysis; `--target T` checks target-specific admission. Use
`--deny-warnings` to promote warnings to errors.

`--diagnostics-locale zh-Hans` sets the language of the message and help text
independently of the source file's code locale. The diagnostic code stays ASCII.

`faber explain` looks up any diagnostic code, keyword, type, or glyph, and
`--json` makes the answer machine-readable (`faber explain --codes` lists every
registered diagnostic code):

```bash
faber explain E0877
faber explain E0877 --json
```

`--json` returns `{query, code, locale, message, help}`:

```json
{
  "query": "E0877",
  "code": "E0877",
  "locale": "en",
  "message": "expression type mismatch",
  "help": "provide a value of the required type, or convert it with `↦` when supported"
}
```

Fetch list: https://faberlang.org/agents/index.md
