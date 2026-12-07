+++
title = "Programs, regions & imports"
section = "grammar-program"
order = 2
translate_spans = false  # rule names are the Latin identity, not a spelling
sources = [
  "radix/grammar/EBNF.md",
  "radix/grammar/sources/grammar.jsonl",
  "radix/locale/en/pack.toml",
]
+++

A Faber source file is a program. The compiler reads it from the top: an
optional frontmatter header, an optional `module` region, then the
declarations, imports, tests, and the entry point that starts it. A file may
also be split by whole-line section markers (`+++ toml`, `+++ faber`,
`+++ faber test`, and stream sections such as `+++ text stdout`); the
compiler reads only the program section. There is
no hidden wrapper around those declarations and no separate "program"
object to construct.

The words on this page are the ones that give the file its shape. Imports
bring a name in from another file or a library (`import from`). `main` is
the ordinary entry; `main async` is the entry that may await. Tests are
ordinary declarations in the same file — `describe` names a suite, `test`
names a case — not a second language and not a second compilation target.

A file that does one thing:

```faber locale=en
import from "norma:console"

fn salve(string nomen) → string {
    let string msg ← "Salve, §!"(nomen)
    return msg
}

main {
    let string m ← salve("munde")
    console.print(m)
}
```

`faber check` accepts that file. `faber run` compiles and runs it via Cranelift JIT, printing `Salve, munde!`.

Tests sit beside the code they exercise:

```faber locale=en
fn saturate(i32 x) → i32 {
    if x ≺ 0 then return 0
    if x ≻ 255 then return 255
    return x
}

describe "saturate" {
    test "clamps low" {
        assert saturate(-1) ≡ 0
    }
    test "clamps high" {
        assert saturate(300) ≡ 255
    }
}
```

Return to the [grammar overview](/en-US/reference/grammar.html).

## Terms {#terms}

These are the words you write in this part of the language. Each links to its
page. The second column names the grammar rule the word belongs to.

| Term | Grammar rule |
|---|---|
| `module` | `regio_decl` |
| [`fn`](/en-US/corpus/fn.html) | `nondum_functio_decl` |
| [`import`](/en-US/corpus/import.html) | `importa_record` |
| [`from`](/en-US/corpus/from.html) | `ex_field` |
| `visibility` | `visibilitas_field` |
| `name` | `nomen_field` |
| [`as`](/en-US/corpus/as.html) | `ut_field` |
| [`all`](/en-US/corpus/all.html) | `omnia_field` |
| [`from`](/en-US/corpus/from.html), [`import`](/en-US/corpus/import.html) | `importa_sugar` |
| [`public`](/en-US/corpus/public.html) | `publica` |
| [`let`](/en-US/corpus/let.html), [`as`](/en-US/corpus/as.html) | `named_import` |
| [`as`](/en-US/corpus/as.html) | `wildcard_import` |
| [`const`](/en-US/corpus/const.html), [`let`](/en-US/corpus/let.html) | `selective_import` |
| [`as`](/en-US/corpus/as.html) | `import_value_binding` |
| [`args`](/en-US/corpus/args.html), [`exit`](/en-US/corpus/exit.html), [`async`](/en-US/corpus/async.html) | `entry_header` |
| [`main`](/en-US/corpus/main.html) | `incipit_stmt` |
| [`describe`](/en-US/corpus/describe.html) | `probandum_decl` |
| [`test`](/en-US/corpus/test.html) | `proba_stmt` |
| [`expect_failure`](/en-US/corpus/expect_failure.html), [`flaky`](/en-US/corpus/flaky.html), [`todo`](/en-US/corpus/todo.html), [`bench`](/en-US/corpus/bench.html), [`skip`](/en-US/corpus/skip.html), [`repeat`](/en-US/corpus/repeat.html), [`only`](/en-US/corpus/only.html), [`only_in`](/en-US/corpus/only_in.html), [`tag`](/en-US/corpus/tag.html), [`timeout`](/en-US/corpus/timeout.html) | `proba_modifier` |
| [`async`](/en-US/corpus/async.html), [`all`](/en-US/corpus/all.html), [`teardown`](/en-US/corpus/teardown.html), [`async_teardown`](/en-US/corpus/async_teardown.html), [`setup`](/en-US/corpus/setup.html), [`async_setup`](/en-US/corpus/async_setup.html) | `praepara_block` |
## Formal grammar {#formal-grammar}

The rules for this part of the language are the parser's own definition of it.
They are written for models and tools, so this page does not repeat them; the
full list is at [every production](/agents/grammar/productions.md).
