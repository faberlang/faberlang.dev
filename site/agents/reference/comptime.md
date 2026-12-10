# comptime

Computes a module constant's value at build time.

**Term** `comptime` · **Kind** `keyword` · **Category** `comptime`

## Syntax

```
const <type> <name> = comptime { … return <value> }
```

## Model

`comptime { ... }` (Latin `praefixum`) is staging: a block that
is evaluated once, while the program is built, and replaced by the value it
`return`s. A module constant defined by it is the literal
c = eval(body), so the running program never executes the
body. The body is ordinary Faber with loops, `if`, locals, collections,
class values and calls to pure functions. Constants may read other constants;
the build evaluates them in dependency order, so a constant may even be
declared before the one it uses.

The build is a restricted machine. It runs no input or output, no `call`,
and no `async` code, it cannot read the locals of an enclosing function,
and a body that does not finish within its time limit is stopped.

## Recommended Patterns

  - Use `const T NAME = comptime { ... return v }` for tables and
        derived constants that would otherwise be rebuilt on every run.
  - Keep the helpers the body calls small, pure functions in the same
        module.
  - Fold a plain constant from a build-time one with an ordinary
        `=`, as in `const int DUPLEX = SUMMA * 2`.

## Common Mistakes

  - **Using it outside a constant initializer (`E1657`):**
        `let int x ← comptime { ... }` is refused; it is legal only
        as the initializer of a `const`, at module or block level, or
        of a class field default.
  - **Writing the retired call form (`E0407`):**
        `comptime(4 * 1024)` is refused, and a plain expression needs
        no marker at all.
  - **Reaching I/O, `call` or an enclosing local
        (`E1654`, `E1655`, `E1652`):** the build rejects
        the constant and names the chain that got there.
  - **Calling a function in a plain constant (`E1632`):**
        `const int M = 3 + side()` is not a compile-time constant;
        use `comptime`.

## Grammar

```ebnf
praefixum_expr ::= 'comptime' block_stmt
const_init ::= insere_expr | expression
```

## Example

```fab
import from "norma:console"

class Punctum {
    let int x
    let int y
}

fn quadratum(int n) → int {
    return n * n
}

const int SUMMA_QUADRATORUM = comptime {
    mut int total ← 0

    for range 1 ‥ 11 let i {
        total ← total + quadratum(i)
    }

    return total
}

const list<int> PRIMI = comptime {
    mut list<int> found ← empty

    for range 2 ‥ 30 let n {
        mut bool isPrime ← true

        for range 2 ‥ n let d {
            if n % d ≡ 0 {
                isPrime ← false
            }
        }

        if isPrime {
            found.append(n)
        }
    }

    return found
}

const string LINEA = comptime {
    mut string stripe ← ""

    for exclusive 8 let i {
        stripe ← stripe + "="
    }

    return stripe
}

const Punctum ORIGO = comptime {
    return Punctum { x = SUMMA_QUADRATORUM % 10, y = -3 }
}

const int DUPLEX = SUMMA_QUADRATORUM * 2

main {
    console.out ⇇ "§\n"( SUMMA_QUADRATORUM)
    console.out ⇇ "§\n"( PRIMI)
    console.out ⇇ "§\n"( LINEA)
    console.out ⇇ "§\n"( ORIGO.x)
    console.out ⇇ "§\n"( ORIGO.y)
    console.out ⇇ "§\n"( DUPLEX)
}
```

See also: [`const`](const.md), [`embed`](embed.md), [`return`](return.md).

Fetch list: https://faberlang.dev/agents/index.md
