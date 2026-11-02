---
title: MDN — Temporal.PlainYearMonth.prototype.until()
date: '2026-10-24'
tags:
- research
- studio-knowledge
- mdn
type: imported-reference
source_url: https://developer.mozilla.org/en-US/docs/Web/JavaScript/Reference/Global_Objects/Temporal/PlainYearMonth/until
source_revision: c6a89971a820ca6b76479a7ffc1b32c09aae2415
source_sha256: 9118c55fe47961b6554afdded1b2087abb638daf97c2edb1d6b97b4704c20cc8
review_status: automatically-converted; not individually manually studied
implementation_status: examples not executed
license: CC-BY-SA-2.5 prose; code terms depend on original date
platform: Web APIs and studio tooling; not Roblox APIs
source_prose_words: 184
---

# MDN — Temporal.PlainYearMonth.prototype.until()

Related: [Topic index](INDEX.md) · [Scope and conversion guide](../READ%20ME.md) · [RangeError](Web-JavaScript-Reference-Global_Objects-RangeError--e552f82174.md) · [Temporal.Duration](Web-JavaScript-Reference-Global_Objects-Temporal-Duration--95e3caaa8f.md) · [Temporal.PlainYearMonth](Web-JavaScript-Reference-Global_Objects-Temporal-PlainYearMonth--23d756d1ee.md) · [Temporal.PlainYearMonth.prototype.add()](Web-JavaScript-Reference-Global_Objects-Temporal-PlainYearMonth-a--f04eeede1d.md) · [Temporal.PlainYearMonth.from()](Web-JavaScript-Reference-Global_Objects-Temporal-PlainYearMonth-f--0ca2d75849.md) · [Temporal.PlainYearMonth.prototype.since()](Web-JavaScript-Reference-Global_Objects-Temporal-PlainYearMonth-s--fcfaca8f4a.md)

> **Evidence:** licensed primary reference, automatically converted from a pinned source. Not a manual study or a tested SMASH implementation. Web-specific syntax must not be pasted into Luau.

## Attribution and scope

Original authors: **MDN contributors**. [Canonical page](https://developer.mozilla.org/en-US/docs/Web/JavaScript/Reference/Global_Objects/Temporal/PlainYearMonth/until) · [Pinned source](https://github.com/mdn/content/blob/c6a89971a820ca6b76479a7ffc1b32c09aae2415/files/en-us/web/javascript/reference/global_objects/temporal/plainyearmonth/until/index.md) · [Contributor history](https://github.com/mdn/content/commits/c6a89971a820ca6b76479a7ffc1b32c09aae2415/files/en-us/web/javascript/reference/global_objects/temporal/plainyearmonth/until/index.md).

Prose and this converted prose derivative: [CC BY-SA 2.5](https://creativecommons.org/licenses/by-sa/2.5/). Code examples have date-dependent CC0 or MIT terms; [complete upstream license](../Records/MDN-LICENSE.txt). Changes: local navigation, provenance metadata, template fallbacks and linked rather than copied media. Dynamic compatibility tables and executable samples are not bundled.

- page-type: `javascript-instance-method`
- browser-compat: `javascript.builtins.Temporal.PlainYearMonth.until`

## Reference text

The **`until()`** method of [Temporal.PlainYearMonth](Web-JavaScript-Reference-Global_Objects-Temporal-PlainYearMonth--23d756d1ee.md) instances returns a new [Temporal.Duration](Web-JavaScript-Reference-Global_Objects-Temporal-Duration--95e3caaa8f.md) object representing the duration from this year-month to another year-month (in a form convertible by [Temporal.PlainYearMonth.from()](Web-JavaScript-Reference-Global_Objects-Temporal-PlainYearMonth-f--0ca2d75849.md)). The duration is positive if the other month is after this month, and negative if before.

This method does `other - this`. To do `this - other`, use the [since()](Web-JavaScript-Reference-Global_Objects-Temporal-PlainYearMonth-s--fcfaca8f4a.md) method.

## Syntax

```js-nolint
until(other)
until(other, options)
```

### Parameters

- `other`
  - : A string, an object, or a [Temporal.PlainYearMonth](Web-JavaScript-Reference-Global_Objects-Temporal-PlainYearMonth--23d756d1ee.md) instance representing a year-month to subtract this year-month from. It is converted to a `Temporal.PlainYearMonth` object using the same algorithm as [Temporal.PlainYearMonth.from()](Web-JavaScript-Reference-Global_Objects-Temporal-PlainYearMonth-f--0ca2d75849.md). It must have the same calendar as `this`.
- `options` *[optional]*
  - : The same options as [`since()`](Web-JavaScript-Reference-Global_Objects-Temporal-PlainYearMonth-s--fcfaca8f4a.md).

### Return value

A new [Temporal.Duration](Web-JavaScript-Reference-Global_Objects-Temporal-Duration--95e3caaa8f.md) object representing the duration from this year-month _until_ `other`. The duration is positive if `other` is after this year-month, and negative if before.

### Exceptions

- [RangeError](Web-JavaScript-Reference-Global_Objects-RangeError--e552f82174.md)
  - : Thrown in one of the following cases:
    - `other` has a different calendar than `this`.
    - Any of the options is invalid.

## Examples

### Using until()

```js
const launch = Temporal.PlainYearMonth.from("2035-01");
const now = Temporal.Now.plainDateISO().toPlainYearMonth();
const duration = now.until(launch);
console.log(`It will be ${duration.toLocaleString("en-US")} until the launch`);
```

For more examples, see [`since()`](Web-JavaScript-Reference-Global_Objects-Temporal-PlainYearMonth-s--fcfaca8f4a.md).

## Specifications

[Specification links — open upstream](https://developer.mozilla.org/en-US/docs/Web/JavaScript/Reference/Global_Objects/Temporal/PlainYearMonth/until)

## Browser compatibility

[Browser compatibility table — open upstream](https://developer.mozilla.org/en-US/docs/Web/JavaScript/Reference/Global_Objects/Temporal/PlainYearMonth/until)

## See also

- [Temporal.PlainYearMonth](Web-JavaScript-Reference-Global_Objects-Temporal-PlainYearMonth--23d756d1ee.md)
- [Temporal.Duration](Web-JavaScript-Reference-Global_Objects-Temporal-Duration--95e3caaa8f.md)
- [Temporal.PlainYearMonth.prototype.add()](Web-JavaScript-Reference-Global_Objects-Temporal-PlainYearMonth-a--f04eeede1d.md)
- [Temporal.PlainYearMonth.prototype.subtract()](Web-JavaScript-Reference-Global_Objects-Temporal-PlainYearMonth-s--6b2ed67f99.md)
- [Temporal.PlainYearMonth.prototype.since()](Web-JavaScript-Reference-Global_Objects-Temporal-PlainYearMonth-s--fcfaca8f4a.md)
