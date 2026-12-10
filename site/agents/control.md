# Control

`if`, `elif`, and `else` choose a branch without parentheses around the
condition. A value conditional can use `when c then a else b` or the glyph
spelling `c ✓ a ✗ b` (`?:` is `E0383`). `when` remains available as an
ordinary name when it does not form a conditional. `for from`
walks a collection, `while` repeats while a condition holds, and `until`
repeats until a condition becomes true.

```faber locale=en
import from "norma:console"

main {
    let int score ← 85
    if score ≽ 90 {
        console.print("A")
    }
    elif score ≽ 80 {
        console.print("B")
    }
    else {
        console.print("C")
    }
    let string status ← when score ≽ 70 then "pass" else "fail"
    console.print(status)

    let list<int> nums ← [1, 2, 3]
    for from nums let item {
        console.print("§"(item))
    }
    mut int n ← 0
    while n ≺ 2 {
        n ← n + 1
    }
    console.print("§"(n))
}
```

## `match` vs. `switch`

`match` dispatches over **closed sets** only (unions, enums, variants; an open
scrutinee is `E0870`). Use `switch` for open values such as `int` or `string`:

```faber locale=en
import from "norma:console"

enum Mode {
    Fast,
    Safe
}

main {
    let Mode mode ← Mode.Fast
    match mode {
        case Fast {
            console.print("fast")
        }
        case Safe {
            console.print("safe")
        }
    }

    let int code ← 2
    switch code {
        case 1 {
            console.print("one")
        }
        case 2 {
            console.print("two")
        }
        default {
            console.print("other")
        }
    }
}
```

## Ranges, lockstep `with`, nested clauses, and loop guards

- `for exclusive n let i` counts `0` up to `n - 1`; `for inclusive n let i`
  counts `0` through `n`; `for ∞ [step k] let i` is a host unbounded loop
  (banned in kernels).
- `with` walks several sources in lockstep with one binder per source joined
  the same way (lists must have equal length).
- A comma opens the next nested loop inward; each clause after a comma starts
  with `from`, `range`, `exclusive`, or `inclusive` (a bare `for from a, b` is
  `E0176`).
- Single-clause and lockstep `for` heads accept an optional termination guard
  (`while <cond>` breaks when false; `until <cond>` breaks when true) and an
  optional filter guard (`if <cond>` skips non-matching iterations).

```faber locale=en
import from "norma:console"

main {
    let list<string> labels ← ["one", "two", "three"]
    let list<int> values ← [1, 2, 3]
    for from labels with values let label with value {
        console.print("§: §"(label, value))
    }

    for exclusive 4 let i if i % 2 ≡ 0 {
        console.print("even: §"(i))
    }

    for inclusive 3 let i {
        console.print("inc: §"(i))
    }

    for ∞ let i until i ≡ 3 {
        console.print("unbounded: §"(i))
    }

    for exclusive 2, exclusive 2 let row, col {
        console.print("§,§"(row, col))
    }
}
```

## Threaded lane loops

A `thread` loop (`for from t at [i] thread lane let v { … }`) runs its
iterations as independent lanes. `continue` skips the rest of one lane; `break`
and a plain `return` are refused (`E0847`, `E1035`). `return thread` ends the
current lane from any depth of the lane body, takes no value (`E1039`), and is
refused outside a thread loop (`E1038`; lowering is currently pending: `E1037`).

Fetch list: https://faberlang.org/agents/index.md
