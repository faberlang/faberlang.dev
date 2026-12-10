# option

Declares a CLI option annotation.

**Term** `option` · **Kind** `keyword` · **Category** `cli`

## Syntax

```
@ option <binding> [short "x"] [long "name"] [type <type>] [description "..."] [global] [coalesce <default>]
```

## Model

Named arguments are a finite map from flag names to values, parsed from the
command line regardless of position. `@ option { ... }` declares one
entry: a `binding` (the field of the `args` record), a
`short` flag (`-v`), a `long` flag
(`--verbose`), a `type`, and optionally a `description`,
`global = true` and a `coalesce` default. A `bool` option
is a switch: `false` when absent, `true` when given. Any other
type takes a value, and without a default its field is the union
`T ∪ none`, absent unless the flag was given. The exemplum declares a
`verbose` switch and an integer `count`; its body is empty and
the case only checks the program.

## Recommended Patterns

  - Give a switch both forms: `short = "v", long = "verbose",
        type = bool`.
  - Default a value option instead of handling absence:
        `type = int, coalesce = 2`.
  - Read an option that has no default as an optional:
        `args.name coalesce "worker"`.

## Common Mistakes

  - **Declaring an option with no flag (`E0809`):** it needs a
        `short` or a `long` form to be usable.
  - **Repeating a flag or a binding (`E0794`,
        `E0796`, `E0790`):** long flags, short flags and bindings
        are each unique within a command.
  - **Using a union as the option type (`E0819`):**
        `type = int ∪ none` is refused; write `type = int`, and
        the field is optional on its own.
  - **Writing the Latin words in an English file
        (`E0355`, `E1834`):** `@ optio` and
        `brevis`, `longum`, `typus` belong to the Latin
        reader; English spells them `@ option`, `short`,
        `long`, `type`.

## Grammar

```ebnf
braced_annotation ::= '@' annotation_name '{' annotation_field_list? '}'
annotation_field ::= ANNOTATION_FIELD_NAME '=' (expression | concrete_type)
```

## Example

```fab
@ cli { name = "optio-smoke" }
@ option { binding = verbose, short = "v", long = "verbose", type = bool, description = "Verbose mode" }
@ option { binding = count, long = "count", type = int, description = "Repeat count" }
main args args {
}
```

See also: [`operand`](operand.md), [`cli`](cli.md), [`command`](command.md), [`global`](global.md), [`coalesce`](coalesce.md).

Fetch list: https://faberlang.org/agents/index.md
