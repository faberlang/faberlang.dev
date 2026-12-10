# operand

Declares a CLI operand annotation.

**Term** `operand` · **Kind** `keyword` · **Category** `cli`

## Syntax

```
@ operand [rest] <type> <binding> [description "..."] [global] [coalesce <default>]
```

## Model

The positional part of a command line is an ordered tuple: operand i is the
i-th argument that is not an option. `@ operand { ... }` declares
one component of that tuple with a `binding` (the field name the entry
reads from its `args` record), a `type`, and optionally a
`description`, a `coalesce` default, and `rest = true`.
A `rest` operand is the tail of the tuple: it collects every remaining
argument into a list, so it must be the last operand and there can be only one.
Without a default an operand is required. The exemplum declares an
`input` operand and a `files` rest operand; its body is empty
and the case only checks the program.

## Recommended Patterns

  - Declare operands in the order the user types them, a required one
        first: `@ operand { type = string, binding = input,
        description = "Input path" }`.
  - Collect a variable tail with one final
        `@ operand { rest = true, type = list<string>, binding = files
        }`.
  - Give an optional operand a default with
        `coalesce = "x"`, and read it as `args.input`.

## Common Mistakes

  - **Declaring an operand after the rest operand
        (`E0812`, `E0814`):** the rest operand must be final, and
        a second one is `E0795`.
  - **Reusing a binding (`E0790`):** each operand and option
        needs its own name, across both kinds.
  - **Leaving out a required field (`E0807`):** `binding`
        and `type` must be set.
  - **Writing the Latin field names in an English file
        (`E0355`, `E1834`):** `@ operandus` and
        `ceteri = verum` belong to the Latin reader; English spells
        them `@ operand` and `rest = true`.
  - **Omitting a required operand when running:** `faber run`
        refuses the run (`E1742`).

## Grammar

```ebnf
braced_annotation ::= '@' annotation_name '{' annotation_field_list? '}'
annotation_field ::= ANNOTATION_FIELD_NAME '=' (expression | concrete_type)
```

## Example

```fab
@ cli { name = "operandus-smoke" }
@ operand { type = string, binding = input, description = "Input path" }
@ operand { rest = true, type = string, binding = files, description = "Extra files" }
main args args {
}
```

See also: [`option`](option.md), [`cli`](cli.md), [`command`](command.md), [`rest`](rest.md), [`global`](global.md).

Fetch list: https://faberlang.org/agents/index.md
