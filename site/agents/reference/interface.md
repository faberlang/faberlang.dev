# interface

Declares a behavioral contract with method signatures.

**Term** `interface` · **Kind** `keyword` · **Category** `class`

## Syntax

```
interface <name> [<type-params>] <block>
```

## Model

An `interface` is a contract: a set of method signatures
{  m_i : \sigma_i  } with no bodies and no data. A class satisfies it
nominally, by declaring `implements I` and supplying every method at
exactly that signature; the class is then usable wherever `I` is
expected, and a caller sees only the declared signatures.

## Recommended Patterns

  - Declare signature-only methods:
        `interface Figurabile { fn depinge() → void }`.
  - Take the interface as a parameter type, `fn show(Figurabile x)`,
        so any implementer is accepted.
  - Keep a contract small; a class can implement several, as in
        `implements A, B`.

## Common Mistakes

  - **An implementer that lacks a method, or differs in signature
        (`E0895` / `E0893`).**
  - **Expecting structural satisfaction (`E0877`):** a class
        that has the right methods but no `implements` clause is not
        accepted as the interface.
  - **Putting data or a body in the interface
        (`E0143`):** a field or a method body is a parse error; only
        signatures belong here.
  - **Calling past the contract (`E0547`):** through an
        interface value only the declared methods exist.

## Grammar

```ebnf
implendum_decl ::= 'interface' IDENTIFIER generic_params? '{' (implendum_size_decl | implendum_method_decl)* '}'
implendum_method_decl ::= annotation* 'fn' IDENTIFIER '(' param_list ')' func_modifier* callable_posture? return_clause? alternate_exit_clause?
```

## Example

```fab
import from "norma:console"

interface Figurabile {
    fn depinge() → void
}

class Circulus implements Figurabile {
    mut int radius = 10

    fn depinge() → void {
        console.out ⇇ "§\n"("circulus radius: §"(self.radius))
    }
}

class Quadratum implements Figurabile {
    mut int latus = 5

    fn depinge() → void {
        console.out ⇇ "§\n"("quadratum latus: §"(self.latus))
    }
}

main {
    let Circulus circulus ← Circulus { radius ← 25 }
    let Quadratum quadratum ← Quadratum { latus ← 15 }
    circulus.depinge()
    quadratum.depinge()
}
```

See also: [`class`](class.md), [`implements`](implements.md).

Fetch list: https://faberlang.org/agents/index.md
