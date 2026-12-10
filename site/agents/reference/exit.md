# exit

Sets the exit code or exit expression for an entry point.

**Term** `exit` · **Kind** `keyword` · **Category** `function`

## Syntax

```
main args <name> exit <expr> <block>
```

## Model

A process exit status is an integer. `exit e` on an entry makes the
value of the integer expression e the status: it is evaluated after the body
has finished, so the body's output comes first, and it may read the
`args` binding (`exit args.code`). An entry without it exits with
status 0.

## Recommended Patterns

  - Use a literal for a fixed status: `main args args exit 1 { }`.
  - Compute the status from a parsed operand:
        `main args args exit args.code`.
  - Leave `exit` out when success is the only outcome.

## Common Mistakes

  - **A non-integer exit expression (`E0949`):**
        `exit "bad"` is rejected; the status is an integer.
  - **Returning a status from `main` (`E1513`):**
        `return 1` needs a declared result type, and an entry has none;
        use `exit`.
  - **Writing the clauses out of order (`E0113`):** the order
        is `args`, then `async`, then `exit`.

## Grammar

```ebnf
entry_header ::= ('args' IDENTIFIER)? 'async'? ('exit' expression)?
func_modifier ::= 'args' IDENTIFIER | 'errors' IDENTIFIER | 'exit' (IDENTIFIER | NATURAL) | 'static' | 'readonly' | 'throws' | 'options' IDENTIFIER | 'pure'
```

## Example

```fab
@ cli { name = "exitus-smoke" }
main args args exit 1 {
}
```

See also: [`main`](main.md), [`async`](async.md), [`args`](args.md).

Fetch list: https://faberlang.org/agents/index.md
