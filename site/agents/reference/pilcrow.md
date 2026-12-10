# ¶

Format operator: value ¶ "spec" renders a number, `string`, or `instant` as `string`.

**Term** `¶` · **Kind** `operator` · **Category** `format` · **Also** `format`

## Syntax

```
<value> ¶ "[fill][align][sign][0][width][.precision][kind]"
```

## Model

`§` says where a value goes; `¶` says how it is shown.
`value ¶ "spec"` is a function from a built-in value and a spec to
`string`, and the spec is a small language,

```text

  `[fill][align][sign][0][width][.precision][kind]`,

```

the same for every type. Numbers take a precision (`.2`; an integer
pads too, so `42 ¶ ".2"` is `42.00`), a width, `0`
padding, an alignment with an optional fill, a sign, and the kinds `x`,
`b`, `o`, `e`. Text takes fill, align and width, and
`.N` truncates to N characters. An instant takes only the presets
`iso`, `date`, `time`. The spec must be a string literal,
so the compiler checks it against the operand's type and the operator itself
never fails at run time. In the grammar it binds looser than arithmetic and
tighter than comparison: `a + b ¶ ".2"` is
`(a + b) ¶ ".2"`.

## Recommended Patterns

  - Format a hole's argument, not the template:
        `"Summa: §"(pretium ¶ ".2")`.
  - Lay out columns by giving every row the same spec, as the
        `line` function does with `"<8"`, `"8.2"` and
        `"4"`.
  - Use `08x` for fixed-width hex, and fill with an alignment, as in
        `"*>10"`.

## Common Mistakes

  - **Computing the spec (`E0402`):** `x ¶ spec` with a
        variable is refused; write the spec as a literal.
  - **Using a part the type does not take (`E1142`):**
        `1.5 ¶ "x"` and `name ¶ "+5"` are compile errors; a
        malformed spec is `E1141` and an instant with anything but a
        preset is `E1144`.
  - **Chaining (`E0401`):** `x ¶ ".2" ¶ "8"` is refused;
        parenthesize to format a formatted text.
  - **Formatting your own types (`E1145`):** `¶` covers
        numbers, text and instants; a class or a `bool` needs a function
        that returns `string`.

## Grammar

```ebnf
format_expr ::= bitwise_or_expr ('¶' STRING)?
```

## Example

```fab
import from "norma:console"

fn line(string heading, float value, int tally) → string {
    return "§|§|§"(heading ¶ "<8", value ¶ "8.2", tally ¶ "4")
}

fn numbers() → void {
    let float pretium ← 12.5
    console.out ⇇ "§\n"("Summa: §"(pretium ¶ ".2"))
    let int n ← 42
    console.out ⇇ "§\n"(n ¶ ".2")
    console.out ⇇ "§\n"("[§]"(n ¶ "5"))
    console.out ⇇ "§\n"(n ¶ "05")
    console.out ⇇ "§\n"("[§]"(n ¶ "<5"))
    console.out ⇇ "§\n"(n ¶ "*^7")
    console.out ⇇ "§\n"(n ¶ "+")
    let int a ← 3
    let int b ← 4
    console.out ⇇ "§\n"(a + b ¶ ".1")
}

fn kinds() → void {
    console.out ⇇ "§\n"(255 ¶ "x")
    console.out ⇇ "§\n"(255 ¶ "08x")
    console.out ⇇ "§\n"(5 ¶ "b")
    console.out ⇇ "§\n"(8 ¶ "o")
    let float amount ← 1234.5
    console.out ⇇ "§\n"(amount ¶ "e")
    console.out ⇇ "§\n"(amount ¶ ".2e")
    let float factor ← 1.23456
    console.out ⇇ "§\n"(factor ¶ ".3")
    console.out ⇇ "§\n"(-1.5 ¶ "08.2")
    console.out ⇇ "§\n"("[§]"(3.0 ¶ ">6"))
    let u8 octo ← 200
    console.out ⇇ "§\n"(octo ¶ "08b")
}

fn strings() → void {
    let string nomen ← "Aurelia"
    console.out ⇇ "§\n"(nomen ¶ ".3")
    console.out ⇇ "§\n"("[§]"(nomen ¶ "9"))
    console.out ⇇ "§\n"(nomen ¶ "*>10")
    console.out ⇇ "§\n"("[§]"(nomen ¶ "^11.3"))
}

fn instants() → void {
    do {
        let instant t ← "1979-05-27T07:32:00Z" ↦ instant
        console.out ⇇ "§\n"(t ¶ "iso")
        console.out ⇇ "§\n"(t ¶ "date")
        console.out ⇇ "§\n"(t ¶ "time")
        let instant<ms> stamp ← "1979-05-27T07:32:00.123Z" ↦ instant<ms>
        console.out ⇇ "§\n"(stamp ¶ "iso")
    }
    catch err {
        panic err
    }
}

fn edges() → void {
    console.out ⇇ "§\n"(-42 ¶ "x")
    let float zero ← 0.0
    let float notnum ← NaN
    let float endless ← 1.0 / zero
    console.out ⇇ "§\n"(notnum ¶ ".2")
    console.out ⇇ "§\n"(endless ¶ ".2")
    console.out ⇇ "§\n"(-endless ¶ "")
    console.out ⇇ "§\n"("[§]"(endless ¶ "4"))
}

main {
    numbers()
    kinds()
    strings()
    instants()
    edges()

    console.out ⇇ "§\n"(line("alpha", 3.5, 7))
    console.out ⇇ "§\n"(line("beta", 12.25, 42))
}
```

See also: [`format`](format.md), [`string (type)`](string-type.md), [`instant`](instant.md).

Fetch list: https://faberlang.dev/agents/index.md
