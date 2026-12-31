# word

`word` marks a word-aligned generic type parameter; it cannot be combined with a `@ faber type` bound.

**Term** `word` · **Kind** `keyword` · **Category** `word-param`

## Syntax

```
fn f<word W>(W x) → W
```

## Model

`word W` (Latin `verbum`) constrains a generic type parameter to
word-aligned widths, the multiples of 32 bits: `b32`, `b64`,
`words[N]` or `bits[32 * N]`; an optional default
follows the name. A generic parameter carries one constraint. It is either
unconstrained, or narrowed by a closed list of types, `@ faber type W in ...`, or narrowed by a family or bound such as `implements`,
`signed`, `bits`, `word` or `page`. A closed
list $`W \in \{t_1, \dots, t_k\}`$ is not combined with the family constraint
“a multiple of 32 bits”; the compiler refuses the pair rather than let one
overwrite the other. The annotation is written `@ radix` here; that
spelling is deprecated for `@ faber`, and the refusal is the same under
both.

## Recommended Patterns

- Constrain with the family alone:
  `fn f<word W = words[4]>(W a) → W`.
- Use a closed list only on a plain parameter, `<T>`.
- Pass a word width as the witness: `b32`, `b64`,
  `words[4]`.

## Common Mistakes

- **Adding a closed list to a `word` parameter
  (`E0715`):** keep either the family or the list, not both.
- **Passing a witness that is not a word width
  (`E1308`):** a `u8` for a `word` parameter; a
  default that is not a word width is `E1307`.

## Grammar

```ebnf
word_param ::= 'word' IDENTIFIER generic_type_default?
```

## Example

Expected rejection E0715. The example combines two incompatible constraints on one parameter.

```fab
@ faber type W in words[4] words[8]
fn bad<word W>(W a) → W {
    return a
}
```

Fetch list: https://faberlang.org/agents/index.md
