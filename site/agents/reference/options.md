# options

Legacy function modifier that introduces a local with unknown type.

**Term** `options` · **Kind** `keyword` · **Category** `function`

## Syntax

```
fn <name>(...) options <ident> → <type>
```

## Model

`options NAME` is a legacy function modifier. It does not attach a
command-line options type; it introduces a local. `NAME` is a fresh
writable binding of type `unknown`, so in the example `options Opts` binds a local called `Opts` and no type of that name has to
exist. Command-line options are declared on the entry with
`@ option` annotations and read from the `main args` record.

## Recommended Patterns

- Declare each option on the entry,
  `@ option { binding = verbose, short = "v", long = "verbose", type = bool }`, and read `args.verbose`.
- Treat `options NAME` as historical: it remains for syntax
  coverage and old code, and new code does not need it.

## Common Mistakes

- **Reading the word after `options` as a type
  (`W0023`):** it is a name, and the checker warns that an
  explicit `unknown` annotation disables precise checking.
- **Using the local as a typed value (`E0900`):**
  `let signed x ← o` fails because `o` is `unknown`.
- **Repeating a flag on the real CLI surface
  (`E0796`):** each short flag, like each long flag and binding,
  can be declared once.

## Grammar

```ebnf
func_modifier ::= 'arena' | 'args' IDENTIFIER | 'errors' IDENTIFIER | 'exit' (IDENTIFIER | NATURAL) | 'static' | 'readonly' | 'throws' | 'options' IDENTIFIER | 'pure'
```

## Example

Expected warnings W0023 and W0026. This legacy modifier introduces an implicitly mutable local of unknown type.

```fab
@ public
fn label() options opts → string {
    let _ ? ← opts
    return "ok"
}
```

See also: [`args`](args.md), [`call`](call.md).

Fetch list: https://faberlang.org/agents/index.md
