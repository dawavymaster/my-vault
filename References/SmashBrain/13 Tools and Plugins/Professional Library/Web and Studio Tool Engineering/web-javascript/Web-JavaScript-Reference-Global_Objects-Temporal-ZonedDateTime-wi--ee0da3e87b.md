---
title: MDN — Temporal.ZonedDateTime.prototype.withTimeZone()
date: '2026-10-24'
tags:
- research
- studio-knowledge
- mdn
type: imported-reference
source_url: https://developer.mozilla.org/en-US/docs/Web/JavaScript/Reference/Global_Objects/Temporal/ZonedDateTime/withTimeZone
source_revision: c6a89971a820ca6b76479a7ffc1b32c09aae2415
source_sha256: dd6c5a1dff16f64737702c169967346397c1249f01a051214c1d34d5b696e624
review_status: automatically-converted; not individually manually studied
implementation_status: examples not executed
license: CC-BY-SA-2.5 prose; code terms depend on original date
platform: Web APIs and studio tooling; not Roblox APIs
source_prose_words: 228
---

# MDN — Temporal.ZonedDateTime.prototype.withTimeZone()

Related: [Topic index](INDEX.md) · [Scope and conversion guide](../READ%20ME.md) · [RangeError](Web-JavaScript-Reference-Global_Objects-RangeError--e552f82174.md) · [Temporal.PlainDateTime](Web-JavaScript-Reference-Global_Objects-Temporal-PlainDateTime--6561d8d7ee.md) · [Temporal.ZonedDateTime](Web-JavaScript-Reference-Global_Objects-Temporal-ZonedDateTime--d4f5d3050d.md) · [Temporal.ZonedDateTime.from()](Web-JavaScript-Reference-Global_Objects-Temporal-ZonedDateTime-fr--95242fc1a2.md) · [Temporal.ZonedDateTime.prototype.timeZoneId](Web-JavaScript-Reference-Global_Objects-Temporal-ZonedDateTime-ti--1e78ec5bb7.md) · [Temporal.ZonedDateTime.prototype.with()](Web-JavaScript-Reference-Global_Objects-Temporal-ZonedDateTime-wi--b116c9b5fc.md)

> **Evidence:** licensed primary reference, automatically converted from a pinned source. Not a manual study or a tested SMASH implementation. Web-specific syntax must not be pasted into Luau.

## Attribution and scope

Original authors: **MDN contributors**. [Canonical page](https://developer.mozilla.org/en-US/docs/Web/JavaScript/Reference/Global_Objects/Temporal/ZonedDateTime/withTimeZone) · [Pinned source](https://github.com/mdn/content/blob/c6a89971a820ca6b76479a7ffc1b32c09aae2415/files/en-us/web/javascript/reference/global_objects/temporal/zoneddatetime/withtimezone/index.md) · [Contributor history](https://github.com/mdn/content/commits/c6a89971a820ca6b76479a7ffc1b32c09aae2415/files/en-us/web/javascript/reference/global_objects/temporal/zoneddatetime/withtimezone/index.md).

Prose and this converted prose derivative: [CC BY-SA 2.5](https://creativecommons.org/licenses/by-sa/2.5/). Code examples have date-dependent CC0 or MIT terms; [complete upstream license](../Records/MDN-LICENSE.txt). Changes: local navigation, provenance metadata, template fallbacks and linked rather than copied media. Dynamic compatibility tables and executable samples are not bundled.

- page-type: `javascript-instance-method`
- browser-compat: `javascript.builtins.Temporal.ZonedDateTime.withTimeZone`

## Reference text

The **`withTimeZone()`** method of [Temporal.ZonedDateTime](Web-JavaScript-Reference-Global_Objects-Temporal-ZonedDateTime--d4f5d3050d.md) instances returns a new `Temporal.ZonedDateTime` object representing the same instant as this date-time but in the new time zone. Because all `Temporal` objects are designed to be immutable, this method essentially functions as the setter for the date-time's [timeZoneId](Web-JavaScript-Reference-Global_Objects-Temporal-ZonedDateTime-ti--1e78ec5bb7.md) property.

To replace the date-time component properties, use the [with()](Web-JavaScript-Reference-Global_Objects-Temporal-ZonedDateTime-wi--b116c9b5fc.md) method. To replace its calendar, use the [withCalendar()](https://developer.mozilla.org/en-US/docs/Web/JavaScript/Reference/Global_Objects/Temporal/ZonedDateTime/withCalendar) method.

## Syntax

```js-nolint
withTimeZone(timeZone)
```

### Parameters

- `timeZone`
  - : Either a string or a [Temporal.ZonedDateTime](Web-JavaScript-Reference-Global_Objects-Temporal-ZonedDateTime--d4f5d3050d.md) instance representing the time zone to use. If a `Temporal.ZonedDateTime` instance, its time zone is used. If a string, it can be a named time zone identifier, an offset time zone identifier, or a date-time string containing a time zone identifier or an offset (see [time zones and offsets](Web-JavaScript-Reference-Global_Objects-Temporal-ZonedDateTime--d4f5d3050d.md) for more information).

### Return value

A new `Temporal.ZonedDateTime` object representing the same instant as this date-time but in the new time zone.

### Exceptions

- [TypeError](Web-JavaScript-Reference-Global_Objects-TypeError--6d994e6ace.md)
  - : Thrown if `timeZone` is not a string or a `Temporal.ZonedDateTime` instance.
- [RangeError](Web-JavaScript-Reference-Global_Objects-RangeError--e552f82174.md)
  - : Thrown if the time zone name is invalid.

## Examples

### Using withTimeZone()

```js
const meetingTime = Temporal.ZonedDateTime.from(
  "2021-08-01T12:00[America/New_York]",
);
const meetingTimeInParis = meetingTime.withTimeZone("Europe/Paris");
console.log(meetingTimeInParis.toString()); // 2021-08-01T18:00:00+02:00[Europe/Paris]
```

### Replacing the time zone while keeping the same wall-clock time

In the rare case where you want to keep the wall-clock time the same but change the time zone (and result in a different instant), convert it to a [Temporal.PlainDateTime](Web-JavaScript-Reference-Global_Objects-Temporal-PlainDateTime--6561d8d7ee.md) first:

```js
const meetingTime = Temporal.ZonedDateTime.from(
  "2021-08-01T12:00[America/New_York]",
);
const meetingTimeInParis = meetingTime
  .toPlainDateTime()
  .toZonedDateTime("Europe/Paris");
console.log(meetingTimeInParis.toString()); // 2021-08-01T12:00:00+02:00[Europe/Paris]
```

## Specifications

[Specification links — open upstream](https://developer.mozilla.org/en-US/docs/Web/JavaScript/Reference/Global_Objects/Temporal/ZonedDateTime/withTimeZone)

## Browser compatibility

[Browser compatibility table — open upstream](https://developer.mozilla.org/en-US/docs/Web/JavaScript/Reference/Global_Objects/Temporal/ZonedDateTime/withTimeZone)

## See also

- [Temporal.ZonedDateTime](Web-JavaScript-Reference-Global_Objects-Temporal-ZonedDateTime--d4f5d3050d.md)
- [Temporal.ZonedDateTime.prototype.with()](Web-JavaScript-Reference-Global_Objects-Temporal-ZonedDateTime-wi--b116c9b5fc.md)
- [Temporal.ZonedDateTime.prototype.withCalendar()](https://developer.mozilla.org/en-US/docs/Web/JavaScript/Reference/Global_Objects/Temporal/ZonedDateTime/withCalendar)
- [Temporal.ZonedDateTime.prototype.withPlainTime()](Web-JavaScript-Reference-Global_Objects-Temporal-ZonedDateTime-wi--09965f66cc.md)
- [Temporal.ZonedDateTime.from()](Web-JavaScript-Reference-Global_Objects-Temporal-ZonedDateTime-fr--95242fc1a2.md)
- [Temporal.ZonedDateTime.prototype.timeZoneId](Web-JavaScript-Reference-Global_Objects-Temporal-ZonedDateTime-ti--1e78ec5bb7.md)
