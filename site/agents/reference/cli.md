# cli

Declares the root of a command-line interface.

**Term** `cli` · **Kind** `annotation` · **Category** `cli`

## Syntax

```
@ cli { name = "example" }
```

## Model

A command-line program is a parser $`\mathrm{argv} \to \mathit{args}`$ followed
by a body. The annotations declare the parser. `@ cli { name = ... }`
on a `main args args` entry names the program; each `@ option`
adds a named flag, each `@ operand` a positional value, and
`@ command` on a function adds a subcommand that `@ alias` can
give a short name. The body never sees raw text: it reads a typed record,
`args.verbose` or `args.nomen`, whose fields come from the
`binding` names. An option marked `global = true` on the root is
visible in every command. The compiler checks the whole surface at once, so a
duplicate name or a misplaced annotation is a compile error, not a usage
surprise found later by a user.

Each annotation stack binds to the declaration directly below it, which is why
the command functions come first in this file and the root `@ cli`
entry last.

## Recommended Patterns

- For a one-command tool, stack `@ cli`, `@ version`,
  `@ description` and the `@ option` lines above
  `main args args`.
- For subcommands, write one `fn name() args args → void` per
  command with its `@ command`, optional `@ alias` and
  `@ operand` lines, then the root entry with an empty body.
- Declare a flag shared by every command once, on the root, with
  `global = true`, and read it as `args.verbose`.

## Common Mistakes

- **Putting `@ cli` on a function (`E0787`):** it may
  annotate only a `main` entry point. Writing it above a
  `@ command` function attaches it there.
- **Skipping the `args` record (`E0789`,
  `E0808`):** a command that takes ordinary parameters is refused,
  and so is a `@ cli` entry written as plain `main`
  without `args <name>`.
- **Reusing a name:** a duplicate binding is `E0790`, a
  long flag `E0794`, a short flag `E0796`, a command
  `E0793` and an alias `E0792`.
- **Giving the root of a subcommand program a body
  (`E0816`):** with commands declared, the root entry must be
  empty.

## Grammar

```ebnf
braced_annotation ::= '@' annotation_name '{' annotation_field_list? '}'
annotation_sugar ::= '@' annotation_name (NEWLINE | NON_NEWLINE_TOKEN+ NEWLINE?)
```

## Example

Expected warning W0010. The CLI root requires a named argument binding, but the subcommands consume the arguments and the root body must remain empty.

```fab
import from "norma:console"

class Sink {
    fn value() → signed { return 7 }
}

@ public
@ command { name = "greet" }
@ alias "g"
@ description "Greet by name"
@ operand { type = string, binding = nomen, description = "Name to greet" }
fn greet() args args → void {
    let Sink s ← Sink {}
    console.out ⇇ "§\n"(s.value())

    if args.verbose {
        console.out ⇇ "§\n"("verbose")
    }

    console.out ⇇ "§\n"("Salve, §!"(args.nomen))
}

@ public
@ command { name = "version" }
@ alias "v"
fn version() → void {
    console.out ⇇ "§\n"("exemplum v0.1.0")
}

@ cli { name = "exemplum" }
@ version "0.1.0"
@ description "Faber CLI framework smoke exemplum"
@ option { binding = verbose, short = "v", long = "verbose", type = bool, description = "Enable verbose output", global = true }
main args args {
}
```

See also: [`command`](command.md), [`commands`](commands.md), [`option`](option.md), [`operand`](operand.md), [`args`](args.md), [`description`](description.md), [`global`](global.md), [`version`](version.md), [`alias`](alias.md).

Fetch list: https://faberlang.org/agents/index.md
