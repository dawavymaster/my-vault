---
title: MDN — Intl.Locale() constructor
date: '2026-10-24'
tags:
- research
- studio-knowledge
- mdn
type: imported-reference
source_url: https://developer.mozilla.org/en-US/docs/Web/JavaScript/Reference/Global_Objects/Intl/Locale/Locale
source_revision: c6a89971a820ca6b76479a7ffc1b32c09aae2415
source_sha256: 5cd474abb821bfc05bfda903c2679c835b75e95c95fc1c2aaf1017ee264c7f0f
review_status: automatically-converted; not individually manually studied
implementation_status: examples not executed
license: CC-BY-SA-2.5 prose; code terms depend on original date
platform: Web APIs and studio tooling; not Roblox APIs
source_prose_words: 590
---

# MDN — Intl.Locale() constructor

Related: [Topic index](INDEX.md) · [Scope and conversion guide](../READ%20ME.md) · [Intl](Web-JavaScript-Reference-Global_Objects-Intl--280c28db7b.md) · [Intl.Collator](Web-JavaScript-Reference-Global_Objects-Intl-Collator--318354668f.md) · [Intl.Locale](Web-JavaScript-Reference-Global_Objects-Intl-Locale--c10446662b.md) · [Intl.Locale.prototype.calendar](Web-JavaScript-Reference-Global_Objects-Intl-Locale-calendar--116f78bfec.md) · [Intl.Locale.prototype.caseFirst](Web-JavaScript-Reference-Global_Objects-Intl-Locale-caseFirst--0c41b1b190.md) · [Intl.Locale.prototype.collation](Web-JavaScript-Reference-Global_Objects-Intl-Locale-collation--814df01bcf.md)

> **Evidence:** licensed primary reference, automatically converted from a pinned source. Not a manual study or a tested SMASH implementation. Web-specific syntax must not be pasted into Luau.

## Attribution and scope

Original authors: **MDN contributors**. [Canonical page](https://developer.mozilla.org/en-US/docs/Web/JavaScript/Reference/Global_Objects/Intl/Locale/Locale) · [Pinned source](https://github.com/mdn/content/blob/c6a89971a820ca6b76479a7ffc1b32c09aae2415/files/en-us/web/javascript/reference/global_objects/intl/locale/locale/index.md) · [Contributor history](https://github.com/mdn/content/commits/c6a89971a820ca6b76479a7ffc1b32c09aae2415/files/en-us/web/javascript/reference/global_objects/intl/locale/locale/index.md).

Prose and this converted prose derivative: [CC BY-SA 2.5](https://creativecommons.org/licenses/by-sa/2.5/). Code examples have date-dependent CC0 or MIT terms; [complete upstream license](../Records/MDN-LICENSE.txt). Changes: local navigation, provenance metadata, template fallbacks and linked rather than copied media. Dynamic compatibility tables and executable samples are not bundled.

- page-type: `javascript-constructor`
- browser-compat: `javascript.builtins.Intl.Locale.Locale`

## Reference text

The **`Intl.Locale()`** constructor creates [Intl.Locale](Web-JavaScript-Reference-Global_Objects-Intl-Locale--c10446662b.md) objects.

[MDN InteractiveExample — JavaScript Demo: Intl.Locale() constructor](https://developer.mozilla.org/en-US/docs/Web/JavaScript/Reference/Global_Objects/Intl/Locale/Locale)

```js interactive-example
const korean = new Intl.Locale("ko", {
  script: "Kore",
  region: "KR",
  hourCycle: "h23",
  calendar: "gregory",
});

const japanese = new Intl.Locale("ja-Jpan-JP-u-ca-japanese-hc-h12");

console.log(korean.baseName, japanese.baseName);
// Expected output: "ko-Kore-KR" "ja-Jpan-JP"

console.log(korean.hourCycle, japanese.hourCycle);
// Expected output: "h23" "h12"
```

## Syntax

```js-nolint
new Intl.Locale(tag)
new Intl.Locale(tag, options)
```

> [!NOTE]
> `Intl.Locale()` can only be constructed with [`new`](Web-JavaScript-Reference-Operators-new--d988be5629.md). Attempting to call it without `new` throws a [TypeError](Web-JavaScript-Reference-Global_Objects-TypeError--6d994e6ace.md).

### Parameters

- `tag`
  - : The Unicode locale identifier string. For the syntax of locale identifier strings, see the [Intl main page](Web-JavaScript-Reference-Global_Objects-Intl--280c28db7b.md). Note that the `Intl.Locale` constructor, unlike most other `Intl` constructors, does not accept an array of locales or `undefined`.
- `options`
  - : An object that contains configuration for the Locale. Option values here take priority over extension keys in the locale identifier. Possible properties are:
    - `language`
      - : The [language](Web-JavaScript-Reference-Global_Objects-Intl-Locale-language--7a51e9cd84.md). Any syntactically valid string following the [`unicode_language_subtag`](https://unicode.org/reports/tr35/#unicode_language_subtag) grammar (2–3 or 5–8 letters) is accepted, but the implementation only recognizes certain kinds.
    - `script`
      - : The [script](Web-JavaScript-Reference-Global_Objects-Intl-Locale-script--6c86b159cd.md). Any syntactically valid string following the [`unicode_script_subtag`](https://unicode.org/reports/tr35/#unicode_script_subtag) grammar (4 letters) is accepted, but the implementation only recognizes certain kinds.
    - `region`
      - : The [region](Web-JavaScript-Reference-Global_Objects-Intl-Locale-region--74e8891fdc.md). Any syntactically valid string following the [`unicode_region_subtag`](https://unicode.org/reports/tr35/#unicode_region_subtag) grammar (either 2 letters or 3 digits) is accepted, but the implementation only recognizes certain kinds.
    - `variants`
      - : The [variants](Web-JavaScript-Reference-Global_Objects-Intl-Locale-variants--9e91c10e68.md). It should be a dash (`-`) separated list of _unique_ variant tags, where each tag is any syntactically valid string following the [`unicode_variant_subtag`](https://unicode.org/reports/tr35/#unicode_variant_subtag) grammar (either 5–8 alphanumerals or a digit followed by 3 alphanumerals), but the implementation only recognizes certain kinds.
    - `calendar`
      - : The [calendar](Web-JavaScript-Reference-Global_Objects-Intl-Locale-calendar--116f78bfec.md). Any syntactically valid string following the [`type`](https://unicode.org/reports/tr35/#Unicode_locale_identifier) grammar (one or more segments of 3–8 alphanumerals, joined by hyphens) is accepted, but the implementation only recognizes certain kinds, which are listed in [`Intl.supportedValuesOf()`](Web-JavaScript-Reference-Global_Objects-Intl-supportedValuesOf--821e711428.md).
    - `collation`
      - : The [collation](Web-JavaScript-Reference-Global_Objects-Intl-Locale-collation--814df01bcf.md). Any syntactically valid string following the `type` grammar is accepted, but the implementation only recognizes certain kinds, which are listed in [`Intl.supportedValuesOf()`](Web-JavaScript-Reference-Global_Objects-Intl-supportedValuesOf--821e711428.md).
    - `numberingSystem`
      - : The [numbering system](Web-JavaScript-Reference-Global_Objects-Intl-Locale-numberingSyst--f0785f23fb.md). Any syntactically valid string following the `type` grammar is accepted, but the implementation only recognizes certain kinds, which are listed in [`Intl.supportedValuesOf()`](Web-JavaScript-Reference-Global_Objects-Intl-supportedValuesOf--821e711428.md).
    - `caseFirst`
      - : The [case-first sort option](Web-JavaScript-Reference-Global_Objects-Intl-Locale-caseFirst--0c41b1b190.md). Possible values are `"upper"`, `"lower"`, or `"false"`.
    - `hourCycle`
      - : The [hour cycle](Web-JavaScript-Reference-Global_Objects-Intl-Locale-hourCycle--6c219874b7.md). Possible values are `"h23"`, `"h12"`, `"h11"`, or the practically unused `"h24"`, which are explained in [`Intl.Locale.prototype.getHourCycles`](Web-JavaScript-Reference-Global_Objects-Intl-Locale-getHourCycles--b182e87b86.md)
    - `numeric`
      - : The [numeric sort option](Web-JavaScript-Reference-Global_Objects-Intl-Locale-numeric--9af815e8a0.md). A boolean.

## Examples

### Basic usage

At its very simplest, the `Intl.Locale()` constructor takes
a locale identifier string as its argument:

```js
const us = new Intl.Locale("en-US");
```

### Using the Locale constructor with an options object

The constructor also takes an optional configuration object argument, which can contain
any of several extension types. For example, set the
[`hourCycle`](Web-JavaScript-Reference-Global_Objects-Intl-Locale-hourCycle--6c219874b7.md)
property of the configuration object to your desired hour cycle type, and then pass it
into the constructor:

```js
const locale = new Intl.Locale("en-US", { hourCycle: "h12" });
console.log(locale.hourCycle); // "h12"
```

## Specifications

[Specification links — open upstream](https://developer.mozilla.org/en-US/docs/Web/JavaScript/Reference/Global_Objects/Intl/Locale/Locale)

## Browser compatibility

[Browser compatibility table — open upstream](https://developer.mozilla.org/en-US/docs/Web/JavaScript/Reference/Global_Objects/Intl/Locale/Locale)

## See also

- [Intl.Collator](Web-JavaScript-Reference-Global_Objects-Intl-Collator--318354668f.md)
- [Canonical Unicode Locale Identifiers](https://www.unicode.org/reports/tr35/#Canonical_Unicode_Locale_Identifiers) in the Unicode locale data markup language spec
