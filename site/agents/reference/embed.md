# embed

Embeds a package file into a module constant at build time.

**Term** `embed` · **Kind** `keyword` · **Category** `comptime`

## Syntax

```
const <type> <name> = embed "<path>"
```

## Model

`embed "path"` (Latin `insere`) reads a file while the program is
being compiled and replaces itself with the file's contents as a literal. The
program is then a function of the source tree and nothing is read when it runs:
the constant is c = contents(p) evaluated once, at build time. One
word has two results, chosen by the declared type: `string` requires
valid UTF-8, and `list<b8>` takes the raw bytes. A relative path is
resolved against the package root (the nearest `faber.toml`), or the
directory of this file when there is no package. `embed` is contextual:
only directly before a string literal is it the embed, so the example can still
declare and call a function named `embed`.

## Recommended Patterns

  - Bind the file to a typed constant,
        `const string NAME = embed "file.txt"`, and use the constant.
  - Use `const list<b8> NAME = embed "file.bin"` for binary data.
  - The same form is a legal class field default.

## Common Mistakes

  - **Reaching outside the package (`E1638`,
        `E1639`):** an absolute path, or a `..` that climbs above
        the package root, is refused; a missing file is `E1633`.
  - **Declaring `string` for binary data
        (`E1635`):** invalid UTF-8 is refused; declare
        `list<b8>`. Any other declared type is `E1640`, and a
        hole `_` that gives no slot is `E1641`.
  - **Embedding anywhere but a constant (`E1637`):**
        `let string a ← embed "f.txt"` is refused; read the file into a
        `const` first.
  - **Expecting a run-time read:** changing the file needs a rebuild;
        for I/O while running, use a `call` route.

## Grammar

```ebnf
insere_expr ::= 'embed' STRING
const_init ::= insere_expr | expression
```

## Example

```fab
import from "norma:console"

const string NUNTIUS = embed "nuntius.txt"

const list<b8> SIGNUM = embed "signum.bin"

class Tabula {
    const string TITULUS = embed "nuntius.txt"
}

fn embed(int n) → int {
    return n * 2
}

main {
    console.out ⇇ "§\n"(NUNTIUS)
    console.out ⇇ "§\n"(NUNTIUS.length())
    console.out ⇇ "§\n"(SIGNUM.length())
    console.out ⇇ "§\n"(embed(21))
}
```

See also: [`const`](const.md), [`string (type)`](string-type.md), [`list<b8>`](list-b8.md), [`comptime`](comptime.md).

Fetch list: https://faberlang.org/agents/index.md
