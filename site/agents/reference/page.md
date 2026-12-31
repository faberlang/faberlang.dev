# page

`page` marks a page-aligned buffer generic type parameter; it cannot be combined with a `@ faber type` bound.

**Term** `page` · **Kind** `keyword` · **Category** `page-param`

## Syntax

```
fn f<page P>(ref P x) → words[32]
```

## Model

`page P` (Latin `pagina`) constrains a generic type parameter to
the page-aligned buffer widths `pages[N]`; an optional default
follows the name. A generic parameter carries one constraint. It is either
unconstrained, or narrowed by a closed list of types, `@ faber type P in ...`, or narrowed by a family or bound: `implements`, `float`,
`signed`, `unsigned`, `bits`, `word`,
`page` or a decimal width. The closed list is itself a constraint,
$`P \in \{t_1, \dots, t_k\}`$, and the compiler does not combine it with a
family constraint such as “page-aligned”; it refuses the pair rather than let
one overwrite the other. This example is that refusal. The annotation is
written `@ radix` here; that spelling is deprecated for
`@ faber`, and the refusal is the same under both.

## Recommended Patterns

- Constrain with the family alone:
  `fn f<page P = pages[1]>(...)`.
- Use a closed list only on a plain parameter, `<T>`.
- Pass a page width as the witness: `pages[1]`,
  `pages[4]`.

## Common Mistakes

- **Adding a closed list to a `page` parameter
  (`E0715`):** keep either the family or the list, not both.
- **Passing a witness that is not a page width
  (`E1222`):** a `b64` for a `page` parameter; a
  default that is not a page width is `E1221`.

## Grammar

```ebnf
page_param ::= 'page' IDENTIFIER generic_type_default?
```

## Example

Expected rejection E0715. The example combines two incompatible constraints on one parameter.

```fab
@ faber type P in pages[1] pages[4]
fn bad<page P>(ref P x) → words[32] {
    return x[0]
}
```

Fetch list: https://faberlang.org/agents/index.md
