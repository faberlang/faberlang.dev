# int

Primitive integer number type.

**Term** `int` · **Section** KEYWORDS · **Also resolves** `integer`

## Syntax

```
int
```

## What this teaches

- Primitive integer number type.
- Related keywords: float, ↦

## Common mistakes

- Using `int` comparison methods on non-numeric types — `.abs()`, `.sign()`, `.minimum()`, `.maximum()` are int-only intrinsics.

## Grammar

```
value.abs() | value.sign()
value.minimum(other) | value.maximum(other)
Integer counterpart to float-comparatio.fab; Wasm tier Runnable.
```

## Expected output

```
Smoke asserts exit 0 only.
```

## Example

```fab
main {
    let int value ← -7
    let int absolutus ← value.abs()
    let int signum ← value.sign()
    let int minor ← value.minimum(3)
    let int maior ← value.maximum(3)
    print absolutus, signum, minor, maior
}
```

See also: [`float`](float.md), [`↦`](↦.md).

Fetch list: https://faberlang.dev/agents/index.md
