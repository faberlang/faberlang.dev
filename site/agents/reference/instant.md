# instant

Absolute point-in-time primitive with precision contract.

**Term** `instant` · **Kind** `keyword` · **Category** `type`

## Syntax

```
instant | instant<ms> | instant<us> | instant<ns>
```

## Model

An instant is a point on the UTC time line, recorded as a count of ticks of a
fixed resolution since the epoch. The precision marker picks the tick:
`instant<ms>`, `instant<us>` and `instant<ns>` count
milliseconds, microseconds and nanoseconds, and a bare `instant` counts
seconds. Changing precision rescales the tick count, so narrowing drops the
finer part and widening is exact:
``` math
\texttt{ns} \to \texttt{ms}:\; t \mapsto t / 10^{6}\ \text{(remainder dropped)},
  \qquad
  \texttt{ms} \to \texttt{ns}:\; t \mapsto t \cdot 10^{6}.
```
Widening is therefore implicit, and narrowing needs `↦`. Text with a
numeric offset normalizes to the same UTC instant, and the wire form printed by
`↦ string` carries exactly the fractional digits of the precision
(none, three, six or nine). Two instants compare at the coarser operand’s
precision. The clock, `tempus.now()` from `norma:time`, reads at
nanosecond precision.

## Recommended Patterns

- Read the clock once at full precision, then narrow at the point of use:
  `nanos ↦ instant<ms>`.
- Parse wire text at the precision you intend to keep:
  `carrier ↦ instant<us>`.
- Compare at the declared precision when sub-tick differences must not
  matter.

## Common Mistakes

- **Narrowing without `↦` (`E0900`):**
  `let instant<ms> m ← n` from an `instant<ns>` is
  refused; write `n ↦ instant<ms>`.
- **Inventing a precision (`E0516`):** only `ms`,
  `us` and `ns` are markers; seconds is the bare
  `instant`.
- **Using `∷` instead of `↦` (`E1435`):** a
  dynamic value cannot be asserted into an `instant` at compile
  time; extract it with a conversion.
- **Leaving a parse unhandled (`E1138`):**
  `s ↦ instant` can fail, so outside `main` it needs a
  `⊥` default or a `⇥` channel.
- **Doing arithmetic on instants (`E1208`):**
  `m + 1` is refused; an instant is a point, not a number.

## Grammar

```ebnf
base_type ::= hole_type | function_type | param_int_type | param_float_type | param_decimal_type | param_bits_type | bounded_text_type | width_type_sugar | ratio_type | punctum_type | 'size' | 'stream' '<' type_annotation alternate_exit_clause? '>' | failable_promissum_type | qualified_type type_arguments?
type_arguments ::= '<' type_argument (',' type_argument)* '>'
```

## Example

```fab
import from "norma:console"

import from "norma:time" let tempus

fn epoch_wire(instant t) → string {
    return t ↦ string
}

main {
    let instant<ns> nanos ← tempus.now()
    let instant secunda ← nanos ↦ instant
    let instant<ms> millis ← nanos ↦ instant<ms>
    let instant<us> micros ← nanos ↦ instant<us>

    let value utc ← "1979-05-27T07:32:00Z"
    let value offset ← "1979-05-27T03:32:00-04:00"
    let instant parsed ← utc ↦ instant
    let instant normalized ← offset ↦ instant
    assert parsed ≡ normalized panic "offset ingest normalizes to UTC instant"

    let value carrier ← "1979-05-27T07:32:00.123456Z"
    let instant<us> fromToml ← carrier ↦ instant<us>
    assert fromToml ↦ string ≡ "1979-05-27T07:32:00.123456Z" panic "emit honors micros contract"

    let value leftWire ← "1979-05-27T07:32:00.123456Z"
    let value rightWire ← "1979-05-27T07:32:00.123999Z"
    let instant<ns> left ← leftWire ↦ instant<ns>
    let instant<ns> right ← rightWire ↦ instant<ns>
    assert left ≢ right panic "sub-millisecond bits differ at nanosecond precision"
    let instant<ms> leftMs ← left ↦ instant<ms>
    let instant<ms> rightMs ← right ↦ instant<ms>
    assert leftMs ≡ rightMs panic "same millisecond at declared ms precision"

    let instant<ns> fine ← parsed ↦ instant<ns>
    let instant<ms> coarse ← fine ↦ instant<ms>
    let instant seconds ← fine ↦ instant
    assert seconds ↦ string ≡ "1979-05-27T07:32:00Z" panic "narrow to seconds strips sub-second wire"
    let instant<ms> wider ← secunda ↦ instant<ms>
    assert wider ≼ millis panic "cross-precision comparison at coarser operand"

    let string wire ← epoch_wire(parsed)
    let value replayCarrier ← "1979-05-27T07:32:00Z"
    let instant roundtrip ← replayCarrier ↦ instant
    assert roundtrip ≡ parsed panic "wire parse-back matches UTC valor extract"
    assert wire ≡ "1979-05-27T07:32:00Z" panic "seconds-precision wire emit"
    console.out ⇇ "§ § § § § § §\n"(wire, secunda, millis, micros, nanos, fromToml, coarse)
}
```

See also: [`↦`](conversion.md), [`⊥`](up-tack.md), [`string (type)`](string-type.md).

Fetch list: https://faberlang.org/agents/index.md
