# version

Attaches a version string to a CLI root.

**Term** `version` · **Kind** `annotation` · **Category** `cli`

## Syntax

```
@ version <string>
```

## Model

A command-line program has an identity beyond its behaviour, and its version
string is part of it: $`\mathrm{version} : \mathrm{CLI} \to \mathrm{string}`$.
`@ version "0.1.0"` sets that value. It is read from the root
`@ cli` entry only, and a program that carries it gets a
`--version` flag in its usage text. The body below is empty: the
annotation is metadata about the program, not code in it.

## Recommended Patterns

- Stack it with `@ cli` and `@ description` above
  `main args args`, so one block describes the tool.
- Keep the string in step with the package version.

## Common Mistakes

- **Attaching it to something other than the `@ cli`
  entry:** the compiler accepts it on a command function, but only the
  root entry’s version is read, so it has no effect there.
- **Expecting `--version` without it:** a program with no
  `@ version` lists no such flag in its usage.
- **Writing `@ cli` on a plain `main`
  (`E0808`):** the entry must bind its arguments, as in
  `main args args`.

## Grammar

```ebnf
annotation_sugar ::= '@' annotation_name (NEWLINE | NON_NEWLINE_TOKEN+ NEWLINE?)
```

## Example

```fab
@ cli { name = "versio-smoke" }
@ version "0.1.0"
@ description "Version metadata exemplum"
main args args {
    let _ ? ← args
}
```

See also: [`cli`](cli.md), [`description`](description.md).

Fetch list: https://faberlang.org/agents/index.md
