# internal

Member privacy: `@ private` is module-scoped, `@ internal` is package-scoped, and construction literals require every instance field to be visible.

**Term** `internal` · **Section** KEYWORDS

## Syntax

```
class <Name> { @ internal <modifier> <type> <field> … }
```

## What this teaches

- Members are public by default; unmarked fields and methods need no annotation.
- `@ private` is module-scoped: the class's own methods, same-file constructor functions, and co-located `+++ faber test` sections may read, write, call, construct, and `from`-update it; other modules cannot.
- `@ internal` is package-scoped: code anywhere in the defining package may access and construct it; other packages cannot.
- A construction literal `Class { … }` and update `Class { … } from source` are legal only where every instance field of `Class` is visible.

## Common mistakes

- Constructing or `from`-updating an imported class with `@ private` fields from another module — call a public constructor function exported by its defining module instead.
- Writing `@ public` on a member — members are already public (WARN028).

## Grammar

```
genus_member :← annotation* (field_decl | functio_method_decl)
```

## Expected output

```
12, 2, gradus, 12, 2, copia
```

## Example

```fab
@ public
class Tabula {
    @ private
    mut int summa
    @ private
    mut int numerus
    @ internal
    mut string nomen

    fn adde(int value) → void {
        self.summa ← self.summa + value
        self.numerus ← self.numerus + 1
    }

    fn totum() → int {
        return self.summa
    }

    fn mensura() → int {
        return self.numera()
    }

    @ private
    fn numera() → int {
        return self.numerus
    }
}

# Same-file constructor function: legal because `@ private` is module-scoped.
@ public
fn crea(string nomen) → Tabula {
    return Tabula { summa ← 0, numerus ← 0, nomen ← nomen }
}

main {
    mut Tabula t ← crea("gradus")
    t.adde(4)
    t.adde(8)
    print t.totum()
    print t.mensura()
    print t.nomen

    # Same-module `from` update is legal because every field is visible here.
    let Tabula copia ← Tabula { nomen ← "copia" } from t
    print copia.totum()
    print copia.mensura()
    print copia.nomen
}
```

See also: [`class`](class.md), [`private`](private.md), [`internal`](internal.md).

Fetch list: https://faberlang.dev/agents/index.md
