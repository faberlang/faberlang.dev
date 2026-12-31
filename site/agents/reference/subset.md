# ⊂

Tests strict and inclusive subset and superset relations on sets.

**Term** `⊂` · **Kind** `operator` · **Category** `comparison`

## Syntax

```
<set> ⊂ <set> | <set> ⊆ <set> | <set> ⊃ <set> | <set> ⊇ <set>
```

## Model

Inclusion is the subset order. `a ⊆ b` is $`a \subseteq b`$, a partial
order: reflexive, antisymmetric and transitive. `a ⊂ b` is the strict
form, and `⊃` and `⊇` are the converses. The order is partial, so
two sets can be incomparable (`small ⊆ other` and `other ⊆ small`
may both be false). The empty set is a subset of every set, and equal sets
satisfy the inclusive relations but not the strict ones, whatever their
insertion order. The four glyphs sit at the comparison tier and are backed
one-to-one by `.subset`, `.subseteq`, `.supset` and
`.supseteq`; on ranges they compare the represented point sets.

## Recommended Patterns

- Test containment with the glyph, `small ⊆ big`, and negate a
  strict test as `¬ (big ⊂ small)`.
- Rely on the comparison tier: `small ⊆ big ≡ true` reads as
  $`(\text{small} \subseteq \text{big}) = \text{true}`$, and
  `and` joins whole relations.
- Use `∈` for one element and the inclusion glyphs for a whole
  set.

## Common Mistakes

- **Passing a list, string or scalar (`E1773`):** the
  operands must be sets or ranges.
- **Mixing element types (`E1774`):** a `set<signed>`
  against a `set<string>` is rejected.
- **Writing `<=` (`E0381`):** inclusion has no ASCII
  spelling.
- **Expecting strict inclusion between equal sets:**
  `same ⊂ small` is false while `⊆` holds.

## Grammar

```ebnf
comparison ::= format_expr (('≺' | '≻' | '≼' | '≽' | '∈' | '∉' | '⊂' | '⊆' | '⊃' | '⊇' | '⊏' | '⊑' | '⊐' | '⊒') format_expr)*
```

## Example

```fab
import from "norma:console"

main {
    mut set<signed> small ← empty
    small.add(1)
    small.add(2)

    mut set<signed> big ← empty
    big.add(1)
    big.add(2)
    big.add(3)

    mut set<signed> same ← empty
    same.add(2)
    same.add(1)

    mut set<signed> other ← empty
    other.add(2)
    other.add(4)

    let set<signed> empty_set ← empty

    console.out ⇇ "§ § § §\n"(small ⊂ big, small ⊆ big, big ⊃ small, big ⊇ small)

    console.out ⇇ "§ § § §\n"(small ⊂ same, small ⊆ same, same ⊃ small, same ⊇ small)

    console.out ⇇ "§ § § §\n"(empty_set ⊂ small, empty_set ⊆ small, small ⊃ empty_set, small ⊇ empty_set)
    console.out ⇇ "§ § § §\n"(empty_set ⊂ empty_set, empty_set ⊆ empty_set, empty_set ⊃ empty_set, empty_set ⊇ empty_set)

    console.out ⇇ "§ § § §\n"(small ⊂ other, small ⊆ other, small ⊃ other, small ⊇ other)

    console.out ⇇ "§\n"(small ⊂ big and big ⊇ small)
    console.out ⇇ "§\n"(small ⊆ big ≡ true)
    console.out ⇇ "§\n"(¬ (big ⊂ small))
    console.out ⇇ "§\n"(small.union(other) ⊇ small)
}
```

See also: [`∈`](element-of.md), [`set`](set.md).

Fetch list: https://faberlang.org/agents/index.md
