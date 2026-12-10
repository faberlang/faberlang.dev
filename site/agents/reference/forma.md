# forma

Captured backtick templates for bound payloads.

**Term** `forma` · **Kind** `literal` · **Category** `literal`

## Syntax

```
`template`(args)
```

## Model

Applying a template to arguments can mean two different things. A string
literal, `"n=§"(3)`, *renders*: it substitutes the arguments and
yields a `string`. A backtick template, ``where id = §`(id)`,
*captures*: it keeps the template and its arguments apart as a pair
⟨ τ, (v_1, …, v_n) ⟩ of the built-in `forma` type,
and never builds the joined text. The pair has two fields,
`template`, which still contains the `§` holes, and
`params`, the list of bound values. That separation is the point: a
consumer such as a query runner receives the shape and the values on different
channels, so a value can never be mistaken for text. Indexed holes stay
indexed in `template` (`§0`), and a template without holes is
just static text.

## Recommended Patterns

  - Use a backtick template for text that a downstream consumer will bind,
        such as a query, and pass the `forma` on.
  - Read the pieces with `q.template` and `q.params`.
  - Use an ordinary `"..."` template whenever you want the finished
        string.

## Common Mistakes

  - **Expecting rendered text (`E0900`):**
        `let string q ← `where id = §`(id)` is refused; the result is a
        `forma`, not a `string`.
  - **Miscounting arguments (`E0756`):** the hole count and the
        argument count must agree.
  - **Reading a field that is not there (`E0548`):**
        `forma` has `template` and `params` only;
        `q.args` is unknown.
  - **Using an unknown or unfilled label (`E0776`,
        `E0769`):** a labeled actual must match a named hole.

## Grammar

```ebnf
literal ::= NUMBER | STRING | ASCII_STRING | BACKTICK_STRING | OCTETI_STRING | 'true' | 'false' | 'null' | '∞' | 'NaN' | 'π'
```

## Example

```fab
import from "norma:console"

main {
    let string tenantId ← "tenant-42"
    let string plan ← "pro"
    let forma q ← `
        select id, email, plan
        from accounts
        where tenant_id = §
          and plan = §
    `(tenantId, plan)
    console.out ⇇ "§\n"(q.template)
    let forma indexed ← `where tenant_id = §0 or parent_tenant_id = §0`(tenantId)
    console.out ⇇ "§\n"(indexed.template)
    let forma bare ← `select 1`
    console.out ⇇ "§\n"(bare.template)
}
```

See also: [`format`](format.md), [`string (type)`](string-type.md).

Fetch list: https://faberlang.org/agents/index.md
