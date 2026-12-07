# description

Attaches a description string to CLI metadata.

**Term** `description` · **Section** KEYWORDS

## Syntax

```
@ description <string>
```

## What this teaches

- CLI metadata — `@ description <string>` attaches a human-readable description to a CLI command's metadata.
- Annotation syntax — used together with `@ cli` to annotate entry points with metadata for CLI generation.

## Common mistakes

- Using description without a corresponding @cli annotation — `@ description` only has meaning when attached to a `@ cli` entry point.

## Grammar

```
annotation :← '@' 'description' stringLit
```

## Expected output

```
none — the runner executes the entry and prints nothing; empty golden.
```

## Backend

```
declaration-only CLI metadata (whitelist: description/description.fab).
```

## Example

```fab
@ cli { name = "descriptio-smoke" }
@ description "Short CLI description"
main args args {
}
```

See also: [`version`](version.md).

Fetch list: https://faberlang.dev/agents/index.md
