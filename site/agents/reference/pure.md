# pure

Marks a function, closure, or function type as effect-free.

**Term** `pure` · **Kind** `modifier` · **Category** `function`

## Syntax

```
fn <name>(...) pure → <type>
```

## Model

`pure` (Latin `purus`) is an effect contract: the result is a
function of the arguments, so a call performs no host effect and changes
nothing it does not own. The body may change its own locals and its
`mut` parameters, as `accumulate` does, because those are the
call’s own state; it may not do input or output, change a captured binding, or
call anything that is not itself `pure`. Unmarked helpers in the same
module are inferred, so the word is needed mainly at boundaries such as
function types.

## Recommended Patterns

- Mark computations that must stay deterministic `pure`, and
  keep input and output in the entry.
- Write the qualifier on callback types,
  `type PureCallback = (signed) pure → signed`, so only
  effect-free functions are accepted.
- An unmarked same-module function that has no effects already coerces to
  a `pure` type, so a helper needs no annotation for that alone.

## Common Mistakes

- **Doing output in the body (`E0981`):** printing and other
  ambient host effects are refused.
- **Calling an impure function (`E0982`), or storing one in
  a `pure` type (`E0877`):** every callee must be
  `pure` too.
- **Making it asynchronous (`E0979`) or mutating a
  captured binding (`E0980`):** neither fits a pure call.

## Grammar

```ebnf
callable_purity ::= ('capture' | 'static' | 'readonly' | 'pure')+
func_modifier ::= 'arena' | 'args' IDENTIFIER | 'errors' IDENTIFIER | 'exit' (IDENTIFIER | NATURAL) | 'static' | 'readonly' | 'throws' | 'options' IDENTIFIER | 'pure'
function_type ::= '(' type_list? ')' callable_purity? '→' type_annotation alternate_exit_clause?
```

## Example

```fab
import from "norma:console"

fn accumulate(mut signed acc, signed delta) pure → signed {
    let signed res ← acc + delta
    acc ← res
    return res
}

type PureCallback = (signed) pure → signed

main {
    mut signed x ← 10
    let (signed) pure → signed inc ← fn (signed n) pure → signed ∴ n + 1
    let (signed) → signed plain ← inc
    let PureCallback ∪ none opt ← fn (signed n) pure → signed ∴ n + 2

    if opt ⊭ none {
        console.out ⇇ "§\n"(opt(5))
    }

    let string ∪ (signed) pure → signed mixed ← fn (signed n) pure → signed ∴ n + 2

    if mixed ⊨ string {
        console.out ⇇ "§\n"(mixed)
    }
    else {
        console.out ⇇ "§\n"(mixed(3))
    }

    console.out ⇇ "§\n"(accumulate(mut x, 5))
    console.out ⇇ "§\n"(x)
    console.out ⇇ "§\n"(plain(7))
}
```

See also: [`capture`](capture.md), [`readonly`](readonly.md).

Fetch list: https://faberlang.org/agents/index.md
