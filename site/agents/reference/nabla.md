# ∇

The parser recognizes a gradient request. Faber 1.45.0 rejects it with E0888.

**Term** `∇` · **Kind** `operator` · **Category** `type`

## Syntax

```
f(x, y) ∇ [x, y]
```

## Usage

The postfix request shown below has no executable lowering. For supported differentiable operations, use an AIR function and a generated backward companion. A call to the companion supplies the primal arguments, any saved residual and the upstream cotangent. Use `null` when the companion expects no saved residual.

## Grammar

```ebnf
gradient_expr ::= call_expr ('∇' gradient_selection?)?
gradient_selection ::= '[' gradient_place (',' gradient_place)* ']'
gradient_place ::= expression
```

## Example

Expected rejection E0888. The example demonstrates the unsupported postfix request.

```fab
fn product(float x, float y) → float {
    return x * y
}

main {
    let float x ← 2.0
    let float y ← 3.0
    let _ ? ← product(x, y) ∇ [x, y]
}
```

Fetch list: https://faberlang.org/agents/index.md
