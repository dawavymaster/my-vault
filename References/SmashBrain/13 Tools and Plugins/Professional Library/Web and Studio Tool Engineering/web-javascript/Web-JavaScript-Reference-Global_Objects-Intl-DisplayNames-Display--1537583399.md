---
title: MDN — Intl.DisplayNames() constructor
date: '2026-10-24'
tags:
- research
- studio-knowledge
- mdn
type: imported-reference
source_url: https://developer.mozilla.org/en-US/docs/Web/JavaScript/Reference/Global_Objects/Intl/DisplayNames/DisplayNames
source_revision: c6a89971a820ca6b76479a7ffc1b32c09aae2415
source_sha256: e8478fbcb614cc35acc99e8f91581ac74ff576e0b76b509cf5aaef9ac43bf759
review_status: automatically-converted; not individually manually studied
implementation_status: examples not executed
license: CC-BY-SA-2.5 prose; code terms depend on original date
platform: Web APIs and studio tooling; not Roblox APIs
source_prose_words: 372
---

# MDN — Intl.DisplayNames() constructor

Related: [Topic index](INDEX.md) · [Scope and conversion guide](../READ%20ME.md) · [Intl](Web-JavaScript-Reference-Global_Objects-Intl--280c28db7b.md) · [Intl.DisplayNames](Web-JavaScript-Reference-Global_Objects-Intl-DisplayNames--f8b4a7e518.md) · [Intl.DisplayNames.prototype.of()](Web-JavaScript-Reference-Global_Objects-Intl-DisplayNames-of--44a619e095.md) · [Intl.Locale](Web-JavaScript-Reference-Global_Objects-Intl-Locale--c10446662b.md) · [Intl.supportedValuesOf()](Web-JavaScript-Reference-Global_Objects-Intl-supportedValuesOf--821e711428.md) · [RangeError](Web-JavaScript-Reference-Global_Objects-RangeError--e552f82174.md)

> **Evidence:** licensed primary reference, automatically converted from a pinned source. Not a manual study or a tested SMASH implementation. Web-specific syntax must not be pasted into Luau.

## Attribution and scope

Original authors: **MDN contributors**. [Canonical page](https://developer.mozilla.org/en-US/docs/Web/JavaScript/Reference/Global_Objects/Intl/DisplayNames/DisplayNames) · [Pinned source](https://github.com/mdn/content/blob/c6a89971a820ca6b76479a7ffc1b32c09aae2415/files/en-us/web/javascript/reference/global_objects/intl/displaynames/displaynames/index.md) · [Contributor history](https://github.com/mdn/content/commits/c6a89971a820ca6b76479a7ffc1b32c09aae2415/files/en-us/web/javascript/reference/global_objects/intl/displaynames/displaynames/index.md).

Prose and this converted prose derivative: [CC BY-SA 2.5](https://creativecommons.org/licenses/by-sa/2.5/). Code examples have date-dependent CC0 or MIT terms; [complete upstream license](../Records/MDN-LICENSE.txt). Changes: local navigation, provenance metadata, template fallbacks and linked rather than copied media. Dynamic compatibility tables and executable samples are not bundled.

- page-type: `javascript-constructor`
- browser-compat: `javascript.builtins.Intl.DisplayNames.DisplayNames`

## Reference text

The **`Intl.DisplayNames()`** constructor creates [Intl.DisplayNames](Web-JavaScript-Reference-Global_Objects-Intl-DisplayNames--f8b4a7e518.md) objects.

[MDN InteractiveExample — JavaScript Demo: Intl.DisplayNames() constructor](https://developer.mozilla.org/en-US/docs/Web/JavaScript/Reference/Global_Objects/Intl/DisplayNames/DisplayNames)

```js interactive-example
const regionNamesInEnglish = new Intl.DisplayNames(["en"], { type: "region" });
const regionNamesInTraditionalChinese = new Intl.DisplayNames(["zh-Hant"], {
  type: "region",
});

console.log(regionNamesInEnglish.of("US"));
// Expected output: "United States"

console.log(regionNamesInTraditionalChinese.of("US"));
// Expected output: "美國"
```

## Syntax

```js-nolint
new Intl.DisplayNames(locales, options)
```

> [!NOTE]
> `Intl.DisplayNames()` can only be constructed with [`new`](Web-JavaScript-Reference-Operators-new--d988be5629.md). Attempting to call it without `new` throws a [TypeError](Web-JavaScript-Reference-Global_Objects-TypeError--6d994e6ace.md).

### Parameters

- `locales`
  - : A string with a [BCP 47 language tag](https://developer.mozilla.org/en-US/docs/Glossary/BCP%2047%20language%20tag) or an [Intl.Locale](Web-JavaScript-Reference-Global_Objects-Intl-Locale--c10446662b.md) instance, or an array of such locale identifiers. The runtime's default locale is used when `undefined` is passed or when none of the specified locale identifiers is supported. For the general form and interpretation of the `locales` argument, see [the parameter description on the `Intl` main page](Web-JavaScript-Reference-Global_Objects-Intl--280c28db7b.md).
- `options`
  - : An object containing the following properties, in the order they are retrieved:
    - `localeMatcher` *[optional]*
      - : The locale matching algorithm to use. Possible values are `"lookup"` and `"best fit"`; the default is `"best fit"`. For information about this option, see [Locale identification and negotiation](Web-JavaScript-Reference-Global_Objects-Intl--280c28db7b.md).
    - `style` *[optional]*
      - : The formatting style to use. Possible values are `"narrow"`, `"short"`, and `"long"`; the default is `"long"`.
    - `type`
      - : The type of display names to return from [`of()`](Web-JavaScript-Reference-Global_Objects-Intl-DisplayNames-of--44a619e095.md). Possible values are `"language"`, `"region"`, `"script"`, `"currency"`, `"calendar"`, and `"dateTimeField"`.
    - `fallback` *[optional]*
      - : What to return from `of()` if the input is structurally valid but there's no matching display name. Possible values are:
        - `"code"` (default)
          - : Return the input code itself.
        - `"none"`
          - : Return `undefined`.
    - `languageDisplay` *[optional]*
      - : How language names should be displayed. Only usable along with `type: "language"`. Possible values are:
        - `"dialect"` (default)
          - : Display special regional dialects using their own name. E.g. `"nl-BE"` will be displayed as `"Flemish"`.
        - `"standard"`
          - : Display all languages using standard format. E.g. `"nl-BE"` will be displayed as `"Dutch (Belgium)"`.

### Exceptions

- [TypeError](Web-JavaScript-Reference-Global_Objects-TypeError--6d994e6ace.md)
  - : Thrown if `options.type` is not provided.
- [RangeError](Web-JavaScript-Reference-Global_Objects-RangeError--e552f82174.md)
  - : Thrown if `locales` or `options` contain invalid values.

## Examples

### Basic usage

In basic use without specifying a locale, a formatted string in the default locale and
with default options is returned.

```js
console.log(new Intl.DisplayNames([], { type: "language" }).of("US"));
// 'us'
```

### Using type `dateTimeField`

Example using `dateTimeField` as a type option, will return the localized date time names strings.

```js
const dn = new Intl.DisplayNames("pt", { type: "dateTimeField" });
console.log(dn.of("era")); // 'era'
console.log(dn.of("year")); // 'ano'
console.log(dn.of("month")); // 'mês'
console.log(dn.of("quarter")); // 'trimestre'
console.log(dn.of("weekOfYear")); // 'semana'
console.log(dn.of("weekday")); // 'dia da semana'
console.log(dn.of("dayPeriod")); // 'AM/PM'
console.log(dn.of("day")); // 'dia'
console.log(dn.of("hour")); // 'hora'
console.log(dn.of("minute")); // 'minuto'
console.log(dn.of("second")); // 'segundo'
```

### Using type `calendar`

Example using `calendar` as a type option, will return the localized calendar names strings.

```js
const dn = new Intl.DisplayNames("en", { type: "calendar" });
console.log(dn.of("roc")); // 'Minguo Calendar'
console.log(dn.of("gregory")); // 'Gregorian Calendar'
console.log(dn.of("chinese")); // 'Chinese Calendar'
```

### Using type `language` with `languageDisplay`

Example using `language` as a type with `languageDisplay` options.

```js
// Using `dialect` option
const dnDialect = new Intl.DisplayNames("en", {
  type: "language",
  languageDisplay: "dialect",
});
console.log(dnDialect.of("en-GB")); // 'British English'

// Using `standard` option
const dnStd = new Intl.DisplayNames("en", {
  type: "language",
  languageDisplay: "standard",
});
console.log(dnStd.of("en-GB")); // 'English (United Kingdom)'
```

## Specifications

[Specification links — open upstream](https://developer.mozilla.org/en-US/docs/Web/JavaScript/Reference/Global_Objects/Intl/DisplayNames/DisplayNames)

## Browser compatibility

[Browser compatibility table — open upstream](https://developer.mozilla.org/en-US/docs/Web/JavaScript/Reference/Global_Objects/Intl/DisplayNames/DisplayNames)

## See also

- [Intl.DisplayNames](Web-JavaScript-Reference-Global_Objects-Intl-DisplayNames--f8b4a7e518.md)
- [Intl.supportedValuesOf()](Web-JavaScript-Reference-Global_Objects-Intl-supportedValuesOf--821e711428.md)
- [Intl](Web-JavaScript-Reference-Global_Objects-Intl--280c28db7b.md)
