# Sink<T> ⇇ T

Sink-into writes one exactly typed item with ⇇, the operator form of sink.sink(item).

**Term** `Sink<T> ⇇ T` · **Kind** `operator` · **Category** `tensor`

## Syntax

```
<mut Sink<T>> ⇇ <T>
```

## Model

A `Sink<T>` is a write-only consumer of one item type T: it can accept
values and be flushed, and it gives nothing back. The statement
`sink ⇇ item` is the operator spelling of `sink.sink(item)`. The
pair `(item, sink)` decides what the statement means, and the item type
must be exactly the T of `Sink<T>`: there is no implicit conversion. What
one item and `flush()` mean is the sink's own choice; here
`TextSink` records the items it receives, so the method call and the glyph
leave the same trace.

## Recommended Patterns

  - Implement `Sink<T>` with both `sink` and `flush`,
        and write with `sink ⇇ item`.
  - Take the sink as a `mut` parameter and pass it with
        `mut sink` so the caller sees the writes.
  - Write program output the same way, `console.out ⇇ "§"(x)`,
        after `import from "norma:console"`.

## Common Mistakes

  - **Writing an item of the wrong type (`E1058`):**
        `sink ⇇ 5` into a `Sink<string>`, or a list of strings
        where one string is expected, is refused.
  - **Chaining (`E0393`):** `sink ⇇ "a" ⇇ "b"` is not
        valid; write one statement per item.
  - **Using the write as a value (`E0864`):**
        `let r ← sink ⇇ "a"` has nothing to bind; the statement has no
        value.

## Grammar

```ebnf
transfer ::= ternary ('⇇' ternary)?
```

## Example

```fab
import from "norma:console"
import from "norma:fault"
import from "norma:sink" let { Sink }

class TextSink implements Sink<string> {
    mut list<string> items = empty

    fn sink(string item) → void ⇥ fault.IoFault {
        self.items.append(item)
    }

    fn flush() → void ⇥ fault.IoFault {
    }
}

fn write(mut TextSink sink) → void ⇥ fault.IoFault {
    sink.sink("method")
    sink ⇇ "operator"
    sink.flush()
}

main args args {
    if args.length() ≻ 0 {
        assert args[0] ≡ "sink"
    }

    mut TextSink sink ← TextSink { items = [] }

    do {
        write(mut sink)
    }
    catch error {
        console.out ⇇ "§\n"( error)
    }

    console.out ⇇ "§\n"( sink.items)
}
```

See also: [`⇇`](transfer.md), `transfer`.

Fetch list: https://faberlang.dev/agents/index.md
