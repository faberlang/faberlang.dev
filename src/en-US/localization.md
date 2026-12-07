+++
title = "Localization"
section = "localization"
order = 2
sources = [
  "radix/locale/registry.toml",
]
+++

Faber source can be read in thirteen human languages. Not translated — *rendered*.
The compiler holds one analyzed program and prints it in whichever reader
locale you ask for, so keywords and type names change while identifiers, string
literals, and the glyphs carrying structure stay exactly where they were.

That is what makes cross-language review possible: two people can hold the same
package open in different languages and be editing one program.

## Why these languages {#why}

Each pack was selected against three axes:

| Axis | Question |
|---|---|
| **Access** | Does this population face a real English barrier when programming? |
| **Reach** | How many developers does it serve? |
| **Architectural stress** | Does it force the compiler to confront a Unicode or emission problem no other pack does? |

The third axis is the lever. A set chosen for population alone proves nothing
the substrate did not already handle; a set chosen for
**collective architectural coverage** turns "pick languages" into
"derive architecture."
Every major Unicode axis — spaceless tokenization, width normalization,
bidirectional rendering, consonant clusters, diacritic-heavy Latin — is
stressed by at least one language here, on purpose.

## English {#en}

**Base surface.** The spelling most people write day to day, and the one English-trained models emit most reliably. It is a reader pack like any other — not a privileged default — but it is where most source starts.

*Architectural stress:* None unique. It is the baseline the others are measured against.

```faber locale=en
import from "norma:console"

class Span {
    let f64 low
    let f64 high

    fn contains(f64 x) → bool {
        return self.low ≼ x and x ≼ self.high
    }

    fn center() → f64 {
        return (self.low + self.high) ÷ 2.0
    }
}

fn choose<T>(bool first, T left, T right) → T {
    return first ✓ left ✗ right
}

main {
    let Span bytes ← Span { low ← 0.0, high ← 255.0 }
    console.print("§"(bytes.center()))
    console.print("§"(choose(bytes.contains(300.0), "inside", "outside")))
    console.print("§"(-7 / 2))
}
```

## Latin {#la}

**Identity pack.** The pack files are keyed by Latin spellings because Latin is **neutral relative to every modern national language**. No living population has a claim on it, so no reader pack has to be the one that everyone else is a translation of.

*Architectural stress:* None unique — by design. It is the complete template every translated pack is built from.

```faber locale=la
importa ex "norma:console"

genus Span {
    sit f64 low
    sit f64 high

    functio contains(f64 x) → bivalens {
        redde ego.low ≼ x et x ≼ ego.high
    }

    functio center() → f64 {
        redde (ego.low + ego.high) ÷ 2.0
    }
}

functio choose<T>(bivalens first, T left, T right) → T {
    redde ubi first ergo left secus right
}

incipit {
    sit Span bytes ← Span { low ← 0.0, high ← 255.0 }
    console.print("§"(bytes.center()))
    console.print("§"(choose(bytes.contains(300.0), "inside", "outside")))
    console.print("§"(-7 / 2))
}
```

## ภาษาไทย — Thai {#th-th}

**The tokenizer stress test.** The original access-wedge choice: a large developer population with low English proficiency and no existing native-programming-language tradition. It tests the access thesis directly rather than theoretically.

*Architectural stress:* **Spaceless script.** Thai has no inter-word boundaries, so a tokenizer that quietly assumed whitespace separates words breaks immediately. Combining vowel and tone marks stack on base characters, so a keyword is not a run of independent code points.

```faber locale=th-TH
นำเข้า ออก "norma:console"

ชนิด Span {
    กำหนด f64 low
    กำหนด f64 high

    ฟังก์ชัน contains(f64 x) → ตรรกะ {
        คืน ตัวฉัน.low ≼ x และ x ≼ ตัวฉัน.high
    }

    ฟังก์ชัน center() → f64 {
        คืน (ตัวฉัน.low + ตัวฉัน.high) ÷ 2.0
    }
}

ฟังก์ชัน choose<T>(ตรรกะ first, T left, T right) → T {
    คืน เมื่อ first ดังนั้น left มิฉะนั้น right
}

เริ่ม {
    กำหนด Span bytes ← Span { low ← 0.0, high ← 255.0 }
    console.print("§"(bytes.center()))
    console.print("§"(choose(bytes.contains(300.0), "inside", "outside")))
    console.print("§"(-7 / 2))
}
```

## 简体中文 — Simplified Chinese {#zh-hans}

**Width, pairing, and emission fidelity.** Optimizes for reach while surfacing the deepest set of script problems beyond tokenization.

*Architectural stress:* **Full-width and half-width punctuation** collapse under NFKC normalization, so the compiler cannot treat visually distinct characters as distinct tokens. **Paired keywords** (如果 / 否则) are single tokens rather than multi-token phrases, which is what forced reader packs to support keyword groups at all.

```faber locale=zh-Hans
导入 取自 "norma:console"

类 Span {
    设 f64 low
    设 f64 high

    函数 contains(f64 x) → 布尔 {
        返回 自身.low ≼ x 且 x ≼ 自身.high
    }

    函数 center() → f64 {
        返回 (自身.low + 自身.high) ÷ 2.0
    }
}

函数 choose<T>(布尔 first, T left, T right) → T {
    返回 每当 first 则 left 否则 right
}

入口 {
    设 Span bytes ← Span { low ← 0.0, high ← 255.0 }
    console.print("§"(bytes.center()))
    console.print("§"(choose(bytes.contains(300.0), "inside", "outside")))
    console.print("§"(-7 / 2))
}
```

## 繁體中文 — Traditional Chinese {#zh-hant}

**Sibling-pack divergence.** Not a variant spelling of Simplified — a separate pack with genuinely different vocabulary. `常量` against `定值` for the same concept.

*Architectural stress:* **Sibling packs.** Two packs for one language proved the substrate could carry divergent vocabulary over identical semantics, and forced the vocabulary-governance rules that keep them from drifting apart.

```faber locale=zh-Hant
匯入 取自 "norma:console"

類型 Span {
    設為 f64 low
    設為 f64 high

    函式 contains(f64 x) → 布林 {
        傳回 自身.low ≼ x 且 x ≼ 自身.high
    }

    函式 center() → f64 {
        傳回 (自身.low + 自身.high) ÷ 2.0
    }
}

函式 choose<T>(布林 first, T left, T right) → T {
    傳回 每當 first 則 left 否則 right
}

入口 {
    設為 Span bytes ← Span { low ← 0.0, high ← 255.0 }
    console.print("§"(bytes.center()))
    console.print("§"(choose(bytes.contains(300.0), "inside", "outside")))
    console.print("§"(-7 / 2))
}
```

## Tiếng Việt — Vietnamese {#vi}

**The Latin-script control.** The control case. Without it the architecture could be "works on exotic scripts, unproven on Latin" — correct for the hard cases and quietly wrong for the familiar one.

*Architectural stress:* **Heavy diacritics on Latin script.** NFKC edge cases and accent-sensitive suggestion matching, where two spellings look nearly identical and must not be confused. Multi-word keywords join with underscores: `bắt_đầu`.

```faber locale=vi
nhập từ "norma:console"

kiểu Span {
    đặt f64 low
    đặt f64 high

    hàm contains(f64 x) → logic {
        trả tôi.low ≼ x và x ≼ tôi.high
    }

    hàm center() → f64 {
        trả (tôi.low + tôi.high) ÷ 2.0
    }
}

hàm choose<T>(logic first, T left, T right) → T {
    trả khi first do_đó left khác right
}

bắt_đầu {
    đặt Span bytes ← Span { low ← 0.0, high ← 255.0 }
    console.print("§"(bytes.center()))
    console.print("§"(choose(bytes.contains(300.0), "inside", "outside")))
    console.print("§"(-7 / 2))
}
```

## العربية — Arabic {#ar}

**The required RTL pack.** The only right-to-left language in the set. Without it the architecture can ship code that is correct on paper and renders wrong on screen — and nobody would find out from a test suite.

*Architectural stress:* **Bidirectional text.** Contextual glyph shaping, ligatures, and the split between logical and visual order. Diagnostics have to bidi-isolate the source they quote, or an error message points at the wrong character.

```faber locale=ar
استورد من "norma:console"

صنف Span {
    ليكن f64 low
    ليكن f64 high

    دالة contains(f64 x) → منطقي {
        أعد ذات.low ≼ x و x ≼ ذات.high
    }

    دالة center() → f64 {
        أعد (ذات.low + ذات.high) ÷ 2.0
    }
}

دالة choose<T>(منطقي first, T left, T right) → T {
    أعد عندما first إذن left وإلا right
}

بداية {
    ليكن Span bytes ← Span { low ← 0.0, high ← 255.0 }
    console.print("§"(bytes.center()))
    console.print("§"(choose(bytes.contains(300.0), "inside", "outside")))
    console.print("§"(-7 / 2))
}
```

## हिन्दी — Hindi {#hi}

**The Indic-family representative.** Stands in for the whole Indic family. A pack that handles Devanagari proves the path for Bengali, Tamil, Telugu, Gujarati, and the rest — they inherit the substrate this one established.

*Architectural stress:* **Matra and virama consonant clusters**, where a grapheme spans several code points and NFKC equivalence has to hold. It is also the pack that confirmed **Indic numerals** (०-९) stay rejected inside numeric literals — a digit that looks like a number but is not one.

```faber locale=hi
आयात सेवन "norma:console"

वर्ग Span {
    बैठा f64 low
    बैठा f64 high

    फलन contains(f64 x) → तार्किक {
        लौटाओ मैं.low ≼ x और x ≼ मैं.high
    }

    फलन center() → f64 {
        लौटाओ (मैं.low + मैं.high) ÷ 2.0
    }
}

फलन choose<T>(तार्किक first, T left, T right) → T {
    लौटाओ जब first अतः left अन्यथा right
}

आरंभ {
    बैठा Span bytes ← Span { low ← 0.0, high ← 255.0 }
    console.print("§"(bytes.center()))
    console.print("§"(choose(bytes.contains(300.0), "inside", "outside")))
    console.print("§"(-7 / 2))
}
```

## Deutsch — German {#de}

**Compound-word discipline.** Extends the Latin-script pack set with single-word German keywords, umlauts, and full diagnostic translations.

*Architectural stress:* **Umlauts and single-word keywords.** Keeps every keyword a single identifier token while preserving case-sensitive type/value distinctions.

```faber locale=de
importiere aus "norma:console"

klasse Span {
    sei f64 low
    sei f64 high

    funktion contains(f64 x) → boolesch {
        rückgabe selbst.low ≼ x und x ≼ selbst.high
    }

    funktion center() → f64 {
        rückgabe (selbst.low + selbst.high) ÷ 2.0
    }
}

funktion choose<T>(boolesch first, T left, T right) → T {
    rückgabe falls first dann left sonst right
}

start {
    sei Span bytes ← Span { low ← 0.0, high ← 255.0 }
    console.print("§"(bytes.center()))
    console.print("§"(choose(bytes.contains(300.0), "inside", "outside")))
    console.print("§"(-7 / 2))
}
```

## Español — Spanish {#es}

**Global Romance reach.** Brings native-language reading and localized compiler diagnostics to one of the largest developer populations.

*Architectural stress:* **Accented keywords and edit-distance hints.** Diacritics on common keywords exercise locale-aware suggestion matching.

```faber locale=es
importar desde "norma:console"

clase Span {
    sea f64 low
    sea f64 high

    función contains(f64 x) → booleano {
        devolver propio.low ≼ x y x ≼ propio.high
    }

    función center() → f64 {
        devolver (propio.low + propio.high) ÷ 2.0
    }
}

función choose<T>(booleano first, T left, T right) → T {
    devolver cuando first entonces left sino right
}

inicio {
    sea Span bytes ← Span { low ← 0.0, high ← 255.0 }
    console.print("§"(bytes.center()))
    console.print("§"(choose(bytes.contains(300.0), "inside", "outside")))
    console.print("§"(-7 / 2))
}
```

## Français — French {#fr}

**Diacritic-rich Romance pack.** Provides native French keywords, types, intrinsics, and diagnostics over the same HIR.

*Architectural stress:* **Accented keywords and short-word collisions.** Ensures keyword-like identifier warnings stay accurate under French spellings.

```faber locale=fr
importer de "norma:console"

classe Span {
    soit f64 low
    soit f64 high

    fonction contains(f64 x) → booléen {
        retourner soi.low ≼ x et x ≼ soi.high
    }

    fonction center() → f64 {
        retourner (soi.low + soi.high) ÷ 2.0
    }
}

fonction choose<T>(booléen first, T left, T right) → T {
    retourner quand first alors left sinon right
}

principal {
    soit Span bytes ← Span { low ← 0.0, high ← 255.0 }
    console.print("§"(bytes.center()))
    console.print("§"(choose(bytes.contains(300.0), "inside", "outside")))
    console.print("§"(-7 / 2))
}
```

## Português (Brasil) — Brazilian Portuguese {#pt-br}

**Regional BCP-47 pack.** Proves regional BCP-47 locale tagging alongside full keyword, type, and diagnostic localization for Brazil.

*Architectural stress:* **Regional locale resolution (`pt-BR`).** Exercises exact BCP-47 pack lookup across CLI, frontmatter, and manifests.

```faber locale=pt-BR
importe de "norma:console"

classe Span {
    seja f64 low
    seja f64 high

    função contains(f64 x) → booleano {
        retorne próprio.low ≼ x e x ≼ próprio.high
    }

    função center() → f64 {
        retorne (próprio.low + próprio.high) ÷ 2.0
    }
}

função choose<T>(booleano first, T left, T right) → T {
    retorne quando first então left senão right
}

principal {
    seja Span bytes ← Span { low ← 0.0, high ← 255.0 }
    console.print("§"(bytes.center()))
    console.print("§"(choose(bytes.contains(300.0), "inside", "outside")))
    console.print("§"(-7 / 2))
}
```

## Русский — Russian {#ru}

**The Cyrillic pack.** Adds Cyrillic script coverage over the same grammar, glyphs, and diagnostic catalog.

*Architectural stress:* **Cyrillic script and confusables.** Separates visually similar Cyrillic/Latin tokens cleanly under sealed packs.

```faber locale=ru
импорт из "norma:console"

класс Span {
    пусть f64 low
    пусть f64 high

    функция contains(f64 x) → булево {
        верни сам.low ≼ x и x ≼ сам.high
    }

    функция center() → f64 {
        верни (сам.low + сам.high) ÷ 2.0
    }
}

функция choose<T>(булево first, T left, T right) → T {
    верни когда first тогда left иначе right
}

начало {
    пусть Span bytes ← Span { low ← 0.0, high ← 255.0 }
    console.print("§"(bytes.center()))
    console.print("§"(choose(bytes.contains(300.0), "inside", "outside")))
    console.print("§"(-7 / 2))
}
```

## Why not others {#why-not}

Reasonable languages that are deliberately absent, and what it would take to
add them:

| Language | Why not yet |
|---|---|
| **Japanese** | The natural next addition. Its concerns — Kanji/Kana mixing, paired constructs — overlap heavily with Chinese, so it adds reach more than new architecture. If the set grows, this is next. |
| **Korean** | Hangul handles cleanly under XID identifier rules, so it needs no new substrate work. |
| **Bengali · Tamil · Telugu · Gujarati** | Subsumed by Hindi as the Indic representative. Their packs inherit the substrate Hindi proved; they are additions, not new problems. |
| **Swahili · Hausa** | A genuine access wedge, but current LLM coverage is thin and developer populations small, so the authoring loop does not close yet. Worth revisiting as coverage improves. |

Absence is not judgement. A language missing from this list is missing because
it would not teach the compiler anything new — which means adding it later is
mostly translation, not architecture.

## What does not change {#invariant}

Across every pack above:

- **Glyphs** — `←` `→` `∴` `≡` `∪` `⇥` — never localize. Structure reads the
  same everywhere.
- **Identifiers and string literals** stay exactly as written.
- **The machine interior** — HIR, stable diagnostic codes, `norma:*` package
  ids — stays Latin behind the curtain, so tooling is not chasing a moving
  target.

Diagnostics render in your reader locale too. An error at the fault site is not
English prose sitting inside Thai source.

## Switching locale {#switching}

```bash
faber convert --to th-TH <package>
```

A reader locale is a rendering choice, not a fork. There is one grammar; only
its surface spelling moves.

Related: [Reader locales](/language/reader-locales.html) for the full
mechanism · [Glyphs and Latin](/language/glyphs.html) for why the glyphs hold
still · [Cheat sheet](/cheatsheet/) where every example carries all thirteen
surfaces
