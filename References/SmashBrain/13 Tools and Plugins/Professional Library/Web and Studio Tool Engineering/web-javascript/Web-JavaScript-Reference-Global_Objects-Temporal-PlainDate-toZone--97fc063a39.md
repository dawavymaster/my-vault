---
title: MDN — Temporal.PlainDate.prototype.toZonedDateTime()
date: '2026-10-24'
tags:
- research
- studio-knowledge
- mdn
type: imported-reference
source_url: https://developer.mozilla.org/en-US/docs/Web/JavaScript/Reference/Global_Objects/Temporal/PlainDate/toZonedDateTime
source_revision: c6a89971a820ca6b76479a7ffc1b32c09aae2415
source_sha256: 8a81b9ca702e5d44d9f37dbfbc452692cb75d07e3b9202f11a864c628ad5fbfd
review_status: automatically-converted; not individually manually studied
implementation_status: examples not executed
license: CC-BY-SA-2.5 prose; code terms depend on original date
platform: Web APIs and studio tooling; not Roblox APIs
source_prose_words: 363
---

# MDN — Temporal.PlainDate.prototype.toZonedDateTime()

Related: [Topic index](INDEX.md) · [Scope and conversion guide](../READ%20ME.md) · [RangeError](Web-JavaScript-Reference-Global_Objects-RangeError--e552f82174.md) · [Temporal.PlainDate](Web-JavaScript-Reference-Global_Objects-Temporal-PlainDate--1f5897ab8a.md) · [Temporal.PlainTime](Web-JavaScript-Reference-Global_Objects-Temporal-PlainTime--0ec99845fd.md) · [Temporal.PlainTime.from()](Web-JavaScript-Reference-Global_Objects-Temporal-PlainTime-from--792bbb77d4.md) · [Temporal.ZonedDateTime](Web-JavaScript-Reference-Global_Objects-Temporal-ZonedDateTime--d4f5d3050d.md) · [Temporal.ZonedDateTime.prototype.timeZoneId](Web-JavaScript-Reference-Global_Objects-Temporal-ZonedDateTime-ti--1e78ec5bb7.md)

> **Evidence:** licensed primary reference, automatically converted from a pinned source. Not a manual study or a tested SMASH implementation. Web-specific syntax must not be pasted into Luau.

## Attribution and scope

Original authors: **MDN contributors**. [Canonical page](https://developer.mozilla.org/en-US/docs/Web/JavaScript/Reference/Global_Objects/Temporal/PlainDate/toZonedDateTime) · [Pinned source](https://github.com/mdn/content/blob/c6a89971a820ca6b76479a7ffc1b32c09aae2415/files/en-us/web/javascript/reference/global_objects/temporal/plaindate/tozoneddatetime/index.md) · [Contributor history](https://github.com/mdn/content/commits/c6a89971a820ca6b76479a7ffc1b32c09aae2415/files/en-us/web/javascript/reference/global_objects/temporal/plaindate/tozoneddatetime/index.md).

Prose and this converted prose derivative: [CC BY-SA 2.5](https://creativecommons.org/licenses/by-sa/2.5/). Code examples have date-dependent CC0 or MIT terms; [complete upstream license](../Records/MDN-LICENSE.txt). Changes: local navigation, provenance metadata, template fallbacks and linked rather than copied media. Dynamic compatibility tables and executable samples are not bundled.

- page-type: `javascript-instance-method`
- browser-compat: `javascript.builtins.Temporal.PlainDate.toZonedDateTime`

## Reference text

The **`toZonedDateTime()`** method of [Temporal.PlainDate](Web-JavaScript-Reference-Global_Objects-Temporal-PlainDate--1f5897ab8a.md) instances returns a new [Temporal.ZonedDateTime](Web-JavaScript-Reference-Global_Objects-Temporal-ZonedDateTime--d4f5d3050d.md) object representing this date, a supplied time, and a supplied time zone, in the same calendar system.

## Syntax

```js-nolint
toZonedDateTime(timeZone)
toZonedDateTime(info)
```

### Parameters

- `timeZone`
  - : Either a string or a [Temporal.ZonedDateTime](Web-JavaScript-Reference-Global_Objects-Temporal-ZonedDateTime--d4f5d3050d.md) instance representing the [`timeZone`](#timezone_2) option. This is a convenience overload, so `toZonedDateTime(timeZone)` is equivalent to `toZonedDateTime({ timeZone })`, where `timeZone` is a string or [Temporal.ZonedDateTime](Web-JavaScript-Reference-Global_Objects-Temporal-ZonedDateTime--d4f5d3050d.md). This overload is chosen when the first argument is not an object, or the object's `timeZone` property is `undefined` (because `ZonedDateTime` instances have a [timeZoneId](Web-JavaScript-Reference-Global_Objects-Temporal-ZonedDateTime-ti--1e78ec5bb7.md) property instead).
- `info`
  - : An object containing some or all of the following properties (in the order they are retrieved and validated):
    - `plainTime` *[optional]*
      - : A string, an object, or a [Temporal.PlainTime](Web-JavaScript-Reference-Global_Objects-Temporal-PlainTime--0ec99845fd.md) instance representing the time component of the resulting `ZonedDateTime`. It is converted to a `Temporal.PlainTime` object using the same algorithm as [Temporal.PlainTime.from()](Web-JavaScript-Reference-Global_Objects-Temporal-PlainTime-from--792bbb77d4.md). Defaults to the first valid time in this time zone on this calendar date, which is usually `"00:00:00"`, but may be different if, for example, daylight saving time skips midnight.
    - `timeZone`
      - : Either a string or a [Temporal.ZonedDateTime](Web-JavaScript-Reference-Global_Objects-Temporal-ZonedDateTime--d4f5d3050d.md) instance representing the time zone to use. If a `Temporal.ZonedDateTime` instance, its time zone is used. If a string, it can be a named time zone identifier, an offset time zone identifier, or a date-time string containing a time zone identifier or an offset (see [time zones and offsets](Web-JavaScript-Reference-Global_Objects-Temporal-ZonedDateTime--d4f5d3050d.md) for more information).

### Return value

A new `Temporal.ZonedDateTime` object representing the date and time specified by this date, `plainTime`, and `timeZone`, interpreted in the calendar system of this date.

In the case of [ambiguities](Web-JavaScript-Reference-Global_Objects-Temporal-ZonedDateTime--d4f5d3050d.md), the `compatible` behavior is always used: if the time falls into a gap, we move forward by the gap length; if the time falls into an ambiguity, we choose the earlier of the two possibilities. This means the resulting `ZonedDateTime` may have a potentially different date or time than the input.

### Exceptions

- [TypeError](Web-JavaScript-Reference-Global_Objects-TypeError--6d994e6ace.md)
  - : Thrown if `timeZone` is not a string or a `Temporal.ZonedDateTime` instance.
- [RangeError](Web-JavaScript-Reference-Global_Objects-RangeError--e552f82174.md)
  - : Thrown if `timeZone` is a string that is not a valid time zone identifier.

## Examples

### Using toZonedDateTime()

```js
const summer = Temporal.PlainDate.from("2021-07-01");
// Just time zone
const summerTime = summer.toZonedDateTime("America/New_York");
console.log(summerTime.toString()); // 2021-07-01T00:00:00-04:00[America/New_York]

const winter = Temporal.PlainDate.from("2021-01-01");
// Time zone and time
const winterTime = winter.toZonedDateTime({
  plainTime: "12:34:56",
  timeZone: "America/New_York",
});
console.log(winterTime.toString()); // 2021-01-01T12:34:56-05:00[America/New_York]

const spring = Temporal.PlainDate.from("2021-03-01");
// Time zone as object and time as object
const springTime = spring.toZonedDateTime({
  plainTime: summerTime.toPlainTime(),
  timeZone: winterTime,
});
console.log(springTime.toString()); // 2021-03-01T00:00:00-05:00[America/New_York]
```

## Specifications

[Specification links — open upstream](https://developer.mozilla.org/en-US/docs/Web/JavaScript/Reference/Global_Objects/Temporal/PlainDate/toZonedDateTime)

## Browser compatibility

[Browser compatibility table — open upstream](https://developer.mozilla.org/en-US/docs/Web/JavaScript/Reference/Global_Objects/Temporal/PlainDate/toZonedDateTime)

## See also

- [Temporal.PlainDate](Web-JavaScript-Reference-Global_Objects-Temporal-PlainDate--1f5897ab8a.md)
- [Temporal.ZonedDateTime](Web-JavaScript-Reference-Global_Objects-Temporal-ZonedDateTime--d4f5d3050d.md)
- [Temporal.PlainTime](Web-JavaScript-Reference-Global_Objects-Temporal-PlainTime--0ec99845fd.md)
- [Temporal.PlainDate.prototype.toPlainDateTime()](https://developer.mozilla.org/en-US/docs/Web/JavaScript/Reference/Global_Objects/Temporal/PlainDate/toPlainDateTime)
- [Temporal.PlainDate.prototype.toPlainMonthDay()](https://developer.mozilla.org/en-US/docs/Web/JavaScript/Reference/Global_Objects/Temporal/PlainDate/toPlainMonthDay)
- [Temporal.PlainDate.prototype.toPlainYearMonth()](https://developer.mozilla.org/en-US/docs/Web/JavaScript/Reference/Global_Objects/Temporal/PlainDate/toPlainYearMonth)
- [Temporal.ZonedDateTime.prototype.toPlainDate()](https://developer.mozilla.org/en-US/docs/Web/JavaScript/Reference/Global_Objects/Temporal/ZonedDateTime/toPlainDate)
