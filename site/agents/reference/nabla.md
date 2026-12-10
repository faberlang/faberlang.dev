# ∇

Postfix ∇ parses a gradient request with optional selected places, but semantic support is not implemented.

**Term** `∇` · **Kind** `operator` · **Category** `type`

## Syntax

```
call() ∇ [place, ...] or call() ∇
```

## Model

Postfix `∇` is the surface for a gradient request: for a differentiable
f(x, y), `f(x, y) ∇ [x, y]` asks for the partial derivatives

```text

  ( (∂ f)/(∂ x),  (∂ f)/(∂ y) )

```

with respect to the places listed, in the order written: the bracketed
selector selects places for the gradient, and the bare form
`f(x, y) ∇` names none. The syntax parses, but both forms
do not compute a gradient: semantic analysis refuses every form with
`E0888`, and the postfix gradient is parse-only. Gradients that
do exist come from the compile-time reverse-mode route instead.

## Recommended Patterns

  - Mark the primal with `@ faber { lane = "air" }` and
        `@ faber backward "name"`; the compiler synthesizes the
        companion `name`.
  - Call the companion with the primal's arguments, then a `void`
        residual placeholder, then the upstream value, and read the result as
        a tuple of gradients.
  - Expect the `∇` surface to stay a request, not a computation.

## Common Mistakes

  - **Using `∇` to compute a gradient (`E0888`):**
        both `product(x, y) ∇ [x, y]` and the bare
        `product(x, y) ∇` are refused.
  - **Writing an empty selector (`E0158`):**
        `f(x) ∇ []` must name at least one primal argument.
  - **Calling the companion with the primal's arguments only
        (`E1323`):** the synthesized function also takes the residual
        placeholder and the upstream value.

## Grammar

```ebnf
gradient_expr ::= call_expr ('∇' gradient_selection?)?
gradient_selection ::= '[' gradient_place (',' gradient_place)* ']'
gradient_place ::= expression
```

## Example

```fab
fn product(float x, float y) → float {
    return x * y
}

main {
    let float x ← 2.0
    let float y ← 3.0
    let _ derivative ← product(x, y) ∇ [x, y]
}
```

Fetch list: https://faberlang.dev/agents/index.md
