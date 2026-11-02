---
title: MDN — Temporal.PlainYearMonth.prototype.since()
date: '2026-10-24'
tags:
- research
- studio-knowledge
- mdn
type: imported-reference
source_url: https://developer.mozilla.org/en-US/docs/Web/JavaScript/Reference/Global_Objects/Temporal/PlainYearMonth/since
source_revision: c6a89971a820ca6b76479a7ffc1b32c09aae2415
source_sha256: 261e3c902847ceb3c9574c26ea36189edd52fba702194ab81a9e071e558c0d19
review_status: automatically-converted; not individually manually studied
implementation_status: examples not executed
license: CC-BY-SA-2.5 prose; code terms depend on original date
platform: Web APIs and studio tooling; not Roblox APIs
source_prose_words: 265
---

# MDN — Temporal.PlainYearMonth.prototype.since()

Related: [Topic index](INDEX.md) · [Scope and conversion guide](../READ%20ME.md) · [RangeError](Web-JavaScript-Reference-Global_Objects-RangeError--e552f82174.md) · [Temporal.Duration](Web-JavaScript-Reference-Global_Objects-Temporal-Duration--95e3caaa8f.md) · [Temporal.Duration.prototype.round()](Web-JavaScript-Reference-Global_Objects-Temporal-Duration-round--f442df937d.md) · [Temporal.PlainDate](Web-JavaScript-Reference-Global_Objects-Temporal-PlainDate--1f5897ab8a.md) · [Temporal.PlainYearMonth](Web-JavaScript-Reference-Global_Objects-Temporal-PlainYearMonth--23d756d1ee.md) · [Temporal.PlainYearMonth.prototype.add()](Web-JavaScript-Reference-Global_Objects-Temporal-PlainYearMonth-a--f04eeede1d.md)

> **Evidence:** licensed primary reference, automatically converted from a pinned source. Not a manual study or a tested SMASH implementation. Web-specific syntax must not be pasted into Luau.

## Attribution and scope

Original authors: **MDN contributors**. [Canonical page](https://developer.mozilla.org/en-US/docs/Web/JavaScript/Reference/Global_Objects/Temporal/PlainYearMonth/since) · [Pinned source](https://github.com/mdn/content/blob/c6a89971a820ca6b76479a7ffc1b32c09aae2415/files/en-us/web/javascript/reference/global_objects/temporal/plainyearmonth/since/index.md) · [Contributor history](https://github.com/mdn/content/commits/c6a89971a820ca6b76479a7ffc1b32c09aae2415/files/en-us/web/javascript/reference/global_objects/temporal/plainyearmonth/since/index.md).

Prose and this converted prose derivative: [CC BY-SA 2.5](https://creativecommons.org/licenses/by-sa/2.5/). Code examples have date-dependent CC0 or MIT terms; [complete upstream license](../Records/MDN-LICENSE.txt). Changes: local navigation, provenance metadata, template fallbacks and linked rather than copied media. Dynamic compatibility tables and executable samples are not bundled.

- page-type: `javascript-instance-method`
- browser-compat: `javascript.builtins.Temporal.PlainYearMonth.since`

## Reference text

The **`since()`** method of [Temporal.PlainYearMonth](Web-JavaScript-Reference-Global_Objects-Temporal-PlainYearMonth--23d756d1ee.md) instances returns a new [Temporal.Duration](Web-JavaScript-Reference-Global_Objects-Temporal-Duration--95e3caaa8f.md) object representing the duration from another year-month (in a form convertible by [Temporal.PlainYearMonth.from()](Web-JavaScript-Reference-Global_Objects-Temporal-PlainYearMonth-f--0ca2d75849.md)) to this year-month. The duration is positive if the other month is before this month, and negative if after.

This method does `this - other`. To do `other - this`, use the [until()](Web-JavaScript-Reference-Global_Objects-Temporal-PlainYearMonth-u--fc4382cf5b.md) method.

## Syntax

```js-nolint
since(other)
since(other, options)
```

### Parameters

- `other`
  - : A string, an object, or a [Temporal.PlainYearMonth](Web-JavaScript-Reference-Global_Objects-Temporal-PlainYearMonth--23d756d1ee.md) instance representing a year-month to subtract from this year-month. It is converted to a `Temporal.PlainYearMonth` object using the same algorithm as [Temporal.PlainYearMonth.from()](Web-JavaScript-Reference-Global_Objects-Temporal-PlainYearMonth-f--0ca2d75849.md). It must have the same calendar as `this`.
- `options` *[optional]*
  - : An object containing the options for [Temporal.Duration.prototype.round()](Web-JavaScript-Reference-Global_Objects-Temporal-Duration-round--f442df937d.md), which includes `largestUnit`, `roundingIncrement`, `roundingMode`, and `smallestUnit`. `largestUnit` and `smallestUnit` only accept the units: `"years"`, `"months"`, or their singular forms. For `largestUnit`, the default value `"auto"` means `"years"`. For `smallestUnit`, the default value is `"months"`. The current date is used as the `relativeTo` option.

### Return value

A new [Temporal.Duration](Web-JavaScript-Reference-Global_Objects-Temporal-Duration--95e3caaa8f.md) object representing the duration _since_ `other` to this year-month. The duration is positive if `other` is before this year-month, and negative if after.

### Exceptions

- [RangeError](Web-JavaScript-Reference-Global_Objects-RangeError--e552f82174.md)
  - : Thrown in one of the following cases:
    - `other` has a different calendar than `this`.
    - Any of the options is invalid.

## Examples

### Using since()

```js
const lastUpdated = Temporal.PlainYearMonth.from("2022-01");
const now = Temporal.Now.plainDateISO().toPlainYearMonth();
const duration = now.since(lastUpdated);
console.log(`Last updated ${duration.toLocaleString("en-US")} ago`);
// Expected output: "Last updated [number] years, [number] months ago"

const duration2 = now.since(lastUpdated, { largestUnit: "months" });
console.log(`Last updated ${duration2.toLocaleString("en-US")} ago`);
// Expected output: "Last updated [number] months ago"

const duration3 = now.since(lastUpdated, { smallestUnit: "years" });
console.log(`Last updated ${duration3.toLocaleString("en-US")} ago`);
// Expected output: "Last updated [number] years ago"
```

### Rounding the result

By default the fractional part of the `smallestUnit` is truncated. You can round it up using the `roundingIncrement` and `roundingMode` options.

```js
const ym1 = Temporal.PlainYearMonth.from("2022-01");
const ym2 = Temporal.PlainYearMonth.from("2022-11");
const duration = ym2.since(ym1, {
  smallestUnit: "years",
  roundingMode: "ceil",
});
console.log(duration.toString()); // "P1Y"
```

### Getting the result in days

By default, the resulting duration never contains days, because `PlainYearMonth` does not offer day-level precision. You can get the result in days by converting it to a [Temporal.PlainDate](Web-JavaScript-Reference-Global_Objects-Temporal-PlainDate--1f5897ab8a.md) first with an unambiguous day.

```js
const ym1 = Temporal.PlainYearMonth.from("2022-01");
const ym2 = Temporal.PlainYearMonth.from("2022-11");
const duration = ym2.toPlainDate({ day: 1 }).since(ym1.toPlainDate({ day: 1 }));
console.log(duration.toString()); // "P304D"
```

## Specifications

[Specification links — open upstream](https://developer.mozilla.org/en-US/docs/Web/JavaScript/Reference/Global_Objects/Temporal/PlainYearMonth/since)

## Browser compatibility

[Browser compatibility table — open upstream](https://developer.mozilla.org/en-US/docs/Web/JavaScript/Reference/Global_Objects/Temporal/PlainYearMonth/since)

## See also

- [Temporal.PlainYearMonth](Web-JavaScript-Reference-Global_Objects-Temporal-PlainYearMonth--23d756d1ee.md)
- [Temporal.Duration](Web-JavaScript-Reference-Global_Objects-Temporal-Duration--95e3caaa8f.md)
- [Temporal.PlainYearMonth.prototype.add()](Web-JavaScript-Reference-Global_Objects-Temporal-PlainYearMonth-a--f04eeede1d.md)
- [Temporal.PlainYearMonth.prototype.subtract()](Web-JavaScript-Reference-Global_Objects-Temporal-PlainYearMonth-s--6b2ed67f99.md)
- [Temporal.PlainYearMonth.prototype.until()](Web-JavaScript-Reference-Global_Objects-Temporal-PlainYearMonth-u--fc4382cf5b.md)
