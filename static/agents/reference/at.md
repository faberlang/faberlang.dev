# at

One shared at [i] coordinate on a lockstep list walk.

**Term** `at` · **Section** KEYWORDS

## Syntax

```
for from <a> with <b> at [i] let <x> with <y> { }
```

## What this teaches

- the optional `at [i]` clause names the walk's shared index — ONE coordinate for the whole series, whether N is 2 or 3
- on one list the coordinate clause still requires a shaped iterable (tensor/matrix rank); on a list zip it is exactly the shared index

## Common mistakes

- writing `at [i, j]` for two sources — the coordinate count never grows with N; that spelling is a check error on a list zip

## Example

```fab
main {
    let list<string> labels ← ["a", "b", "c"]
    let list<int> values ← [1, 2, 3]

    for from labels with values at [i] let label with value {
        print i
        print label
    }

    let list<i16> bases ← [100, 200]
    let list<i8> keys ← [1, 2]
    let list<i8> payloads ← [10, 20]

    for from bases with keys with payloads at [slot] let base with key with payload {
        let int total ← ((slot ↦ i8) + base) + (key + payload)
        print total
    }
}
```

See also: [`at`](at.md), [`for`](for.md), [`from`](from.md).

Fetch list: https://faberlang.dev/agents/index.md
