---
title: MDN — Intl.DateTimeFormat.prototype.formatRangeToParts()
date: '2026-10-24'
tags:
- research
- studio-knowledge
- mdn
type: imported-reference
source_url: https://developer.mozilla.org/en-US/docs/Web/JavaScript/Reference/Global_Objects/Intl/DateTimeFormat/formatRangeToParts
source_revision: c6a89971a820ca6b76479a7ffc1b32c09aae2415
source_sha256: d7ad46e636f1f90dc663aded158b61d96ce3ca2f32d0e1f59f172607b91549ce
review_status: automatically-converted; not individually manually studied
implementation_status: examples not executed
license: CC-BY-SA-2.5 prose; code terms depend on original date
platform: Web APIs and studio tooling; not Roblox APIs
source_prose_words: 310
---

# MDN — Intl.DateTimeFormat.prototype.formatRangeToParts()

Related: [Topic index](INDEX.md) · [Scope and conversion guide](../READ%20ME.md) · [Array](Web-JavaScript-Reference-Global_Objects-Array--7d63b9ddc6.md) · [Date](Web-JavaScript-Reference-Global_Objects-Date--efe0dc9010.md) · [Intl.DateTimeFormat](Web-JavaScript-Reference-Global_Objects-Intl-DateTimeFormat--5e159bf561.md) · [Intl.DateTimeFormat.prototype.formatRange()](Web-JavaScript-Reference-Global_Objects-Intl-DateTimeFormat-forma--bbaa92b0bf.md) · [Intl.DateTimeFormat.prototype.formatToParts()](Web-JavaScript-Reference-Global_Objects-Intl-DateTimeFormat-forma--cfab831d2d.md) · [Temporal.PlainDate](Web-JavaScript-Reference-Global_Objects-Temporal-PlainDate--1f5897ab8a.md)

> **Evidence:** licensed primary reference, automatically converted from a pinned source. Not a manual study or a tested SMASH implementation. Web-specific syntax must not be pasted into Luau.

## Attribution and scope

Original authors: **MDN contributors**. [Canonical page](https://developer.mozilla.org/en-US/docs/Web/JavaScript/Reference/Global_Objects/Intl/DateTimeFormat/formatRangeToParts) · [Pinned source](https://github.com/mdn/content/blob/c6a89971a820ca6b76479a7ffc1b32c09aae2415/files/en-us/web/javascript/reference/global_objects/intl/datetimeformat/formatrangetoparts/index.md) · [Contributor history](https://github.com/mdn/content/commits/c6a89971a820ca6b76479a7ffc1b32c09aae2415/files/en-us/web/javascript/reference/global_objects/intl/datetimeformat/formatrangetoparts/index.md).

Prose and this converted prose derivative: [CC BY-SA 2.5](https://creativecommons.org/licenses/by-sa/2.5/). Code examples have date-dependent CC0 or MIT terms; [complete upstream license](../Records/MDN-LICENSE.txt). Changes: local navigation, provenance metadata, template fallbacks and linked rather than copied media. Dynamic compatibility tables and executable samples are not bundled.

- page-type: `javascript-instance-method`
- browser-compat: `javascript.builtins.Intl.DateTimeFormat.formatRangeToParts`

## Reference text

The **`formatRangeToParts()`** method of [Intl.DateTimeFormat](Web-JavaScript-Reference-Global_Objects-Intl-DateTimeFormat--5e159bf561.md) instances returns an array of objects representing each part of the formatted string that would be returned by [formatRange()](Web-JavaScript-Reference-Global_Objects-Intl-DateTimeFormat-forma--bbaa92b0bf.md). It is useful for building custom strings from the locale-specific tokens.

[MDN InteractiveExample — JavaScript Demo: Intl.DateTimeFormat.prototype.formatRangeToParts()](https://developer.mozilla.org/en-US/docs/Web/JavaScript/Reference/Global_Objects/Intl/DateTimeFormat/formatRangeToParts)

```js interactive-example
const startDate = new Date(Date.UTC(2007, 0, 10, 10, 0, 0)); // > 'Wed, 10 Jan 2007 10:00:00 GMT'
const endDate = new Date(Date.UTC(2007, 0, 10, 11, 0, 0)); // > 'Wed, 10 Jan 2007 11:00:00 GMT'

const dateTimeFormat = new Intl.DateTimeFormat("en", {
  hour: "numeric",
  minute: "numeric",
});

const parts = dateTimeFormat.formatRangeToParts(startDate, endDate);
for (const part of parts) {
  console.log(part);
}
// Expected output (in GMT timezone):
// Object { type: "hour", value: "2", source: "startRange" }
// Object { type: "literal", value: ":", source: "startRange" }
// Object { type: "minute", value: "00", source: "startRange" }
// Object { type: "literal", value: " – ", source: "shared" }
// Object { type: "hour", value: "3", source: "endRange" }
// Object { type: "literal", value: ":", source: "endRange" }
// Object { type: "minute", value: "00", source: "endRange" }
// Object { type: "literal", value: " ", source: "shared" }
// Object { type: "dayPeriod", value: "AM", source: "shared" }
```

## Syntax

```js-nolint
formatRangeToParts(startDate, endDate)
```

### Parameters

- `startDate`
  - : The start of the date range. Can be a [Date](Web-JavaScript-Reference-Global_Objects-Date--efe0dc9010.md) or [Temporal.PlainDateTime](Web-JavaScript-Reference-Global_Objects-Temporal-PlainDateTime--6561d8d7ee.md) object. Additionally can be a [Temporal.PlainTime](Web-JavaScript-Reference-Global_Objects-Temporal-PlainTime--0ec99845fd.md), [Temporal.PlainDate](Web-JavaScript-Reference-Global_Objects-Temporal-PlainDate--1f5897ab8a.md), [Temporal.PlainYearMonth](Web-JavaScript-Reference-Global_Objects-Temporal-PlainYearMonth--23d756d1ee.md), or [Temporal.PlainMonthDay](Web-JavaScript-Reference-Global_Objects-Temporal-PlainMonthDay--5da041b42c.md) object if the `DateTimeFormat` object was configured to print at least one relevant part of the date.
    > [!NOTE]
    > A [Temporal.ZonedDateTime](Web-JavaScript-Reference-Global_Objects-Temporal-ZonedDateTime--d4f5d3050d.md) object will always throw a `TypeError`; use [Temporal.ZonedDateTime.prototype.toLocaleString()](Web-JavaScript-Reference-Global_Objects-Temporal-ZonedDateTime-to--94a0082cf9.md) or convert it to a [Temporal.PlainDateTime](Web-JavaScript-Reference-Global_Objects-Temporal-PlainDateTime--6561d8d7ee.md) object instead.
- `endDate`
  - : The end of the date range. Must have the same type as `startDate`.

### Return value

An [Array](Web-JavaScript-Reference-Global_Objects-Array--7d63b9ddc6.md) of objects containing the formatted date range in parts. Each object has three properties, `type`, `value`, and `source`, each containing a string. The string concatenation of `value`, in the order provided, will result in the same string as [formatRange()](Web-JavaScript-Reference-Global_Objects-Intl-DateTimeFormat-forma--bbaa92b0bf.md). The `type` may have the same values as [formatToParts()](Web-JavaScript-Reference-Global_Objects-Intl-DateTimeFormat-forma--cfab831d2d.md). The `source` can be one of the following:

- `startRange`
  - : The token is a part of the start date.
- `endRange`
  - : The token is a part of the end date.
- `shared`
  - : The token is shared between the start and end; for example, if the start and end dates share the same day period, that token may get reused. All literals that are part of the range pattern itself, such as the `" – "` separator, are also marked as `shared`.

If the start and end dates are equivalent at the precision of the output, then the output has the same list of tokens as calling [formatToParts()](Web-JavaScript-Reference-Global_Objects-Intl-DateTimeFormat-forma--cfab831d2d.md) on the start date, with all tokens marked as `source: "shared"`.

## Examples

### Using formatRangeToParts()

The `formatRange()` method outputs localized, opaque strings that cannot be manipulated directly:

```js
const date1 = new Date(Date.UTC(1906, 0, 10, 10, 0, 0)); // Wed, 10 Jan 1906 10:00:00 GMT
const date2 = new Date(Date.UTC(1906, 0, 10, 11, 0, 0)); // Wed, 10 Jan 1906 11:00:00 GMT

const fmt = new Intl.DateTimeFormat("en", {
  hour: "numeric",
  minute: "numeric",
});

console.log(fmt.formatRange(date1, date2)); // '10:00 – 11:00 AM'
```

However, in many user interfaces you may want to customize the formatting of this string, or interleave it with other texts. The `formatRangeToParts()` method produces the same information in parts:

```js
console.log(fmt.formatRangeToParts(date1, date2));

// return value:
[
  { type: "hour", value: "10", source: "startRange" },
  { type: "literal", value: ":", source: "startRange" },
  { type: "minute", value: "00", source: "startRange" },
  { type: "literal", value: " – ", source: "shared" },
  { type: "hour", value: "11", source: "endRange" },
  { type: "literal", value: ":", source: "endRange" },
  { type: "minute", value: "00", source: "endRange" },
  { type: "literal", value: " ", source: "shared" },
  { type: "dayPeriod", value: "AM", source: "shared" },
];
```

## Specifications

[Specification links — open upstream](https://developer.mozilla.org/en-US/docs/Web/JavaScript/Reference/Global_Objects/Intl/DateTimeFormat/formatRangeToParts)

## Browser compatibility

[Browser compatibility table — open upstream](https://developer.mozilla.org/en-US/docs/Web/JavaScript/Reference/Global_Objects/Intl/DateTimeFormat/formatRangeToParts)

## See also

- [Intl.DateTimeFormat](Web-JavaScript-Reference-Global_Objects-Intl-DateTimeFormat--5e159bf561.md)
- [Intl.DateTimeFormat.prototype.formatRange()](Web-JavaScript-Reference-Global_Objects-Intl-DateTimeFormat-forma--bbaa92b0bf.md)
