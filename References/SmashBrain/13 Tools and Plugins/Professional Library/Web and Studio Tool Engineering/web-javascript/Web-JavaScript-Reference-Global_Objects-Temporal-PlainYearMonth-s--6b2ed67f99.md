---
title: MDN — Temporal.PlainYearMonth.prototype.subtract()
date: '2026-10-24'
tags:
- research
- studio-knowledge
- mdn
type: imported-reference
source_url: https://developer.mozilla.org/en-US/docs/Web/JavaScript/Reference/Global_Objects/Temporal/PlainYearMonth/subtract
source_revision: c6a89971a820ca6b76479a7ffc1b32c09aae2415
source_sha256: 6d93f0e4d2e0aaf72afaa75b1bd4412572bf9d17a9b074269010ee29b57f64e2
review_status: automatically-converted; not individually manually studied
implementation_status: examples not executed
license: CC-BY-SA-2.5 prose; code terms depend on original date
platform: Web APIs and studio tooling; not Roblox APIs
source_prose_words: 262
---

# MDN — Temporal.PlainYearMonth.prototype.subtract()

Related: [Topic index](INDEX.md) · [Scope and conversion guide](../READ%20ME.md) · [RangeError](Web-JavaScript-Reference-Global_Objects-RangeError--e552f82174.md) · [Temporal](Web-JavaScript-Reference-Global_Objects-Temporal--e81a5185fd.md) · [Temporal.Duration](Web-JavaScript-Reference-Global_Objects-Temporal-Duration--95e3caaa8f.md) · [Temporal.Duration.from()](Web-JavaScript-Reference-Global_Objects-Temporal-Duration-from--cf48c60738.md) · [Temporal.PlainDate](Web-JavaScript-Reference-Global_Objects-Temporal-PlainDate--1f5897ab8a.md) · [Temporal.PlainYearMonth](Web-JavaScript-Reference-Global_Objects-Temporal-PlainYearMonth--23d756d1ee.md)

> **Evidence:** licensed primary reference, automatically converted from a pinned source. Not a manual study or a tested SMASH implementation. Web-specific syntax must not be pasted into Luau.

## Attribution and scope

Original authors: **MDN contributors**. [Canonical page](https://developer.mozilla.org/en-US/docs/Web/JavaScript/Reference/Global_Objects/Temporal/PlainYearMonth/subtract) · [Pinned source](https://github.com/mdn/content/blob/c6a89971a820ca6b76479a7ffc1b32c09aae2415/files/en-us/web/javascript/reference/global_objects/temporal/plainyearmonth/subtract/index.md) · [Contributor history](https://github.com/mdn/content/commits/c6a89971a820ca6b76479a7ffc1b32c09aae2415/files/en-us/web/javascript/reference/global_objects/temporal/plainyearmonth/subtract/index.md).

Prose and this converted prose derivative: [CC BY-SA 2.5](https://creativecommons.org/licenses/by-sa/2.5/). Code examples have date-dependent CC0 or MIT terms; [complete upstream license](../Records/MDN-LICENSE.txt). Changes: local navigation, provenance metadata, template fallbacks and linked rather than copied media. Dynamic compatibility tables and executable samples are not bundled.

- page-type: `javascript-instance-method`
- browser-compat: `javascript.builtins.Temporal.PlainYearMonth.subtract`

## Reference text

The **`subtract()`** method of [Temporal.PlainYearMonth](Web-JavaScript-Reference-Global_Objects-Temporal-PlainYearMonth--23d756d1ee.md) instances returns a new `Temporal.PlainYearMonth` object representing this year-month moved backward by a given duration (in a form convertible by [Temporal.Duration.from()](Web-JavaScript-Reference-Global_Objects-Temporal-Duration-from--cf48c60738.md)).

If you want to subtract two year-months and get a duration, use [since()](Web-JavaScript-Reference-Global_Objects-Temporal-PlainYearMonth-s--fcfaca8f4a.md) or [until()](Web-JavaScript-Reference-Global_Objects-Temporal-PlainYearMonth-u--fc4382cf5b.md) instead.

## Syntax

```js-nolint
subtract(duration)
subtract(duration, options)
```

### Parameters

- `duration`
  - : A string, an object, or a [Temporal.Duration](Web-JavaScript-Reference-Global_Objects-Temporal-Duration--95e3caaa8f.md) instance representing a duration to subtract from this year-month. It is converted to a `Temporal.Duration` object using the same algorithm as [Temporal.Duration.from()](Web-JavaScript-Reference-Global_Objects-Temporal-Duration-from--cf48c60738.md).
- `options` *[optional]*
  - : An object containing the following property:
    - `overflow` *[optional]*
      - : A string specifying the behavior when a date component is out of range. Possible values are:
        - `"constrain"` (default)
          - : The date component is [clamped](Web-JavaScript-Reference-Global_Objects-Temporal-PlainDate--1f5897ab8a.md) to the valid range.
        - `"reject"`
          - : A [RangeError](Web-JavaScript-Reference-Global_Objects-RangeError--e552f82174.md) is thrown if the date component is out of range.

### Return value

A new `Temporal.PlainYearMonth` object representing the year-month specified by the original `PlainYearMonth`, minus the duration.

### Exceptions

- [RangeError](Web-JavaScript-Reference-Global_Objects-RangeError--e552f82174.md)
  - : Thrown if the result is not in the [representable range](Web-JavaScript-Reference-Global_Objects-Temporal--e81a5185fd.md), which is ±(10<sup>8</sup> + 1) days, or about ±273,972.6 years, from the Unix epoch.

## Description

Subtracting a duration is equivalent to [adding](Web-JavaScript-Reference-Global_Objects-Temporal-PlainYearMonth-a--f04eeede1d.md) its [negation](https://developer.mozilla.org/en-US/docs/Web/JavaScript/Reference/Global_Objects/Temporal/Duration/negated), so all the same considerations apply. Subtracting a positive duration starts from the end of the year-month and moves backward, so any increment smaller than the month's length is ignored.

## Examples

### Subtracting a duration

```js
const start = Temporal.PlainYearMonth.from("2022-01");
const end = start.subtract({ years: 1, months: 2, weeks: 3, days: 4 });
console.log(end.toString()); // 2020-11
```

For more examples, see [add()](Web-JavaScript-Reference-Global_Objects-Temporal-PlainYearMonth-a--f04eeede1d.md).

## Specifications

[Specification links — open upstream](https://developer.mozilla.org/en-US/docs/Web/JavaScript/Reference/Global_Objects/Temporal/PlainYearMonth/subtract)

## Browser compatibility

[Browser compatibility table — open upstream](https://developer.mozilla.org/en-US/docs/Web/JavaScript/Reference/Global_Objects/Temporal/PlainYearMonth/subtract)

## See also

- [Temporal.PlainYearMonth](Web-JavaScript-Reference-Global_Objects-Temporal-PlainYearMonth--23d756d1ee.md)
- [Temporal.Duration](Web-JavaScript-Reference-Global_Objects-Temporal-Duration--95e3caaa8f.md)
- [Temporal.PlainYearMonth.prototype.add()](Web-JavaScript-Reference-Global_Objects-Temporal-PlainYearMonth-a--f04eeede1d.md)
- [Temporal.PlainYearMonth.prototype.since()](Web-JavaScript-Reference-Global_Objects-Temporal-PlainYearMonth-s--fcfaca8f4a.md)
- [Temporal.PlainYearMonth.prototype.until()](Web-JavaScript-Reference-Global_Objects-Temporal-PlainYearMonth-u--fc4382cf5b.md)
