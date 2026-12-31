# arena

Runs a function or method body in a pooled child arena and promotes only its exit values.

**Term** `arena` · **Kind** `modifier` · **Category** `function`

## Syntax

```
fn <name>(...) arena → <type>
```

## Model

`arena` is a contextual postfix function and method modifier (same
spelling in English and Latin). Each call executes its body inside a pooled
child arena attached to the run’s root context, resets all scratch chunks on
exit, and promotes only the returned value (or error-channel payload) into the
caller’s active arena. Scalars, root-owned tensor handles, direct `sret`
wide values, and values already owned outside the child arena pass through
without copying.

## Recommended Patterns

- Mark loop-called builders or analyzers `arena` when they allocate
  temporary records, strings, lists, maps, regexes, or `inf` values
  and return a compact result.
- Combine `arena` with `pure` or `readonly` when the
  function is also effect-free or read-only over its inputs.
- Return promotable values (`class`, records, unions, collections,
  `T ∪ none`, or error channels `⇥ E`) freely; only the
  reachable exit graph is promoted.

## Common Mistakes

- **Combining with `static`, `async`, or
  `generator` (`E1969`):** child-arena scopes are synchronous
  and allocate scratch dynamically.
- **Generic `arena` declarations (`E1970`):** Phase 1
  requires concrete parameter and exit types.
- **Mutating parent-owned inputs (`E1971` /
  `E1972`):** mutable non-scalar parameters and mutable receivers
  cannot be written from inside a child arena.
- **Non-promotable inputs or exits (`E1973` /
  `E1974`):** capturing closures, interfaces, dynamic values, and
  conversation handles cannot cross the arena boundary.

## Grammar

```ebnf
func_modifier ::= 'arena' | 'args' IDENTIFIER | 'errors' IDENTIFIER | 'exit' (IDENTIFIER | NATURAL) | 'static' | 'readonly' | 'throws' | 'options' IDENTIFIER | 'pure'
```

## Example

```fab
import from "norma:console"

class Scratch {
    let signed id
    let list<signed> nums
    let map<string, signed> counts
}

class Counter {
    let signed bias

    fn score(signed seed) readonly arena → signed {
        mut list<signed> tmp ← []

        for exclusive 6 let i {
            tmp.append(seed + i)
        }

        return self.bias + tmp[0] + tmp[5]
    }
}

fn summarize(signed seed) pure arena → signed {
    mut list<signed> nums ← []

    for exclusive 8 let i {
        nums.append(seed + i)
    }

    mut map<string, signed> counts ← empty
    counts["lo"] ← nums[0]
    counts["hi"] ← nums[7]

    let Scratch rec ← Scratch {
        id ← seed,
        nums ← nums,
        counts ← counts
    }

    return rec.id + rec.counts["lo"] + rec.counts["hi"]
}

main {
    mut signed total ← 0

    for exclusive 10 let i {
        total ← total + summarize(i)
    }

    let Counter counter ← Counter { bias ← 3 }
    console.out ⇇ "§ §\n"(total, counter.score(4))
}
```

See also: [`static`](static.md), [`pure`](pure.md), [`readonly`](readonly.md).

Fetch list: https://faberlang.org/agents/index.md
