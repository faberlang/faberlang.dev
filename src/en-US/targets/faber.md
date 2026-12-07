+++
title = "Faber"
description = "Faber target (Canonical Faber): Canonical re-emission — the compiler printing the program back."
section = "targets"
order = 76
sources = []
+++

Canonical re-emission — the compiler printing the program back.

Part of the [HIR lane](/targets/hir.html). Every panel below is compiler output.

## How to read it {#reading}

The round trip. Reader-locale spellings and formatting normalise to the canonical surface, which is how a program written in one locale can be reviewed in another.

## Measured support {#support}

| Capable | Analyzable | Coverage |
|---|---|---|
| 634 | 634 | 100% |

From the [target matrix](/toolchain/target-matrix.html): how many corpus exempla lower to this target. Coverage is not a quality score — an emitter can lower a term and still erase a distinction.

No measured gaps in the scored sections.

## Typed tensors {#tensores}

Builds two shaped matrices, multiplies them, and reduces the product to a scalar. Exercises shape-bearing types and a reduction.

**Faber source**

```faber locale-tabs
@ publica
functio mean_matmul(tf32[2, 3] a, tf32[3, 4] b) → f32 {
    sit tf32[2, 4] product ← a.matmul(b)
    redde (reducta via summa ex product apud [i, j]) ÷ 8.0
}
```

**Faber** — 5 lines in, 5 out (1.0×)

```faber locale=la
@ publica
functio mean_matmul(tf32[2, 3] a, tf32[3, 4] b) → f32 {
    sit tf32[2, 4] product ← a.matmul(b)
    redde (reducta via summa ex product apud [i, j]) ÷ 8.0
}
```

## The error channel {#fallibilis}

A function that may fail, and a caller that catches. Shows how the `⇥` channel becomes each target's own error idiom.

**Faber source**

```faber locale-tabs
@ publica
functio divide(i32 a, i32 b) → i32 ⇥ textus {
    si b ≡ 0 ergo iace "division by zero"
    redde a / b
}

@ publica
functio safe_divide(i32 a, i32 b) → i32 {
    fac {
        redde divide(a, b)
    }
    cape err {
        redde 0
    }
}
```

**Faber** — 15 lines in, 15 out (1.0×)

```faber locale=la
@ publica
functio divide(i32 a, i32 b) → i32 ⇥ textus {
    si b ≡ 0 ergo iace "division by zero"
    redde a / b
}

@ publica
functio safe_divide(i32 a, i32 b) → i32 {
    fac {
        redde divide(a, b)
    }
    cape err {
        redde 0
    }
}
```

## Collections and iteration {#collectiones}

A list folded to a total with `itera ex`. The plainest possible read on how loops lower.

**Faber source**

```faber locale-tabs
@ publica
functio summa(lista<i32> numeri) → i32 {
    varia i32 total ← 0
    itera ex numeri sit n {
        total ← total + n
    }
    redde total
}
```

**Faber** — 8 lines in, 8 out (1.0×)

```faber locale=la
@ publica
functio summa(lista<i32> numeri) → i32 {
    varia i32 total ← 0
    itera ex numeri sit n {
        total ← total + n
    }
    redde total
}
```

---

[All targets](/targets/) · [Measured support per term](/toolchain/target-matrix.html)
