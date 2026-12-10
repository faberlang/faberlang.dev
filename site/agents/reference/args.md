# args

Binds command-line arguments for an entry point.

**Term** `args` · **Kind** `keyword` · **Category** `function` · **Also** `main args`

## Syntax

```
main args <name> <block> | fn <name>() args <name> <block>
```

## Model

A command-line program is a function from its parsed arguments to an exit
status. `main args name` binds `name` to a record whose fields
are the bindings declared by the annotations above the entry
(`@ option`, `@ operand`): the annotations are the schema and the
record is its parsed value. The example declares no option or operand, so
its record has no fields.

## Recommended Patterns

  - Declare the interface with annotations above the entry and read each
        binding as a field: `@ operand { type = int, binding = code
        }` is read as `args.code`.
  - The name after `args` is an ordinary binding; `args` and
        `argv` are both common.
  - Pair it with `exit` when a parsed value decides the status:
        `main args args exit args.code`.

## Common Mistakes

  - **Putting `@ cli` on the wrong thing (`E0787` /
        `E0808`):** `@ cli` annotates only the `main`
        entry, and that entry must be spelled `main args name`, not
        plain `main`.
  - **Declaring two CLI entries (`E0791`):** a program has one
        `@ cli` entry.
  - **Repeating a binding or a flag (`E0790` /
        `E0796`):** every option and operand needs its own binding, and
        each short flag can be used once.
  - **Reading a binding nothing declared (`E0511`):**
        `args.missing` is an unknown record field.

## Grammar

```ebnf
entry_header ::= ('args' IDENTIFIER)? 'async'? ('exit' expression)?
incipit_stmt ::= 'main' entry_header block_stmt
```

## Example

```fab
@ cli { name = "argumenta-smoke" }
@ description "argumenta exemplum"
main args args {
}
```

See also: [`main`](main.md), [`cli`](cli.md), [`command`](command.md), [`option`](option.md), [`operand`](operand.md).

Fetch list: https://faberlang.dev/agents/index.md
