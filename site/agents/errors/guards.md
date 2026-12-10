# Guards

`require` throws when the condition fails. `reject` throws when the condition
holds. Both need a `⇥` channel on the function. For unrecoverable invariant
checks that abort rather than throw, use `assert`.

```faber locale=en
import from "norma:console"

fn divide(int a, int b) → int ⇥ string {
    require b ≢ 0 throw "division by zero"
    return a / b
}

fn require_non_negative(int value) → int ⇥ string {
    reject value ≺ 0 throw "negative value"
    return value
}

main {
    mut string result ← ""
    do {
        let int q ← divide(7, 2)
        let int v ← require_non_negative(3)
        assert q ≡ 3
        result ← "§ §"(q, v)
    }
    catch err {
        result ← err
    }
    console.print(result)
}
```

Parent: https://faberlang.org/agents/errors.md
