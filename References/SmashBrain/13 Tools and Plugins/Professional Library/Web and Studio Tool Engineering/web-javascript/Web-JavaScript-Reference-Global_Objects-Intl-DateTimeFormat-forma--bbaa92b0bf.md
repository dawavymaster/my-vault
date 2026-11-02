---
title: MDN — Intl.DateTimeFormat.prototype.formatRange()
date: '2026-10-24'
tags:
- research
- studio-knowledge
- mdn
type: imported-reference
source_url: https://developer.mozilla.org/en-US/docs/Web/JavaScript/Reference/Global_Objects/Intl/DateTimeFormat/formatRange
source_revision: c6a89971a820ca6b76479a7ffc1b32c09aae2415
source_sha256: 1581dccb931adf77665c718c4a07ebdbfba55752ba40c1a32f685c5a4fe49bc5
review_status: automatically-converted; not individually manually studied
implementation_status: examples not executed
license: CC-BY-SA-2.5 prose; code terms depend on original date
platform: Web APIs and studio tooling; not Roblox APIs
source_prose_words: 168
---

# MDN — Intl.DateTimeFormat.prototype.formatRange()

Related: [Topic index](INDEX.md) · [Scope and conversion guide](../READ%20ME.md) · [Date](Web-JavaScript-Reference-Global_Objects-Date--efe0dc9010.md) · [Intl.DateTimeFormat](Web-JavaScript-Reference-Global_Objects-Intl-DateTimeFormat--5e159bf561.md) · [Temporal.PlainDate](Web-JavaScript-Reference-Global_Objects-Temporal-PlainDate--1f5897ab8a.md) · [Temporal.PlainDateTime](Web-JavaScript-Reference-Global_Objects-Temporal-PlainDateTime--6561d8d7ee.md) · [Temporal.PlainMonthDay](Web-JavaScript-Reference-Global_Objects-Temporal-PlainMonthDay--5da041b42c.md) · [Temporal.PlainTime](Web-JavaScript-Reference-Global_Objects-Temporal-PlainTime--0ec99845fd.md)

> **Evidence:** licensed primary reference, automatically converted from a pinned source. Not a manual study or a tested SMASH implementation. Web-specific syntax must not be pasted into Luau.

## Attribution and scope

Original authors: **MDN contributors**. [Canonical page](https://developer.mozilla.org/en-US/docs/Web/JavaScript/Reference/Global_Objects/Intl/DateTimeFormat/formatRange) · [Pinned source](https://github.com/mdn/content/blob/c6a89971a820ca6b76479a7ffc1b32c09aae2415/files/en-us/web/javascript/reference/global_objects/intl/datetimeformat/formatrange/index.md) · [Contributor history](https://github.com/mdn/content/commits/c6a89971a820ca6b76479a7ffc1b32c09aae2415/files/en-us/web/javascript/reference/global_objects/intl/datetimeformat/formatrange/index.md).

Prose and this converted prose derivative: [CC BY-SA 2.5](https://creativecommons.org/licenses/by-sa/2.5/). Code examples have date-dependent CC0 or MIT terms; [complete upstream license](../Records/MDN-LICENSE.txt). Changes: local navigation, provenance metadata, template fallbacks and linked rather than copied media. Dynamic compatibility tables and executable samples are not bundled.

- page-type: `javascript-instance-method`
- browser-compat: `javascript.builtins.Intl.DateTimeFormat.formatRange`

## Reference text

The **`formatRange()`** method of [Intl.DateTimeFormat](Web-JavaScript-Reference-Global_Objects-Intl-DateTimeFormat--5e159bf561.md) instances formats a
date range in the most concise way based on the locales and
options provided when instantiating this
`Intl.DateTimeFormat` object.

[MDN InteractiveExample — JavaScript Demo: Intl.DateTimeFormat.prototype.formatRange()](https://developer.mozilla.org/en-US/docs/Web/JavaScript/Reference/Global_Objects/Intl/DateTimeFormat/formatRange)

```js interactive-example
const options1 = {
  weekday: "long",
  year: "numeric",
  month: "long",
  day: "numeric",
};
const options2 = { year: "2-digit", month: "numeric", day: "numeric" };

const startDate = new Date(Date.UTC(2007, 0, 10, 10, 0, 0));
const endDate = new Date(Date.UTC(2008, 0, 10, 11, 0, 0));

const dateTimeFormat = new Intl.DateTimeFormat("en", options1);
console.log(dateTimeFormat.formatRange(startDate, endDate));
// Expected output: "Wednesday, January 10, 2007 – Thursday, January 10, 2008"

const dateTimeFormat2 = new Intl.DateTimeFormat("en", options2);
console.log(dateTimeFormat2.formatRange(startDate, endDate));
// Expected output: "1/10/07 – 1/10/08"
```

## Syntax

```js-nolint
formatRange(startDate, endDate)
```

### Parameters

- `startDate`
  - : The start of the date range. Can be a [Date](Web-JavaScript-Reference-Global_Objects-Date--efe0dc9010.md) or [Temporal.PlainDateTime](Web-JavaScript-Reference-Global_Objects-Temporal-PlainDateTime--6561d8d7ee.md) object. Additionally can be a [Temporal.PlainTime](Web-JavaScript-Reference-Global_Objects-Temporal-PlainTime--0ec99845fd.md), [Temporal.PlainDate](Web-JavaScript-Reference-Global_Objects-Temporal-PlainDate--1f5897ab8a.md), [Temporal.PlainYearMonth](Web-JavaScript-Reference-Global_Objects-Temporal-PlainYearMonth--23d756d1ee.md), or [Temporal.PlainMonthDay](Web-JavaScript-Reference-Global_Objects-Temporal-PlainMonthDay--5da041b42c.md) object if the `DateTimeFormat` object was configured to print at least one relevant part of the date.
    > [!NOTE]
    > A [Temporal.ZonedDateTime](Web-JavaScript-Reference-Global_Objects-Temporal-ZonedDateTime--d4f5d3050d.md) object will always throw a `TypeError`; use [Temporal.ZonedDateTime.prototype.toLocaleString()](Web-JavaScript-Reference-Global_Objects-Temporal-ZonedDateTime-to--94a0082cf9.md) or convert it to a [Temporal.PlainDateTime](Web-JavaScript-Reference-Global_Objects-Temporal-PlainDateTime--6561d8d7ee.md) object instead.
- `endDate`
  - : The end of the date range. Must have the same type as `startDate`.

### Return value

A string representing the given date range formatted according to the locale and formatting options of this [Intl.DateTimeFormat](Web-JavaScript-Reference-Global_Objects-Intl-DateTimeFormat--5e159bf561.md) object. If the start and end dates are equivalent at the precision of the output, the output will only contain a single date.

## Examples

### Basic formatRange usage

This method receives two [Date](Web-JavaScript-Reference-Global_Objects-Date--efe0dc9010.md)s and formats the date range in the most
concise way based on the `locale` and `options` provided when
instantiating [Intl.DateTimeFormat](Web-JavaScript-Reference-Global_Objects-Intl-DateTimeFormat--5e159bf561.md).

```js
const date1 = new Date(Date.UTC(1906, 0, 10, 10, 0, 0)); // Wed, 10 Jan 1906 10:00:00 GMT
const date2 = new Date(Date.UTC(1906, 0, 10, 11, 0, 0)); // Wed, 10 Jan 1906 11:00:00 GMT
const date3 = new Date(Date.UTC(1906, 0, 20, 10, 0, 0)); // Sat, 20 Jan 1906 10:00:00 GMT

const fmt1 = new Intl.DateTimeFormat("en", {
  year: "2-digit",
  month: "numeric",
  day: "numeric",
  hour: "numeric",
  minute: "numeric",
});
console.log(fmt1.format(date1)); // '1/10/06, 10:00 AM'
console.log(fmt1.formatRange(date1, date2)); // '1/10/06, 10:00 – 11:00 AM'
console.log(fmt1.formatRange(date1, date3)); // '1/10/06, 10:00 AM – 1/20/07, 10:00 AM'

const fmt2 = new Intl.DateTimeFormat("en", {
  year: "numeric",
  month: "short",
  day: "numeric",
});
console.log(fmt2.format(date1)); // 'Jan 10, 1906'
console.log(fmt2.formatRange(date1, date2)); // 'Jan 10, 1906'
console.log(fmt2.formatRange(date1, date3)); // 'Jan 10 – 20, 1906'
```

## Specifications

[Specification links — open upstream](https://developer.mozilla.org/en-US/docs/Web/JavaScript/Reference/Global_Objects/Intl/DateTimeFormat/formatRange)

## Browser compatibility

[Browser compatibility table — open upstream](https://developer.mozilla.org/en-US/docs/Web/JavaScript/Reference/Global_Objects/Intl/DateTimeFormat/formatRange)

## See also

- [Intl.DateTimeFormat](Web-JavaScript-Reference-Global_Objects-Intl-DateTimeFormat--5e159bf561.md)
