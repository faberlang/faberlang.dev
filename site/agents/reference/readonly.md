# readonly

Constrains a function not to mutate its receiver or parameters.

**Term** `readonly` · **Section** KEYWORDS

## Syntax

```
fn <name>(...) readonly → <type>
```

## Example

```fab
fn inspect(int x) readonly → int {
    mut int y ← x
    y ↑
    return y
}

# A readonly closure may mutate its own locals but not its captures.
fn run(int x) → int {
    let () capture readonly → int step ← fn () capture readonly → int {
        mut int t ← x
        t ↑
        return t
    }
    return step()
}
```

See also: [`throws`](throws.md).

Fetch list: https://faberlang.dev/agents/index.md
