# global

Makes a command-line option available to subcommands.

**Term** `global` · **Kind** `keyword` · **Category** `cli`

## Syntax

```
@ option { binding = verbose, long = "verbose", type = bool, global = true }
```

## Model

A program with subcommands has a command tree. A global option or operand is
declared once at the root and is inherited by every command below it: the
record each command sees is its own fields together with the root’s global
ones. `global = true` (la `ubique = verum`) is the field that
puts a declaration in that inherited set. With subcommands, the generated help
lists it under `Global Options`, and the flag is written before the
subcommand name. The exemplum marks a `verbose` switch global on a root
with no subcommands, which is legal and declares the flag at the only level
there is.

## Recommended Patterns

- Declare a flag every command shares on the root `@ cli` entry:
  `@ option { binding = verbose, long = "verbose", type = bool, global = true }`.
- Read it from any command’s record, `args.verbose`, without
  redeclaring it.
- Keep a command’s own flags local; give them names the globals do not
  use.

## Common Mistakes

- **Declaring a global on a command
  (`E0798`, `E0797`):** global options and operands belong
  on the `@ cli` entry point, and the command-level form is also
  reported as `E0788`.
- **Reusing a global’s binding in a command
  (`E0806`, `E0805`):** a command-local option or operand
  may not collide with a global name.
- **Thinking it applies only to options:** operands may be global
  too, with the same placement rule.
- **Writing the Latin spelling in an English file
  (`E1834`):** `ubique = true` is refused; the English field
  is `global`.

## Grammar

```ebnf
annotation_field ::= ANNOTATION_FIELD_NAME '=' (expression | concrete_type)
```

## Example

```fab
@ cli { name = "ubique-smoke" }
@ option { binding = verbose, short = "v", long = "verbose", type = bool, description = "Global verbose flag", global = true }
main args args {
    let _ ? ← args
}
```

See also: [`option`](option.md), [`operand`](operand.md).

Fetch list: https://faberlang.org/agents/index.md
