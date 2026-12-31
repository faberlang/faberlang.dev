# space

Declare a finite space and visit typed points in it.

**Term** `space` · **Kind** `keyword` · **Category** `type` · **Also** `point`

## Syntax

```
space Patch<size Side> { axis size edge ∈ [2, 4, 8] }
```

## Model

A space declares ordered axes and a finite domain. A point carries the axis
values for one member. A `with` predicate includes members, while
`without` excludes the entire matching predicate. A method reads the
point’s axes; it does not add a dimension. A space is distinct from a tensor.

## Positions and values

In `for from Patches at [i, j] let [e, c]`, `i` and `j`
are zero-based positions, while `e` and `c` are axis values. A
hole does not renumber the remaining positions. `let p` instead binds
one point, whose values and method are accessed as `p.edge` and
`p.samples()`.

## Size witnesses

The `size Side` parameter is a compile-time witness. Writing
`Patch<size 16>` specializes the space using that witness. An axis
value obtained from a runtime point is a value, not a new specialization.
The word `axis` also has existing tensor and kernel uses; `with`
also joins ordinary lockstep sources.

## Grammar

```ebnf
spatium_decl ::= 'space' IDENTIFIER generic_params? ('{' space_member* '}' | '=' space_expr)
punctum_type ::= 'point' '<' space_expr '>'
```

## Example

```fab
space Patch<size Side> {
    axis size edge ∈ [2, 4, 8]
    axis size channels ∈ [1, 3, 4]
    with Side % edge ≡ 0
    without edge ≡ 4 and channels ≡ 3
    fn samples() → size ∴ edge * edge * channels
}

space Patches = Patch<size 16>

fn inspect(point<Patches> p) → unsigned {
    return p.samples()
}

fn visit() → void {
    for from Patches at [i, j] let [e, c] {
        let unsigned ? ← e * e * c
    }

    for from Patches let p {
        let unsigned ? ← inspect(p)
    }
}

main {
    visit()
}
```

See also: [`axis`](axis.md), [`for`](for.md).

Fetch list: https://faberlang.org/agents/index.md
