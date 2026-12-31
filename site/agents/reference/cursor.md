# cursor

The generator posture word marks a synchronous stream function.

**Term** `cursor` · **Kind** `keyword` · **Category** `async`

## Syntax

```
fn name() generator → T
```

## Model

A cursor is the reading end of a sequence: it presents values
$`x_1, x_2, \dots`$ in order and is consumed by a loop. A function becomes a
producer of one by the posture word `generator` (Latin `fiunt`),
written after the parameter list and before `→`, and its call returns the
cursor. The type is spelled `generator<T>` in English and
`fiunt<T>` in Latin. The word `cursor` once also named a
function annotation; that spelling is retired and the posture replaces it.

## Recommended Patterns

- Write `fn stream() generator → signed` for a synchronous stream
  and `stream → signed` for an asynchronous one.
- Read it with `for from stream() let x`, or take it as a
  parameter typed `generator<signed>`.
- Collect it with `stream() ↦ list<signed>` when every item is
  needed at once.

## Common Mistakes

- **Writing the retired annotation (`E0293`):**
  `@ cursor` before a function is refused; write
  `generator` after the parameters.
- **Misplacing the posture word (`E0289`,
  `E0327`):** the order is `stream`, never
  `generator async`, and the posture goes before `→`,
  not after the return type.
- **Treating the call as one value (`E0877`,
  `E0900`):** `let signed x ← stream()` binds an iterator to
  a `signed`.
- **Using `yield` in an ordinary function
  (`E0850`):** only a `generator` body may yield.

## Grammar

```ebnf
callable_posture ::= 'async' | 'generator' | 'stream'
cede_stmt ::= 'yield' ('await' expression | expression)
```

## Example

```fab
import from "norma:console"

fn stream() generator → signed {
    yield 1
    yield 2
}

main {
    console.out ⇇ "§\n"(stream())
}
```

See also: [`generator`](generator.md), [`async`](async.md), [`yield`](yield.md).

Fetch list: https://faberlang.org/agents/index.md
