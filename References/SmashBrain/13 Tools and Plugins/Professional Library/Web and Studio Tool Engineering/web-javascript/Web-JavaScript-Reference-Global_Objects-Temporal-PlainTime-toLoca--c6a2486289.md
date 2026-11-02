---
title: MDN — Temporal.PlainTime.prototype.toLocaleString()
date: '2026-10-24'
tags:
- research
- studio-knowledge
- mdn
type: imported-reference
source_url: https://developer.mozilla.org/en-US/docs/Web/JavaScript/Reference/Global_Objects/Temporal/PlainTime/toLocaleString
source_revision: c6a89971a820ca6b76479a7ffc1b32c09aae2415
source_sha256: 8a57e81f9c58c5cfb4d66ac7087d46e3f6e2c7782fe6debbbd3bf42c1e72ef2f
review_status: automatically-converted; not individually manually studied
implementation_status: examples not executed
license: CC-BY-SA-2.5 prose; code terms depend on original date
platform: Web APIs and studio tooling; not Roblox APIs
source_prose_words: 546
---

# MDN — Temporal.PlainTime.prototype.toLocaleString()

Related: [Topic index](INDEX.md) · [Scope and conversion guide](../READ%20ME.md) · [Intl.DateTimeFormat](Web-JavaScript-Reference-Global_Objects-Intl-DateTimeFormat--5e159bf561.md) · [Intl.DateTimeFormat() constructor](Web-JavaScript-Reference-Global_Objects-Intl-DateTimeFormat-DateT--36453be31f.md) · [Intl.DateTimeFormat.prototype.format()](Web-JavaScript-Reference-Global_Objects-Intl-DateTimeFormat-forma--e32866de0d.md) · [RangeError](Web-JavaScript-Reference-Global_Objects-RangeError--e552f82174.md) · [Temporal.PlainTime](Web-JavaScript-Reference-Global_Objects-Temporal-PlainTime--0ec99845fd.md) · [Temporal.PlainTime.prototype.toString()](Web-JavaScript-Reference-Global_Objects-Temporal-PlainTime-toStri--21ee53768d.md)

> **Evidence:** licensed primary reference, automatically converted from a pinned source. Not a manual study or a tested SMASH implementation. Web-specific syntax must not be pasted into Luau.

## Attribution and scope

Original authors: **MDN contributors**. [Canonical page](https://developer.mozilla.org/en-US/docs/Web/JavaScript/Reference/Global_Objects/Temporal/PlainTime/toLocaleString) · [Pinned source](https://github.com/mdn/content/blob/c6a89971a820ca6b76479a7ffc1b32c09aae2415/files/en-us/web/javascript/reference/global_objects/temporal/plaintime/tolocalestring/index.md) · [Contributor history](https://github.com/mdn/content/commits/c6a89971a820ca6b76479a7ffc1b32c09aae2415/files/en-us/web/javascript/reference/global_objects/temporal/plaintime/tolocalestring/index.md).

Prose and this converted prose derivative: [CC BY-SA 2.5](https://creativecommons.org/licenses/by-sa/2.5/). Code examples have date-dependent CC0 or MIT terms; [complete upstream license](../Records/MDN-LICENSE.txt). Changes: local navigation, provenance metadata, template fallbacks and linked rather than copied media. Dynamic compatibility tables and executable samples are not bundled.

- page-type: `javascript-instance-method`
- browser-compat: `javascript.builtins.Temporal.PlainTime.toLocaleString`

## Reference text

The **`toLocaleString()`** method of [Temporal.PlainTime](Web-JavaScript-Reference-Global_Objects-Temporal-PlainTime--0ec99845fd.md) instances returns a string with a language-sensitive representation of this time. In implementations with [`Intl.DateTimeFormat` API](Web-JavaScript-Reference-Global_Objects-Intl-DateTimeFormat--5e159bf561.md) support, this method delegates to `Intl.DateTimeFormat`.

Every time `toLocaleString` is called, it has to perform a search in a big database of localization strings, which is potentially inefficient. When the method is called many times with the same arguments, it is better to create an [Intl.DateTimeFormat](Web-JavaScript-Reference-Global_Objects-Intl-DateTimeFormat--5e159bf561.md) object and use its [format()](Web-JavaScript-Reference-Global_Objects-Intl-DateTimeFormat-forma--e32866de0d.md) method, because a `DateTimeFormat` object remembers the arguments passed to it and may decide to cache a slice of the database, so future `format` calls can search for localization strings within a more constrained context.

## Syntax

```js-nolint
toLocaleString()
toLocaleString(locales)
toLocaleString(locales, options)
```

### Parameters

The `locales` and `options` parameters customize the behavior of the function and let applications specify the language whose formatting conventions should be used.

In implementations that support the [`Intl.DateTimeFormat` API](Web-JavaScript-Reference-Global_Objects-Intl-DateTimeFormat--5e159bf561.md), these parameters correspond exactly to the [`Intl.DateTimeFormat()`](Web-JavaScript-Reference-Global_Objects-Intl-DateTimeFormat-DateT--36453be31f.md) constructor's parameters. Implementations without `Intl.DateTimeFormat` support return the exact same string as [toString()](Web-JavaScript-Reference-Global_Objects-Temporal-PlainTime-toStri--21ee53768d.md), ignoring both parameters.

- `locales` *[optional]*
  - : A string with a [BCP 47 language tag](https://developer.mozilla.org/en-US/docs/Glossary/BCP%2047%20language%20tag), or an array of such strings. Corresponds to the [`locales`](Web-JavaScript-Reference-Global_Objects-Intl-DateTimeFormat-DateT--36453be31f.md) parameter of the `Intl.DateTimeFormat()` constructor.
- `options` *[optional]*
  - : An object adjusting the output format. Corresponds to the [`options`](Web-JavaScript-Reference-Global_Objects-Intl-DateTimeFormat-DateT--36453be31f.md) parameter of the `Intl.DateTimeFormat()` constructor. Regarding the [date-time component options](Web-JavaScript-Reference-Global_Objects-Intl-DateTimeFormat-DateT--36453be31f.md) and the style shortcuts (`dateStyle` and `timeStyle`), the options should follow one of these forms:
    - Provide none of them: `hour`, `minute`, and `second` will default to `"numeric"`.
    - Provide `timeStyle` only: it expands to `dayPeriod`, `hour`, `minute`, `second`, and `fractionalSecondDigits` formats.
    - Provide some date-time component options, where at least one of them is a time option (`dayPeriod`, `hour`, `minute`, `second`, `fractionalSecondDigits`). Only the specified time components will be included in the output.

See the [`Intl.DateTimeFormat()` constructor](Web-JavaScript-Reference-Global_Objects-Intl-DateTimeFormat-DateT--36453be31f.md) for details on these parameters and how to use them.

### Return value

A string representing the given time according to language-specific conventions.

In implementations with `Intl.DateTimeFormat`, this is equivalent to `new Intl.DateTimeFormat(locales, options).format(time)`, where `options` has been normalized as described above.

> [!NOTE]
> Most of the time, the formatting returned by `toLocaleString()` is consistent. However, the output may vary between implementations, even within the same locale — output variations are by design and allowed by the specification. It may also not be what you expect. For example, the string may use non-breaking spaces or be surrounded by bidirectional control characters. You should not compare the results of `toLocaleString()` to hardcoded constants.

### Exceptions

- [RangeError](Web-JavaScript-Reference-Global_Objects-RangeError--e552f82174.md)
  - : Thrown if any of the options is invalid.
- [TypeError](Web-JavaScript-Reference-Global_Objects-TypeError--6d994e6ace.md)
  - : Thrown if any of the options is not of the expected type.

## Examples

### Using toLocaleString()

Basic use of this method without specifying a `locale` returns a formatted string in the default locale and with default options.

```js
const time = Temporal.PlainTime.from("12:34:56");

console.log(time.toLocaleString()); // 12:34:56 PM (assuming en-US locale)
```

### Using toLocaleString() with options

You can customize which parts of the time are included in the output by providing the `options` parameter.

```js
const time = Temporal.PlainTime.from("12:34:56");
time.toLocaleString("en-US", { timeStyle: "short" }); // 12:34 PM
time.toLocaleString("en-US", { hour: "2-digit" }); // 12 PM
```

## Specifications

[Specification links — open upstream](https://developer.mozilla.org/en-US/docs/Web/JavaScript/Reference/Global_Objects/Temporal/PlainTime/toLocaleString)

## Browser compatibility

[Browser compatibility table — open upstream](https://developer.mozilla.org/en-US/docs/Web/JavaScript/Reference/Global_Objects/Temporal/PlainTime/toLocaleString)

## See also

- [Temporal.PlainTime](Web-JavaScript-Reference-Global_Objects-Temporal-PlainTime--0ec99845fd.md)
- [Intl.DateTimeFormat](Web-JavaScript-Reference-Global_Objects-Intl-DateTimeFormat--5e159bf561.md)
- [Temporal.PlainTime.prototype.toJSON()](https://developer.mozilla.org/en-US/docs/Web/JavaScript/Reference/Global_Objects/Temporal/PlainTime/toJSON)
- [Temporal.PlainTime.prototype.toString()](Web-JavaScript-Reference-Global_Objects-Temporal-PlainTime-toStri--21ee53768d.md)
