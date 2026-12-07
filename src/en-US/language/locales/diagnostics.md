+++
title = "Diagnostics by locale"
section = "locales"
order = 2
sources = [
  "generator/locale-captures/",
]
# This page is about the vocabulary itself; the reader-span pass would
# otherwise translate the reference it exists to show.
translate_spans = false
+++

Diagnostics are structured facts before prose. Each carries a stable code and named arguments, and the reader pack owns the rendered template — so the same failure can be printed in any locale without changing the diagnosis.

One deliberately broken program, checked once per reader pack:

```console locale=la
# The closing quote is missing, so the string literal runs to the end of the
# line. Every reader pack renders the same E0064 in its own language.
fixum textus nuntius = "Salve, munde!
```

The failure is lexical, so it is identical in every locale: a string literal with no closing quote, `E0064`. Only the message text moves. Run `faber check --diagnostics-locale <locale>` to reproduce it.

## English (`en`) {#en}

```console locale=la
error[E0064] lex generator/locale-captures/error.fab
phase: lex
file: generator/locale-captures/error.fab
span: 170..184
source: fixum textus nuntius = "Salve, munde!
message: unterminated string literal (newline in string)
help: double-quoted text strings are single-line; write `\n` for a newline or use `«...»` for multiline text
explain: faber explain E0064
```

## Latin (`la`) {#la}

```console locale=la
error[E0064] lex generator/locale-captures/error.fab
phase: lex
file: generator/locale-captures/error.fab
span: 170..184
source: fixum textus nuntius = "Salve, munde!
message: litterale chordae non clausum (nova linea in chorda)
help: chordae duabus virgulis inclusae unius lineae sunt; scribe `\n` pro nova linea aut utere `«...»` pro textu multilineari
explain: faber explain E0064
```

## Arabic (`ar`) {#ar}

```console locale=la
error[E0064] lex generator/locale-captures/error.fab
phase: lex
file: generator/locale-captures/error.fab
span: 170..184
source: fixum textus nuntius = "Salve, munde!
message: حرفية سلسلة نصية غير مغلقة (سطر جديد داخل السلسلة)
help: السلاسل النصية بين علامتي اقتباس مزدوجتين أحادية السطر؛ اكتب `\n` لسطر جديد أو استخدم `«...»` لنص متعدد الأسطر
explain: faber explain E0064
```

## German (`de`) {#de}

```console locale=la
error[E0064] lex generator/locale-captures/error.fab
phase: lex
file: generator/locale-captures/error.fab
span: 170..184
source: fixum textus nuntius = "Salve, munde!
message: nicht abgeschlossenes String-Literal (Zeilenumbruch im String)
help: Text-Strings in doppelten Anführungszeichen sind einzeilig; schreibe `\n` für einen Zeilenumbruch oder verwende `«...»` für mehrzeiligen Text
explain: faber explain E0064
```

## Spanish (`es`) {#es}

```console locale=la
error[E0064] lex generator/locale-captures/error.fab
phase: lex
file: generator/locale-captures/error.fab
span: 170..184
source: fixum textus nuntius = "Salve, munde!
message: literal de cadena sin terminar (salto de línea dentro de la cadena)
help: las cadenas de texto entre comillas dobles son de una sola línea; escribe `\n` para un salto de línea o usa `«...»` para texto multilínea
explain: faber explain E0064
```

## French (`fr`) {#fr}

```console locale=la
error[E0064] lex generator/locale-captures/error.fab
phase: lex
file: generator/locale-captures/error.fab
span: 170..184
source: fixum textus nuntius = "Salve, munde!
message: littéral de chaîne non terminé (saut de ligne dans la chaîne)
help: les chaînes de texte entre guillemets doubles tiennent sur une seule ligne ; écrivez `\n` pour un saut de ligne ou utilisez `«...»` pour du texte multiligne
explain: faber explain E0064
```

## Hindi (`hi`) {#hi}

```console locale=la
error[E0064] lex generator/locale-captures/error.fab
phase: lex
file: generator/locale-captures/error.fab
span: 170..184
source: fixum textus nuntius = "Salve, munde!
message: समाप्त न हुआ string literal (string में newline)
help: double-quoted text strings एक-पंक्ति होती हैं; newline के लिए `\n` लिखें या बहु-पंक्ति text के लिए `«...»` का उपयोग करें
explain: faber explain E0064
```

## Brazilian Portuguese (`pt-BR`) {#pt-br}

```console locale=la
error[E0064] lex generator/locale-captures/error.fab
phase: lex
file: generator/locale-captures/error.fab
span: 170..184
source: fixum textus nuntius = "Salve, munde!
message: literal de string não terminado (quebra de linha na string)
help: strings entre aspas duplas são de linha única; escreva `\n` para quebra de linha ou use `«...»` para texto multilinha
explain: faber explain E0064
```

## Russian (`ru`) {#ru}

```console locale=la
error[E0064] lex generator/locale-captures/error.fab
phase: lex
file: generator/locale-captures/error.fab
span: 170..184
source: fixum textus nuntius = "Salve, munde!
message: незавершённый строковый литерал (перевод строки внутри строки)
help: текстовые строки в двойных кавычках однострочные; используйте `\n` для перевода строки или `«...»` для многострочного текста
explain: faber explain E0064
```

## Thai (`th-TH`) {#th-th}

```console locale=la
error[E0064] lex generator/locale-captures/error.fab
phase: lex
file: generator/locale-captures/error.fab
span: 170..184
source: fixum textus nuntius = "Salve, munde!
message: ลิเทอรัลสตริงไม่ปิดท้าย (มีขึ้นบรรทัดใหม่ในสตริง)
help: สตริงข้อความในเครื่องหมายคำพูดคู่เป็นแบบบรรทัดเดียว; เขียน `\n` สำหรับการขึ้นบรรทัดใหม่ หรือใช้ `«...»` สำหรับข้อความหลายบรรทัด
explain: faber explain E0064
```

## Vietnamese (`vi`) {#vi}

```console locale=la
error[E0064] lex generator/locale-captures/error.fab
phase: lex
file: generator/locale-captures/error.fab
span: 170..184
source: fixum textus nuntius = "Salve, munde!
message: literal chuỗi chưa được đóng (có ký tự xuống dòng trong chuỗi)
help: chuỗi văn bản trong dấu ngoặc kép chỉ nằm trên một dòng; hãy viết `\n` để xuống dòng hoặc dùng `«...»` cho văn bản nhiều dòng
explain: faber explain E0064
```

## Simplified Chinese (`zh-Hans`) {#zh-hans}

```console locale=la
error[E0064] lex generator/locale-captures/error.fab
phase: lex
file: generator/locale-captures/error.fab
span: 170..184
source: fixum textus nuntius = "Salve, munde!
message: 未闭合的字符串字面量（字符串中包含换行符）
help: 双引号文本字符串必须为单行；换行请写 `\n`，多行文本请使用 `«...»`
explain: faber explain E0064
```

## Traditional Chinese (`zh-Hant`) {#zh-hant}

```console locale=la
error[E0064] lex generator/locale-captures/error.fab
phase: lex
file: generator/locale-captures/error.fab
span: 170..184
source: fixum textus nuntius = "Salve, munde!
message: 未結束的字串字面值（字串中含有換行）
help: 雙引號文字字串為單行形式；請以 `\n` 表示換行，或使用 `«...»` 表示多行文字
explain: faber explain E0064
```

---

[All reader locales](/language/reader-locales.html) · [Keyword reference](/language/locales/keywords.html)
