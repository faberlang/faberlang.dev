+++
title = "Locale examples"
section = "locales"
order = 3
sources = [
  "generator/portal/exemplars/",
]
# This page is about the vocabulary itself; the reader-span pass would
# otherwise translate the reference it exists to show.
translate_spans = false
+++

One program, thirteen reader surfaces. Faber source is written once and printed in whichever locale the reader asks for: keywords and type names change, while identifiers, strings, and the glyphs carrying structure stay put.

The panels below are captured `faber convert` output, not hand-written Thai or Arabic. The Latin panel is the identity pack's rendering; the rest are that same program rendered into each locale.

## English (`en`) {#en}

```text locale=en
import from "norma:console"

fn greet(string who) → string {
    let string msg ← "Salve, §!"(who)
    return msg
}

main {
    console.print(greet("munde"))
}
```

## Latin (`la`) {#la}

```faber locale=la
importa ex "norma:console"

functio greet(textus who) → textus {
    sit textus msg ← "Salve, §!"(who)
    redde msg
}

incipit {
    console.print(greet("munde"))
}
```

The same program on the identity pack, whose words are the pack keys.

## Arabic (`ar`) {#ar}

```text locale=ar
استورد من "norma:console"

دالة greet(نص who) → نص {
    ليكن نص msg ← "Salve, §!"(who)
    أعد msg
}

بداية {
    console.print(greet("munde"))
}
```

## German (`de`) {#de}

```text locale=de
importiere aus "norma:console"

funktion greet(text who) → text {
    sei text msg ← "Salve, §!"(who)
    rückgabe msg
}

start {
    console.print(greet("munde"))
}
```

## Spanish (`es`) {#es}

```text locale=es
importar desde "norma:console"

función greet(texto who) → texto {
    sea texto msg ← "Salve, §!"(who)
    devolver msg
}

inicio {
    console.print(greet("munde"))
}
```

## French (`fr`) {#fr}

```text locale=fr
importer de "norma:console"

fonction greet(chaîne who) → chaîne {
    soit chaîne msg ← "Salve, §!"(who)
    retourner msg
}

principal {
    console.print(greet("munde"))
}
```

## Hindi (`hi`) {#hi}

```text locale=hi
आयात सेवन "norma:console"

फलन greet(पाठ who) → पाठ {
    बैठा पाठ msg ← "Salve, §!"(who)
    लौटाओ msg
}

आरंभ {
    console.print(greet("munde"))
}
```

## Brazilian Portuguese (`pt-BR`) {#pt-br}

```text locale=pt-BR
importe de "norma:console"

função greet(texto who) → texto {
    seja texto msg ← "Salve, §!"(who)
    retorne msg
}

principal {
    console.print(greet("munde"))
}
```

## Russian (`ru`) {#ru}

```text locale=ru
импорт из "norma:console"

функция greet(текст who) → текст {
    пусть текст msg ← "Salve, §!"(who)
    верни msg
}

начало {
    console.print(greet("munde"))
}
```

## Thai (`th-TH`) {#th-th}

```text locale=th-TH
นำเข้า ออก "norma:console"

ฟังก์ชัน greet(ข้อความ who) → ข้อความ {
    กำหนด ข้อความ msg ← "Salve, §!"(who)
    คืน msg
}

เริ่ม {
    console.print(greet("munde"))
}
```

## Vietnamese (`vi`) {#vi}

```text locale=vi
nhập từ "norma:console"

hàm greet(văn_bản who) → văn_bản {
    đặt văn_bản msg ← "Salve, §!"(who)
    trả msg
}

bắt_đầu {
    console.print(greet("munde"))
}
```

## Simplified Chinese (`zh-Hans`) {#zh-hans}

```text locale=zh-Hans
导入 取自 "norma:console"

函数 greet(文本 who) → 文本 {
    设 文本 msg ← "Salve, §!"(who)
    返回 msg
}

入口 {
    console.print(greet("munde"))
}
```

## Traditional Chinese (`zh-Hant`) {#zh-hant}

```text locale=zh-Hant
匯入 取自 "norma:console"

函式 greet(文字 who) → 文字 {
    設為 文字 msg ← "Salve, §!"(who)
    傳回 msg
}

入口 {
    console.print(greet("munde"))
}
```

---

[All reader locales](/language/reader-locales.html) · [Keyword reference](/language/locales/keywords.html)
