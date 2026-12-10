# throws

Marks a function as able to throw along a recoverable channel.

**Term** `throws` · **Kind** `modifier` · **Category** `error`

## Syntax

```
fn <name>(...) throws → <type> [⇥ <error-type>]
```

## Model

The error behavior of a function is its type, not a flag on its name. The
contract A → R  `⇥`  E says that a call either returns an
R or exits with an E, and it is this `⇥ E` clause that makes
`throw` legal in the body and failable calls checked in callers.
`throws` (Latin `iacit`) is a function modifier that the parser
accepts, written between the parameter list and `→`, but the compiler
reads nothing from it: it carries no error type and does not change how a
function is checked.

## Recommended Patterns

  - Declare failure with the type,
        `fn f(...) → R ⇥ E`, and rely on that clause alone.
  - Leave out `throws`; the signature already says everything the
        compiler checks.

## Common Mistakes

  - **Expecting `throws` to allow `throw`
        (`E0889`):** a function marked `throws` without
        `⇥ E` still rejects `throw`.
  - **Treating it as a contract:** callers are checked against
        `⇥ E` only, so `throws` alone leaves callers unaffected.
  - **Placing it after the return clause (`E0327`):** the
        modifier goes before `→`; after the return type the parser no
        longer finds the function body.

## Grammar

```ebnf
func_modifier ::= 'args' IDENTIFIER | 'errors' IDENTIFIER | 'exit' (IDENTIFIER | NATURAL) | 'static' | 'readonly' | 'throws' | 'options' IDENTIFIER | 'pure'
```

## Example

```fab
import from "norma:console"

interface Canens {
    fn canta(string vox) → void
}

main {
    console.out ⇇ "§\n"("iacit modifier declared")
}
```

See also: [`throw`](throw.md), [`catch`](catch.md), [`⇥`](exit-arrow.md), [`errors`](errors.md), [`readonly`](readonly.md).

Fetch list: https://faberlang.org/agents/index.md
