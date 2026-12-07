# fn

Declares a named function or method.

**Term** `fn` · **Section** KEYWORDS · **Also resolves** `function`

## Syntax

```
fn <name>(<params>) [modifiers] [→ <type>] [⇥ <error-type>] <block>
```

## What this teaches

- Declares a named function or method.
- Related keywords: →, ⇥, return, optional, rest, prae, future, iterator

## Common mistakes

- Omitting the `→ T` return type annotation — if a function uses `return`, the return type must be declared; `return` outside a function body is also an error (SEM032).

## Grammar

```
funcDecl :← 'fn' ident '(' paramList ')' ('→' type)? block
```

## Expected output

```
fn.expected — four diagnostics (greetings, name, integer).
Function with no parameters, no return
```

## Example

```fab
fn saluta() → void {
    print "Salve, Mundus!"
}

# Function with parameter, no explicit return type
fn dic(string word) → void {
    print word
}

# Function with return type
fn name() → string {
    return "Marcus Aurelius"
}

# Function with parameter and return type
fn duplica(int n) → int {
    return n * 2
}

main {
    saluta()
    dic("Bonum diem!")
    let string rex ← name()
    print rex
    print duplica(21)
}
```

See also: [`→`](→.md), [`⇥`](⇥.md), [`return`](return.md), [`optional`](optional.md), [`rest`](rest.md), [`prae`](prae.md), `future`, [`cursor`](cursor.md).

Fetch list: https://faberlang.dev/agents/index.md
