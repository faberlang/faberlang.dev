# implements

Declares that a type implements one or more `interface` contracts.

**Term** `implements` · **Kind** `keyword` · **Category** `class`

## Syntax

```
class <name> implements <interface-list> <block>
```

## Model

`implements` is a declared relation between a class C and a contract
I, written C <: I. It is nominal: nothing is inferred from the shape of
C. Declaring it obliges the class to provide every method of I at the same
signature, and the checker verifies that obligation at the class, not at the
use site. Contracts add behaviour; they do not add inheritance, and a class has
no parent.

## Recommended Patterns

  - List the contract after the class name:
        `class Civis implements Nominatum { ... }`.
  - Implement several contracts with commas:
        `implements A, B`.
  - Match each method exactly: the same name, parameter types and result
        type as the interface declares.

## Common Mistakes

  - **Leaving a required method out, or changing its signature
        (`E0895` / `E0893`):** every signature in the interface
        must have a matching body in the class.
  - **Naming a contract that does not exist (`E0528`).**
  - **Looking for inheritance (`E0329`):**
        `class C extends B` is not syntax; share behaviour through an
        interface and composition.

## Grammar

```ebnf
genus_decl ::= 'class' IDENTIFIER generic_params? ('implements' contract_ref ((',' | '∩') contract_ref)*)? '{' genus_member* '}'
contract_ref ::= IDENTIFIER ('<' type_annotation (',' type_annotation)* '>')?
```

## Example

```fab
import from "norma:console"

interface Nominatum {
    fn plenum() → string
}

class Civis implements Nominatum {
    mut string nomen

    fn plenum() → string {
        return "§"(self.nomen)
    }
}

main {
    let Civis civis ← Civis { nomen = "Aurelia" }
    console.out ⇇ "§\n"(civis.plenum())
}
```

See also: [`class`](class.md), [`interface`](interface.md).

Fetch list: https://faberlang.org/agents/index.md
