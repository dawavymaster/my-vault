---
title: MDN — Temporal.ZonedDateTime.prototype.since()
date: '2026-10-24'
tags:
- research
- studio-knowledge
- mdn
type: imported-reference
source_url: https://developer.mozilla.org/en-US/docs/Web/JavaScript/Reference/Global_Objects/Temporal/ZonedDateTime/since
source_revision: c6a89971a820ca6b76479a7ffc1b32c09aae2415
source_sha256: 17b962687b507dc096a42c91981d6c64fd5fc32c936cb21e51ecb67825031f4b
review_status: automatically-converted; not individually manually studied
implementation_status: examples not executed
license: CC-BY-SA-2.5 prose; code terms depend on original date
platform: Web APIs and studio tooling; not Roblox APIs
source_prose_words: 395
---

# MDN — Temporal.ZonedDateTime.prototype.since()

Related: [Topic index](INDEX.md) · [Scope and conversion guide](../READ%20ME.md) · [RangeError](Web-JavaScript-Reference-Global_Objects-RangeError--e552f82174.md) · [Temporal.Duration](Web-JavaScript-Reference-Global_Objects-Temporal-Duration--95e3caaa8f.md) · [Temporal.Duration.prototype.round()](Web-JavaScript-Reference-Global_Objects-Temporal-Duration-round--f442df937d.md) · [Temporal.Instant.prototype.since()](Web-JavaScript-Reference-Global_Objects-Temporal-Instant-since--e6936fb0ff.md) · [Temporal.PlainDate.prototype.since()](Web-JavaScript-Reference-Global_Objects-Temporal-PlainDate-since--154d034639.md) · [Temporal.PlainDateTime.prototype.since()](Web-JavaScript-Reference-Global_Objects-Temporal-PlainDateTime-si--8481a76e5a.md)

> **Evidence:** licensed primary reference, automatically converted from a pinned source. Not a manual study or a tested SMASH implementation. Web-specific syntax must not be pasted into Luau.

## Attribution and scope

Original authors: **MDN contributors**. [Canonical page](https://developer.mozilla.org/en-US/docs/Web/JavaScript/Reference/Global_Objects/Temporal/ZonedDateTime/since) · [Pinned source](https://github.com/mdn/content/blob/c6a89971a820ca6b76479a7ffc1b32c09aae2415/files/en-us/web/javascript/reference/global_objects/temporal/zoneddatetime/since/index.md) · [Contributor history](https://github.com/mdn/content/commits/c6a89971a820ca6b76479a7ffc1b32c09aae2415/files/en-us/web/javascript/reference/global_objects/temporal/zoneddatetime/since/index.md).

Prose and this converted prose derivative: [CC BY-SA 2.5](https://creativecommons.org/licenses/by-sa/2.5/). Code examples have date-dependent CC0 or MIT terms; [complete upstream license](../Records/MDN-LICENSE.txt). Changes: local navigation, provenance metadata, template fallbacks and linked rather than copied media. Dynamic compatibility tables and executable samples are not bundled.

- page-type: `javascript-instance-method`
- browser-compat: `javascript.builtins.Temporal.ZonedDateTime.since`

## Reference text

The **`since()`** method of [Temporal.ZonedDateTime](Web-JavaScript-Reference-Global_Objects-Temporal-ZonedDateTime--d4f5d3050d.md) instances returns a new [Temporal.Duration](Web-JavaScript-Reference-Global_Objects-Temporal-Duration--95e3caaa8f.md) object representing the duration from another date-time (in a form convertible by [Temporal.ZonedDateTime.from()](Web-JavaScript-Reference-Global_Objects-Temporal-ZonedDateTime-fr--95242fc1a2.md)) to this date-time. The duration is positive if the other date-time is before this date-time, and negative if after.

This method does `this - other`. To do `other - this`, use the [until()](Web-JavaScript-Reference-Global_Objects-Temporal-ZonedDateTime-un--accd06d104.md) method.

## Syntax

```js-nolint
since(other)
since(other, options)
```

### Parameters

- `other`
  - : A string, an object, or a [Temporal.ZonedDateTime](Web-JavaScript-Reference-Global_Objects-Temporal-ZonedDateTime--d4f5d3050d.md) instance representing a date-time to subtract from this date-time. It is converted to a `Temporal.ZonedDateTime` object using the same algorithm as [Temporal.ZonedDateTime.from()](Web-JavaScript-Reference-Global_Objects-Temporal-ZonedDateTime-fr--95242fc1a2.md). It must have the same calendar as `this`.
- `options` *[optional]*
  - : An object containing the options for [Temporal.Duration.prototype.round()](Web-JavaScript-Reference-Global_Objects-Temporal-Duration-round--f442df937d.md), which includes `largestUnit`, `roundingIncrement`, `roundingMode`, and `smallestUnit`. `largestUnit` and `smallestUnit` accept all possible units. For `largestUnit`, the default value `"auto"` means `"hours"` or `smallestUnit`, whichever is greater. For `smallestUnit`, the default value is `"nanoseconds"`. The current date is used as the `relativeTo` option. Note that using [units larger than `"hours"`](Web-JavaScript-Reference-Global_Objects-Temporal-Duration--95e3caaa8f.md) may make the duration not portable to other calendars, dates, or time zones.

### Return value

A new [Temporal.Duration](Web-JavaScript-Reference-Global_Objects-Temporal-Duration--95e3caaa8f.md) object representing the duration _since_ `other` to this date-time. The duration is positive if `other` is before this date-time, and negative if after.

### Exceptions

- [RangeError](Web-JavaScript-Reference-Global_Objects-RangeError--e552f82174.md)
  - : Thrown in one of the following cases:
    - `other` has a different calendar than `this`.
    - Any of the options is invalid.
    - `other` has a different time zone than `this`, and `largestUnit` is `"days"` or above.

## Description

The duration returned is a "hybrid" duration. This means that the duration's date portion represents full calendar days like [Temporal.PlainDateTime.prototype.since()](Web-JavaScript-Reference-Global_Objects-Temporal-PlainDateTime-si--8481a76e5a.md) would return, while its time portion represents real-world elapsed time like [Temporal.Instant.prototype.since()](Web-JavaScript-Reference-Global_Objects-Temporal-Instant-since--e6936fb0ff.md) would return. This "hybrid duration" approach automatically adjusts for DST and matches widely-adopted industry standards like [RFC 5545 (iCalendar)](https://datatracker.ietf.org/doc/html/rfc5545). See below for examples.

## Examples

### Offset transitions

When transitions happen, a day may not have exactly 24 hours.

```js
const start = Temporal.ZonedDateTime.from(
  "2024-11-03T01:00:00-04:00[America/New_York]",
);
const end = Temporal.ZonedDateTime.from(
  "2024-11-04T01:00:00-05:00[America/New_York]",
);
console.log(end.since(start).toString()); // PT25H
console.log(end.since(start, { largestUnit: "days" }).toString()); // PT1D

const start2 = Temporal.ZonedDateTime.from(
  "2024-03-10T01:00:00-05:00[America/New_York]",
);
const end2 = Temporal.ZonedDateTime.from(
  "2024-03-11T01:00:00-04:00[America/New_York]",
);
console.log(end2.since(start2).toString()); // PT23H
console.log(end2.since(start2, { largestUnit: "days" }).toString()); // PT1D
```

For this reason, the returned duration is purely time-based with no date portion by default, so that it stays unambiguous.

### Different time zones

The time portion of the returned duration is purely based on instants and is not affected by time zones. However, if you want to include any date units like `day`, then the start and end must be in the same time zone.

```js
const start = Temporal.ZonedDateTime.from(
  "2024-11-03T01:00:00-04:00[America/New_York]",
);
// Peru does not use DST so its offset remains -05:00 year-round
const end = Temporal.ZonedDateTime.from(
  "2024-11-04T01:00:00-05:00[America/Lima]",
);

end.since(start); // PT25H
end.since(start, { largestUnit: "days" }); // RangeError: time zones "America/Lima" and "America/New_York" aren't compatible

end.withTimeZone("America/New_York").since(start, { largestUnit: "days" }); // P1D
end.since(start.withTimeZone("America/Lima"), { largestUnit: "days" }); // P1D1H
```

For more examples about how to use `since()`, especially with rounding, see [Temporal.PlainDate.prototype.since()](Web-JavaScript-Reference-Global_Objects-Temporal-PlainDate-since--154d034639.md) and [Temporal.PlainTime.prototype.since()](Web-JavaScript-Reference-Global_Objects-Temporal-PlainTime-since--cc40a473da.md).

## Specifications

[Specification links — open upstream](https://developer.mozilla.org/en-US/docs/Web/JavaScript/Reference/Global_Objects/Temporal/ZonedDateTime/since)

## Browser compatibility

[Browser compatibility table — open upstream](https://developer.mozilla.org/en-US/docs/Web/JavaScript/Reference/Global_Objects/Temporal/ZonedDateTime/since)

## See also

- [Temporal.ZonedDateTime](Web-JavaScript-Reference-Global_Objects-Temporal-ZonedDateTime--d4f5d3050d.md)
- [Temporal.Duration](Web-JavaScript-Reference-Global_Objects-Temporal-Duration--95e3caaa8f.md)
- [Temporal.ZonedDateTime.prototype.add()](Web-JavaScript-Reference-Global_Objects-Temporal-ZonedDateTime-ad--3ce9a7851d.md)
- [Temporal.ZonedDateTime.prototype.subtract()](Web-JavaScript-Reference-Global_Objects-Temporal-ZonedDateTime-su--797fdbf66f.md)
- [Temporal.ZonedDateTime.prototype.until()](Web-JavaScript-Reference-Global_Objects-Temporal-ZonedDateTime-un--accd06d104.md)
