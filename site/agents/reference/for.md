# for

Starts a for-each iteration statement.

**Term** `for` · **Kind** `keyword` · **Category** `loop` · **Also** `iterate`

## Syntax

```
for <mode> <expression> <binding> <block>
```

## Model

A `generator` function denotes a lazy sequence
$`\langle y_0, y_1, \dots \rangle`$ rather than one value: each `yield`
contributes the next term. `for from g() let n { ... }` consumes that
sequence in order, one term per iteration, and ends when the sequence does. The
posture `stream` yields the same kind of sequence
asynchronously and is consumed from an async body such as
`main async`.

## Recommended Patterns

- Declare the producer as
  `fn name(params) generator → T` and write one
  `yield` per term.
- Consume it directly with `for from name(args) let v`; collect
  explicitly when a list is needed, either by appending in the loop or
  with `gen() ↦ list<T>`.
- Use `stream` only when the producer awaits.

## Common Mistakes

- **Assigning a stream to a list (`E0877`):**
  `let list<signed> xs ← gen()` is a type mismatch, because a
  generator call is an iterator, not a list.
- **`yield` outside a generator (`E0850`):** a plain
  function returns its value with `return`.
- **Yielding the wrong type (`E0877`):** every
  `yield` must produce the declared element type.

## Grammar

```ebnf
itera_stmt ::= 'for' (itera_clause (',' itera_clause)* | 'ref' expression) apud_clause? filum_clause? (('mut' | 'let') itera_binding)? (('while' | 'until') expression)? ('if' expression)? statement_body cape_clause?
cede_stmt ::= 'yield' ('await' expression | expression)
```

## Example

```fab
import from "norma:console"

fn grena(signed n) generator → signed {
    for exclusive n let i {
        yield i
    }
}

fn grena_futurum(signed n) stream → signed {
    for exclusive n let i {
        yield i
    }
}

main async {
    console.out ⇇ "§\n"("Sync cursor iteration:")

    for from grena(3) let n {
        console.out ⇇ "§\n"("  numerus: §"(n))
    }

    mut list<signed> effecta ← []

    for from grena(5) let n {
        effecta.append(n * 2)
    }

    console.out ⇇ "§\n"("Sync collected:")
    console.out ⇇ "§\n"(effecta)
    console.out ⇇ "§\n"("Async cursor iteration:")

    for from grena_futurum(3) let n {
        console.out ⇇ "§\n"("  async numerus: §"(n))
    }
}
```

See also: [`from`](from.md), [`ref`](ref.md), [`range (loop)`](range-loop.md).

Fetch list: https://faberlang.org/agents/index.md
