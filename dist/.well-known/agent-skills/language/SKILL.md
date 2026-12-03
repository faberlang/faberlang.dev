---
name: "language"
description: "Write Faber in the English reader spelling. Start at the agent canon and follow its links."
---

# Faber language shape

## Use this skill when

- writing or reviewing `.fab` source
- translating an idea from another language into Faber
- explaining a diagnostic

## Authority

Fetch https://faberlang.dev/agents/index.md and follow only the links that page names. That page is the reference hub; start at https://faberlang.dev/agents/tutorial.md, which is the guided read and is written in English.

Meaning lives in HIR. A reader locale is a rendering of that core. One source file uses one pack.

## Signals

| Signal | Rule |
|---|---|
| Type-first | `string name`, `int n` |
| Functions | `fn name(int a) → int` |
| Bind | `←` |
| Equality | `≡` |
| Return | `return` |
| Nullable | `int ∪ none`, and the missing value is `null` |
| Comments | `#` (own line or end-of-line) |

## Do not write

- `name: T`
- `int?`
- `//`

## Programs

- https://faberlang.dev/agents/program.md
- https://faberlang.dev/agents/functions.md
- https://faberlang.dev/agents/types.md
- https://faberlang.dev/agents/errors.md
- https://faberlang.dev/agents/grammar.md

## Related

- skill: `packages`
- skill: `corpus`
- https://faberlang.dev/install.md
