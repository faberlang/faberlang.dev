# generator

Callable posture for synchronous stream (generator) functions.

**Term** `generator` · **Section** KEYWORDS

## Syntax

```
fn name(…) generator → T
```

## What this teaches

- Preferred stream posture: `generator → T` yields `T` items.
- Yield with statement-initial `yield value` inside the body.

## Common mistakes

- Use the `generator` posture word instead of the retired `@ iterator` annotation.

## Grammar

```
callablePosture :← 'generator'
yieldStmt :← 'cede' expr
```

## Expected output

```
[1, 2]
```

## Example

```fab
+++ toml
locale = "la"
+++ faber
fn stream() generator → int {
    yield 1
    yield 2
}

main {
    print stream()
}
```

See also: [`cursor`](cursor.md), [`yield`](yield.md), [`async`](async.md).

Fetch list: https://faberlang.dev/agents/index.md
