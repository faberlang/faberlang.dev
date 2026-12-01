# print

Diagnostic output severities: print, debug, and warn.

**Term** `print` · **Section** KEYWORDS

## Syntax

```
print <expr> | debug <expr> | warn <expr>
```

## What this teaches

- Diagnostic severity levels — `print` for neutral info, `debug` for inspection, `warn` for warnings.
- Multiple arguments — Each statement accepts comma-separated expressions.

## Common mistakes

- Confusing diagnostic output (print/vide/mone) with write (stdout) — diagnostic statements go to diagnostic channels, not stdout.

## Grammar

```
outputStmt :← ('nota' | 'vide' | 'mone') expr (',' expr)*
```

## Expected output

```
none — output mixes diagnostic channels; no .expected sidecar.
```

## Example

```fab
main {
    let string condicio ← "currit"
    let int quantitas ← 42

    # Neutral diagnostic note
    print "opus initum"
    print "condicio: §"(condicio)

    # Inspection note
    debug "debug: ansa main"
    debug "debug: int ←", quantitas

    # Warning note
    warn "warn: forma vetus usa"
    warn "warn: int limen superat:", quantitas
}
```

See also: [`print`](print.md), [`debug`](debug.md), [`warn`](warn.md), [`write`](write.md).

Fetch list: https://faberlang.dev/agents/index.md
