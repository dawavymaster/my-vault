---
title: MDN — Intl.DateTimeFormat.prototype.format()
date: '2026-10-24'
tags:
- research
- studio-knowledge
- mdn
type: imported-reference
source_url: https://developer.mozilla.org/en-US/docs/Web/JavaScript/Reference/Global_Objects/Intl/DateTimeFormat/format
source_revision: c6a89971a820ca6b76479a7ffc1b32c09aae2415
source_sha256: 4b5dfa3bb911a944e679911c6c4efb9b776740b49636a5ce35cb85c11c070dd3
review_status: automatically-converted; not individually manually studied
implementation_status: examples not executed
license: CC-BY-SA-2.5 prose; code terms depend on original date
platform: Web APIs and studio tooling; not Roblox APIs
source_prose_words: 241
---

# MDN — Intl.DateTimeFormat.prototype.format()

Related: [Topic index](INDEX.md) · [Scope and conversion guide](../READ%20ME.md) · [Date](Web-JavaScript-Reference-Global_Objects-Date--efe0dc9010.md) · [Date.now()](Web-JavaScript-Reference-Global_Objects-Date-now--7a37fbe147.md) · [Intl.DateTimeFormat](Web-JavaScript-Reference-Global_Objects-Intl-DateTimeFormat--5e159bf561.md) · [Temporal.PlainDate](Web-JavaScript-Reference-Global_Objects-Temporal-PlainDate--1f5897ab8a.md) · [Temporal.PlainDateTime](Web-JavaScript-Reference-Global_Objects-Temporal-PlainDateTime--6561d8d7ee.md) · [Temporal.PlainMonthDay](Web-JavaScript-Reference-Global_Objects-Temporal-PlainMonthDay--5da041b42c.md)

> **Evidence:** licensed primary reference, automatically converted from a pinned source. Not a manual study or a tested SMASH implementation. Web-specific syntax must not be pasted into Luau.

## Attribution and scope

Original authors: **MDN contributors**. [Canonical page](https://developer.mozilla.org/en-US/docs/Web/JavaScript/Reference/Global_Objects/Intl/DateTimeFormat/format) · [Pinned source](https://github.com/mdn/content/blob/c6a89971a820ca6b76479a7ffc1b32c09aae2415/files/en-us/web/javascript/reference/global_objects/intl/datetimeformat/format/index.md) · [Contributor history](https://github.com/mdn/content/commits/c6a89971a820ca6b76479a7ffc1b32c09aae2415/files/en-us/web/javascript/reference/global_objects/intl/datetimeformat/format/index.md).

Prose and this converted prose derivative: [CC BY-SA 2.5](https://creativecommons.org/licenses/by-sa/2.5/). Code examples have date-dependent CC0 or MIT terms; [complete upstream license](../Records/MDN-LICENSE.txt). Changes: local navigation, provenance metadata, template fallbacks and linked rather than copied media. Dynamic compatibility tables and executable samples are not bundled.

- page-type: `javascript-instance-method`
- browser-compat: `javascript.builtins.Intl.DateTimeFormat.format`

## Reference text

The **`format()`** method of [Intl.DateTimeFormat](Web-JavaScript-Reference-Global_Objects-Intl-DateTimeFormat--5e159bf561.md) instances formats a date according to the locale and formatting options of this `Intl.DateTimeFormat` object.

[MDN InteractiveExample — JavaScript Demo: Intl.DateTimeFormat.prototype.format()](https://developer.mozilla.org/en-US/docs/Web/JavaScript/Reference/Global_Objects/Intl/DateTimeFormat/format)

```js interactive-example
const options = {
  weekday: "long",
  year: "numeric",
  month: "long",
  day: "numeric",
};
const date = new Date(2012, 5);

const dateTimeFormat1 = new Intl.DateTimeFormat("sr-RS", options);
console.log(dateTimeFormat1.format(date));
// Expected output: "петак, 1. јун 2012."

const dateTimeFormat2 = new Intl.DateTimeFormat("en-GB", options);
console.log(dateTimeFormat2.format(date));
// Expected output: "Friday, 1 June 2012"

const dateTimeFormat3 = new Intl.DateTimeFormat("en-US", options);
console.log(dateTimeFormat3.format(date));
// Expected output: "Friday, June 1, 2012"
```

## Syntax

```js-nolint
format(date)
```

### Parameters

- `date`
  - : The date to format. Can be a [Date](Web-JavaScript-Reference-Global_Objects-Date--efe0dc9010.md) or [Temporal.PlainDateTime](Web-JavaScript-Reference-Global_Objects-Temporal-PlainDateTime--6561d8d7ee.md) object. Additionally can be a [Temporal.PlainTime](Web-JavaScript-Reference-Global_Objects-Temporal-PlainTime--0ec99845fd.md), [Temporal.PlainDate](Web-JavaScript-Reference-Global_Objects-Temporal-PlainDate--1f5897ab8a.md), [Temporal.PlainYearMonth](Web-JavaScript-Reference-Global_Objects-Temporal-PlainYearMonth--23d756d1ee.md), or [Temporal.PlainMonthDay](Web-JavaScript-Reference-Global_Objects-Temporal-PlainMonthDay--5da041b42c.md) object if the `DateTimeFormat` object was configured to print at least one relevant part of the date.

    > [!NOTE]
    > A [Temporal.ZonedDateTime](Web-JavaScript-Reference-Global_Objects-Temporal-ZonedDateTime--d4f5d3050d.md) object will always throw a `TypeError`; use [Temporal.ZonedDateTime.prototype.toLocaleString()](Web-JavaScript-Reference-Global_Objects-Temporal-ZonedDateTime-to--94a0082cf9.md) or convert it to a [Temporal.PlainDateTime](Web-JavaScript-Reference-Global_Objects-Temporal-PlainDateTime--6561d8d7ee.md) object instead.

    Omitting it results in formatting the current date (as returned by [Date.now()](Web-JavaScript-Reference-Global_Objects-Date-now--7a37fbe147.md)), which could be slightly confusing, so it is advisable to always explicitly pass a date.

### Return value

A string representing the given `date` formatted according to the locale and formatting options of this [Intl.DateTimeFormat](Web-JavaScript-Reference-Global_Objects-Intl-DateTimeFormat--5e159bf561.md) object.

> [!NOTE]
> Most of the time, the formatting returned by `format()` is consistent. However, the output may vary between implementations, even within the same locale — output variations are by design and allowed by the specification. It may also not be what you expect. For example, the string may use non-breaking spaces or be surrounded by bidirectional control characters. You should not compare the results of `format()` to hardcoded constants.

## Examples

### Using format

Use the `format` getter function for formatting a single date, here for
Serbia:

```js
const options = {
  weekday: "long",
  year: "numeric",
  month: "long",
  day: "numeric",
};
const dateTimeFormat = new Intl.DateTimeFormat("sr-RS", options);
console.log(dateTimeFormat.format(new Date()));
// "недеља, 7. април 2013."
```

### Using format with map

Use the `format` getter function for formatting all dates in an array. Note
that the function is bound to the [Intl.DateTimeFormat](Web-JavaScript-Reference-Global_Objects-Intl-DateTimeFormat--5e159bf561.md)
from which it was obtained, so it can be passed directly to
[Array.prototype.map()](https://developer.mozilla.org/en-US/docs/Web/JavaScript/Reference/Global_Objects/Array/prototype/map).

```js
const a = [new Date(2012, 8), new Date(2012, 11), new Date(2012, 3)];
const options = { year: "numeric", month: "long" };
const dateTimeFormat = new Intl.DateTimeFormat("pt-BR", options);
const formatted = a.map(dateTimeFormat.format);
console.log(formatted.join("; "));
// "setembro de 2012; dezembro de 2012; abril de 2012"
```

## Specifications

[Specification links — open upstream](https://developer.mozilla.org/en-US/docs/Web/JavaScript/Reference/Global_Objects/Intl/DateTimeFormat/format)

## Browser compatibility

[Browser compatibility table — open upstream](https://developer.mozilla.org/en-US/docs/Web/JavaScript/Reference/Global_Objects/Intl/DateTimeFormat/format)

## See also

- [Intl.DateTimeFormat](Web-JavaScript-Reference-Global_Objects-Intl-DateTimeFormat--5e159bf561.md)
