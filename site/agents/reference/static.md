# static

Marks a function, method, closure, or function type as allocation-free.

**Term** `static` · **Kind** `modifier` · **Category** `function`

## Syntax

```
fn <name>(...) static → <type>
```

## Model

`static` (Latin `generis`) is an allocation contract: the body
creates no dynamic host values. The rule is closed under calls. A `static` body may call only
`static` callables, and it may not allocate unbounded collections or
class values, or capture. It is orthogonal to `pure`, so a function can
be one, the other, or both, as `double` is.

## Recommended Patterns

- Mark small numeric helpers `static` and compose them:
  `double(n) + 1` stays allocation-free.
- Use scalars and bounded buffers such as `list<signed, [4]>` inside
  such a function; they have a fixed size.
- Write the qualifier on function types as well, so a callback type
  promises it, as `StaticCallback` does.

## Common Mistakes

- **Allocating inside the body (`E1809`):** an unbounded
  `list` or a class value is rejected.
- **Calling something that is not `static`
  (`E1810`):** the callee must carry the contract too.
- **Combining it with capture or asynchrony
  (`E1811` / `E1812`):** a closure cannot be both
  `static` and `capture`, and the function cannot be
  asynchronous.

## Grammar

```ebnf
callable_purity ::= ('capture' | 'static' | 'readonly' | 'pure')+
func_modifier ::= 'arena' | 'args' IDENTIFIER | 'errors' IDENTIFIER | 'exit' (IDENTIFIER | NATURAL) | 'static' | 'readonly' | 'throws' | 'options' IDENTIFIER | 'pure'
function_type ::= '(' type_list? ')' callable_purity? '→' type_annotation alternate_exit_clause?
```

## Example

```fab
import from "norma:console"

fn double(signed x) pure static → signed {
    return x * 2
}

type StaticCallback = (signed) pure static → signed

main {
    let (signed) static → signed inc ← fn (signed n) static → signed ∴ n + 1
    let (signed) → signed plain ← inc
    let StaticCallback ∪ none opt ← fn (signed n) pure static → signed ∴ double(n) + 1

    if opt ⊭ none {
        console.out ⇇ "§\n"(opt(4))
    }

    let string ∪ (signed) static → signed mixed ← fn (signed n) static → signed ∴ n + 3

    if mixed ⊨ string {
        console.out ⇇ "§\n"(mixed)
    }
    else {
        console.out ⇇ "§\n"(mixed(5))
    }

    console.out ⇇ "§\n"(double(6))
    console.out ⇇ "§\n"(plain(7))
}
```

See also: [`pure`](pure.md), [`capture`](capture.md), [`readonly`](readonly.md).

Fetch list: https://faberlang.org/agents/index.md
