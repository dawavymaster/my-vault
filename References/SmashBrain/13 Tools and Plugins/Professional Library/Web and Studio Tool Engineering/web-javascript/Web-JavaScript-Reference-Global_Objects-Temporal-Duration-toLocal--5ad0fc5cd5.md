---
title: MDN — Temporal.Duration.prototype.toLocaleString()
date: '2026-10-24'
tags:
- research
- studio-knowledge
- mdn
type: imported-reference
source_url: https://developer.mozilla.org/en-US/docs/Web/JavaScript/Reference/Global_Objects/Temporal/Duration/toLocaleString
source_revision: c6a89971a820ca6b76479a7ffc1b32c09aae2415
source_sha256: cfbdf9b29a601cd427721b1c5acd3872e86f0b609a6954c625f9312b9129d1b2
review_status: automatically-converted; not individually manually studied
implementation_status: examples not executed
license: CC-BY-SA-2.5 prose; code terms depend on original date
platform: Web APIs and studio tooling; not Roblox APIs
source_prose_words: 405
---

# MDN — Temporal.Duration.prototype.toLocaleString()

Related: [Topic index](INDEX.md) · [Scope and conversion guide](../READ%20ME.md) · [Intl.DurationFormat](Web-JavaScript-Reference-Global_Objects-Intl-DurationFormat--97542aa8f3.md) · [Intl.DurationFormat() constructor](Web-JavaScript-Reference-Global_Objects-Intl-DurationFormat-Durat--dda3c2b8b0.md) · [Intl.DurationFormat.prototype.format()](Web-JavaScript-Reference-Global_Objects-Intl-DurationFormat-forma--5a244c9d4e.md) · [Temporal.Duration](Web-JavaScript-Reference-Global_Objects-Temporal-Duration--95e3caaa8f.md) · [Temporal.Duration.prototype.toJSON()](Web-JavaScript-Reference-Global_Objects-Temporal-Duration-toJSON--0720a63cf9.md) · [Temporal.Duration.prototype.toString()](Web-JavaScript-Reference-Global_Objects-Temporal-Duration-toStrin--ffacf5064b.md)

> **Evidence:** licensed primary reference, automatically converted from a pinned source. Not a manual study or a tested SMASH implementation. Web-specific syntax must not be pasted into Luau.

## Attribution and scope

Original authors: **MDN contributors**. [Canonical page](https://developer.mozilla.org/en-US/docs/Web/JavaScript/Reference/Global_Objects/Temporal/Duration/toLocaleString) · [Pinned source](https://github.com/mdn/content/blob/c6a89971a820ca6b76479a7ffc1b32c09aae2415/files/en-us/web/javascript/reference/global_objects/temporal/duration/tolocalestring/index.md) · [Contributor history](https://github.com/mdn/content/commits/c6a89971a820ca6b76479a7ffc1b32c09aae2415/files/en-us/web/javascript/reference/global_objects/temporal/duration/tolocalestring/index.md).

Prose and this converted prose derivative: [CC BY-SA 2.5](https://creativecommons.org/licenses/by-sa/2.5/). Code examples have date-dependent CC0 or MIT terms; [complete upstream license](../Records/MDN-LICENSE.txt). Changes: local navigation, provenance metadata, template fallbacks and linked rather than copied media. Dynamic compatibility tables and executable samples are not bundled.

- page-type: `javascript-instance-method`
- browser-compat: `javascript.builtins.Temporal.Duration.toLocaleString`

## Reference text

The **`toLocaleString()`** method of [Temporal.Duration](Web-JavaScript-Reference-Global_Objects-Temporal-Duration--95e3caaa8f.md) instances returns a string with a language-sensitive representation of this duration. In implementations with [`Intl.DurationFormat` API](Web-JavaScript-Reference-Global_Objects-Intl-DurationFormat--97542aa8f3.md) support, this method delegates to `Intl.DurationFormat`.

Every time `toLocaleString` is called, it has to perform a search in a big database of localization strings, which is potentially inefficient. When the method is called many times with the same arguments, it is better to create an [Intl.DurationFormat](Web-JavaScript-Reference-Global_Objects-Intl-DurationFormat--97542aa8f3.md) object and use its [format()](Web-JavaScript-Reference-Global_Objects-Intl-DurationFormat-forma--5a244c9d4e.md) method, because a `DurationFormat` object remembers the arguments passed to it and may decide to cache a slice of the database, so future `format` calls can search for localization strings within a more constrained context.

## Syntax

```js-nolint
toLocaleString()
toLocaleString(locales)
toLocaleString(locales, options)
```

### Parameters

The `locales` and `options` parameters customize the behavior of the function and let applications specify the language whose formatting conventions should be used.

In implementations that support the [`Intl.DurationFormat` API](Web-JavaScript-Reference-Global_Objects-Intl-DurationFormat--97542aa8f3.md), these parameters correspond exactly to the [`Intl.DurationFormat()`](Web-JavaScript-Reference-Global_Objects-Intl-DurationFormat-Durat--dda3c2b8b0.md) constructor's parameters. Implementations without `Intl.DurationFormat` support return the exact same string as [toString()](Web-JavaScript-Reference-Global_Objects-Temporal-Duration-toStrin--ffacf5064b.md), ignoring both parameters.

- `locales` *[optional]*
  - : A string with a [BCP 47 language tag](https://developer.mozilla.org/en-US/docs/Glossary/BCP%2047%20language%20tag), or an array of such strings. Corresponds to the [`locales`](Web-JavaScript-Reference-Global_Objects-Intl-DurationFormat-Durat--dda3c2b8b0.md) parameter of the `Intl.DurationFormat()` constructor.
- `options` *[optional]*
  - : An object adjusting the output format. Corresponds to the [`options`](Web-JavaScript-Reference-Global_Objects-Intl-DurationFormat-Durat--dda3c2b8b0.md) parameter of the `Intl.DurationFormat()` constructor.

See the [`Intl.DurationFormat()` constructor](Web-JavaScript-Reference-Global_Objects-Intl-DurationFormat-Durat--dda3c2b8b0.md) for details on these parameters and how to use them.

### Return value

A string representing the given duration according to language-specific conventions.

In implementations with `Intl.DurationFormat`, this is equivalent to `new Intl.DurationFormat(locales, options).format(duration)`.

> [!NOTE]
> Most of the time, the formatting returned by `toLocaleString()` is consistent. However, the output may vary between implementations, even within the same locale — output variations are by design and allowed by the specification. It may also not be what you expect. For example, the string may use non-breaking spaces or be surrounded by bidirectional control characters. You should not compare the results of `toLocaleString()` to hardcoded constants.

## Examples

### Using toLocaleString()

Basic use of this method without specifying a `locale` returns a formatted string in the default locale and with default options.

```js
const duration = Temporal.Duration.from({ hours: 1, minutes: 30, seconds: 15 });

console.log(duration.toLocaleString()); // 1 hr, 30 min, 15 sec
```

## Specifications

[Specification links — open upstream](https://developer.mozilla.org/en-US/docs/Web/JavaScript/Reference/Global_Objects/Temporal/Duration/toLocaleString)

## Browser compatibility

[Browser compatibility table — open upstream](https://developer.mozilla.org/en-US/docs/Web/JavaScript/Reference/Global_Objects/Temporal/Duration/toLocaleString)

## See also

- [Temporal.Duration](Web-JavaScript-Reference-Global_Objects-Temporal-Duration--95e3caaa8f.md)
- [Intl.DurationFormat](Web-JavaScript-Reference-Global_Objects-Intl-DurationFormat--97542aa8f3.md)
- [Temporal.Duration.prototype.toJSON()](Web-JavaScript-Reference-Global_Objects-Temporal-Duration-toJSON--0720a63cf9.md)
- [Temporal.Duration.prototype.toString()](Web-JavaScript-Reference-Global_Objects-Temporal-Duration-toStrin--ffacf5064b.md)
