# targets

Lists compiler targets, their capabilities and their availability.

**Term** `targets` · **Kind** `concept` · **Category** `package` · **Also** `target compatibility`, `backends`

## Syntax

```
faber targets | faber targets --json
```

## Usage

Read the check, build and run columns separately. In Faber 1.45.0 the `run --target` choices are `clif-jit`, `go`, `swift`, `python` and `isa`. Select a device with `--device`, for example `faber run --device metal`. A plugin may be absent or incompatible even when its name appears in the list.

## Example

```fab
import from "norma:console"

fn salve() → string {
    return "salve"
}

main {
    console.out ⇇ "§\n"(salve())
}
```

See also: [`manifest`](manifest.md), [`cli`](cli.md), [`∷`](ascription.md), [`↦`](conversion.md).

Fetch list: https://faberlang.org/agents/index.md
