# for

Starts a for-each iteration statement.

**Term** `for` · **Section** KEYWORDS · **Also resolves** `iterate`

## Syntax

```
for <mode> <expression> <binding> <block>
```

## What this teaches

- for-each iteration using stream functions — consumes values yielded via `yield` from `generator` and `async generator` functions
- sync and async stream modes — `generator` and `async generator` function signatures

## Common mistakes

- Forgetting that stream functions must use `generator` or `async generator` and yield values with `yield`.

## Grammar

```
forInStmt  :← 'for' 'ex' callExpr 'sit' ident block
cursorDecl :← funcDecl 'generator' | funcDecl 'fiet' 'generator'
```

## Expected output

```
Sync iterator values and collected list of doubled results.
```

## Backend

```
Rust lowers `async generator` through the async-iterator carrier. Go lowers both
`generator` and `async generator` as lazy range-over-func iterators; awaits in an `async generator`
producer are emitted synchronously.
Multi-value sync stream function that yields values via cede
```

## Example

```fab
fn grena(int n) generator → int {
    for exclusive n let i {
        yield i
    }
}

# Multi-value async stream function that yields values via yield
fn grena_futurum(int n) async generator → int {
    for exclusive n let i {
        yield i
    }
}

main async {
    # Direct consumption of cursor yield stream
    print "Sync cursor iteration:"

    for from grena(3) let n {
        print "  int: §"(n)
    }

    # Collect all results from cursor function
    mut list<int> effecta ← []

    for from grena(5) let n {
        effecta.append(n * 2)
    }

    print "Sync collected:"
    print effecta
    print "Async cursor iteration:"

    for from grena_futurum(3) let n {
        print "  async int: §"(n)
    }
}
```

See also: [`from`](from.md), [`ref`](ref.md), [`range (loop)`](range (loop).md).

Fetch list: https://faberlang.dev/agents/index.md
