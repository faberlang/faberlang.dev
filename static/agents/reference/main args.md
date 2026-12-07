# main args

`faber explain main args` resolves to the `args` entry. `main args` is a lookup
alias the registry routes there, not a separate term and not another
spelling of `args`.

What that entry says about `main args`:

> CLI entry binding — `main args <name>` declares a program entry that receives command-line arguments
> Annotation-driven CLI — `@ cli`, `@ description`, and `main args` work together to define a structured CLI interface
> attaching `@ cli` to a `fn` instead of a `main` (SEM009), or forgetting to annotate with `@ cli` before `main args`

Read the full entry at [`args`](args.md).

Source: `faber explain args`.

Fetch list: https://faberlang.dev/agents/index.md
