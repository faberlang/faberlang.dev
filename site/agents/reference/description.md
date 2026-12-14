# description

Attaches a description string to CLI metadata.

**Term** `description` · **Kind** `keyword` · **Category** `cli`

## Syntax

```
@ description <string>
```

## Model

A command-line program has a small interface record: a name, a description,
options, operands and subcommands. `@ description "text"` fills the
description slot with a string. It is metadata, not code: nothing in the entry
body runs because of it. The generated `-h` output prints it under the
usage line, and a `@ command` function's description is the text shown
beside that command in the `Commands` list.

In an English file the word is `description`; the Latin
`descriptio` is the canonical key that the Latin reader locale spells
as written. The exemplum is declaration-only: the entry
body is empty and prints nothing.

## Recommended Patterns

  - Put one sentence under the program's `@ cli` line:
        `@ description "Copy files"`.
  - Describe each `@ command` function the same way, so the command
        list explains itself.
  - Describe an individual option or operand with the
        `description` field of its record
        (`@ option { binding = verbose, long = "verbose", type = bool,
        description = "Verbose mode" }`), not with a second
        `@ description`.

## Common Mistakes

  - **Writing the Latin word in an English file (`E0355`):**
        `@ descriptio "x"` is an annotation this reader locale does not
        declare; each locale spells the annotation in its own words.
  - **Describing nothing:** without an `@ cli` entry or an
        `@ command` function the line is accepted and never used.
  - **Expecting it to do anything at run time:** it only feeds the
        generated help; the entry body is unaffected.

## Grammar

```ebnf
annotation_sugar ::= '@' annotation_name (NEWLINE | NON_NEWLINE_TOKEN+ NEWLINE?)
```

## Example

```fab
@ cli { name = "descriptio-smoke" }
@ description "Short CLI description"
main args args {
}
```

See also: [`version`](version.md).

Fetch list: https://faberlang.org/agents/index.md
