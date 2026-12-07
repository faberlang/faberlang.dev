# class

Declares a concrete type with fields and methods.

**Term** `class` · **Section** KEYWORDS · **Also resolves** `struct`

## Syntax

```
class <name> [<type-params>] <block>
```

## What this teaches

- Declares a concrete type with fields and methods.
- Related keywords: interface, implements

## Common mistakes

- Confusing a bare field literal (`{ key ← expr }`) with JSON (`{ "key": constant }`); use `GenusName { field ← expr }` to name the class.

## Grammar

```
genusDecl :← 'class' ident '{' fieldDecl* '}'
instance  :← ident '{' fieldInit (',' fieldInit)* '}'
```

## Expected output

```
Field values for Punctum and Persona instances (defaults and overrides).
```

## Example

```fab
class Punctum {
    mut int x
    mut int y
}

class Persona {
    mut string nomen
    # default when omitted at instantiation
    mut int aetas = 0
    mut bool activus = true
}

main {
    # Instantiate with all required fields
    let Punctum p ← Punctum { x ← 10, y ← 20 }
    print p.x
    print p.y

    # Instantiate with required + optional defaults
    let Persona marcus ← Persona { nomen ← "Marcus" }
    print marcus.nomen
    # 0 from default
    print marcus.aetas
    # true from default
    print marcus.activus

    # Override defaults explicitly
    let Persona julia ← Persona { nomen ← "Julia", aetas ← 25, activus ← false }
    print julia.nomen
    print julia.aetas
    print julia.activus
}
```

See also: [`interface`](interface.md), [`implements`](implements.md).

Fetch list: https://faberlang.dev/agents/index.md
