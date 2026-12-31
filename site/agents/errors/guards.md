# Guards

`require` throws when the condition fails. `reject` throws when the condition
holds. Both need a `⇥` channel on the function. For unrecoverable invariant
checks that abort rather than throw, use `assert`.

```faber locale=en
import from "faber:console"

fn divide(signed a, signed b) → signed ⇥ string {
    require b ≢ 0 throw "division by zero"
    return a / b
}

fn require_non_negative(signed value) → signed ⇥ string {
    reject value ≺ 0 throw "negative value"
    return value
}

main {
    mut string result ← ""
    do {
        let signed q ← divide(7, 2)
        let signed v ← require_non_negative(3)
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
