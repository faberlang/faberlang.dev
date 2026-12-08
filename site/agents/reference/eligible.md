# eligible

Eligible blocks retain regular do control flow while marking active placement permission.

**Term** `eligible` · **Section** KEYWORDS

## Syntax

```
do eligible <block> catch <name> <block> while <condition>
```

## Example

```fab
main {
    let int eligible ← 7

    do eligible {
        print eligible
    }

    do eligible {
        throw "stop"
        print "unreachable"
    }
    catch err {
        print "caught"
    }

    let (int) → int f ← fn (int x) → int {
        do eligible {
            return x + 1
        }
    }
    print f(4)
    mut int i ← 0

    do eligible {
        i ↑

        if i ≺ 3 {
            continue
        }

        print i
    } while i ≺ 3
}
```

See also: [`do`](do.md), [`catch`](catch.md), [`all`](all.md), [`device`](device.md).

Fetch list: https://faberlang.dev/agents/index.md
