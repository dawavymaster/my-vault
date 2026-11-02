---
title: MDN — Temporal.PlainDate
date: '2026-10-24'
tags:
- research
- studio-knowledge
- mdn
type: imported-reference
source_url: https://developer.mozilla.org/en-US/docs/Web/JavaScript/Reference/Global_Objects/Temporal/PlainDate
source_revision: c6a89971a820ca6b76479a7ffc1b32c09aae2415
source_sha256: 2a9a8a90f6bbf3cd4740a1311c8dea34695f9f425c16e97bef5a3fa1a623ba0e
review_status: automatically-converted; not individually manually studied
implementation_status: examples not executed
license: CC-BY-SA-2.5 prose; code terms depend on original date
platform: Web APIs and studio tooling; not Roblox APIs
source_prose_words: 1965
---

# MDN — Temporal.PlainDate

Related: [Topic index](INDEX.md) · [Scope and conversion guide](../READ%20ME.md) · [JavaScript data types and data structures](Web-JavaScript-Guide-Data_structures--9be14f31a3.md) · [Intl.Locale.prototype.getWeekInfo()](Web-JavaScript-Reference-Global_Objects-Intl-Locale-getWeekInfo--0b88e33b98.md) · [Intl.supportedValuesOf()](Web-JavaScript-Reference-Global_Objects-Intl-supportedValuesOf--821e711428.md) · [JSON.stringify()](Web-JavaScript-Reference-Global_Objects-JSON-stringify--ccf30de23e.md) · [Object.prototype.constructor](Web-JavaScript-Reference-Global_Objects-Object-constructor--1d621e169f.md) · [Symbol.toStringTag](Web-JavaScript-Reference-Global_Objects-Symbol-toStringTag--37edc488fc.md)

> **Evidence:** licensed primary reference, automatically converted from a pinned source. Not a manual study or a tested SMASH implementation. Web-specific syntax must not be pasted into Luau.

## Attribution and scope

Original authors: **MDN contributors**. [Canonical page](https://developer.mozilla.org/en-US/docs/Web/JavaScript/Reference/Global_Objects/Temporal/PlainDate) · [Pinned source](https://github.com/mdn/content/blob/c6a89971a820ca6b76479a7ffc1b32c09aae2415/files/en-us/web/javascript/reference/global_objects/temporal/plaindate/index.md) · [Contributor history](https://github.com/mdn/content/commits/c6a89971a820ca6b76479a7ffc1b32c09aae2415/files/en-us/web/javascript/reference/global_objects/temporal/plaindate/index.md).

Prose and this converted prose derivative: [CC BY-SA 2.5](https://creativecommons.org/licenses/by-sa/2.5/). Code examples have date-dependent CC0 or MIT terms; [complete upstream license](../Records/MDN-LICENSE.txt). Changes: local navigation, provenance metadata, template fallbacks and linked rather than copied media. Dynamic compatibility tables and executable samples are not bundled.

- page-type: `javascript-class`
- browser-compat: `javascript.builtins.Temporal.PlainDate`

## Reference text

The **`Temporal.PlainDate`** object represents a calendar date (a date without a time or time zone); for example, an event on a calendar which happens during the whole day no matter which time zone it's happening in. It is fundamentally represented as an ISO 8601 calendar date, with year, month, and day fields, and an associated calendar system.

## Description

A `PlainDate` is essentially the date part of a [Temporal.PlainDateTime](Web-JavaScript-Reference-Global_Objects-Temporal-PlainDateTime--6561d8d7ee.md) object, with the time information removed. Because the date and time information don't have much interaction, all general information about date properties is documented here.

### RFC 9557 format

`PlainDate` objects can be serialized and parsed using the [RFC 9557](https://datatracker.ietf.org/doc/html/rfc9557) format, an extension to the [ISO 8601 / RFC 3339](https://datatracker.ietf.org/doc/html/rfc3339) format. The string has the following form (spaces are only for readability and should not be present in the actual string):

```plain
YYYY-MM-DD [u-ca=calendar_id]
```

- `YYYY`
  - : Either a four-digit number, or a six-digit number with a `+` or `-` sign.
- `MM`
  - : A two-digit number from `01` to `12`.
- `DD`
  - : A two-digit number from `01` to `31`. The `YYYY`, `MM`, and `DD` components can be separated by `-` or nothing.
- `[u-ca=calendar_id]` *[optional]*
  - : Replace `calendar_id` with the calendar to use. See [`Intl.supportedValuesOf()`](Web-JavaScript-Reference-Global_Objects-Intl-supportedValuesOf--821e711428.md) for a list of commonly supported calendar types. Defaults to `[u-ca=iso8601]`. May have a _critical flag_ by prefixing the key with `!`: e.g., `[!u-ca=iso8601]`. This flag generally tells other systems that it cannot be ignored if they don't support it. The `Temporal` parser will throw an error if the annotations contain two or more calendar annotations and one of them is critical. Note that the `YYYY-MM-DD` is always interpreted as an ISO 8601 calendar date and then converted to the specified calendar.

As an input, you may optionally include the time, offset, and time zone identifier, in the same format as [`PlainDateTime`](Web-JavaScript-Reference-Global_Objects-Temporal-PlainDateTime--6561d8d7ee.md), but they will be ignored. Other annotations in the `[key=value]` format are also ignored, and they must not have the critical flag.

When serializing, you can configure whether to display the calendar ID, and whether to add a critical flag for it.

### Invalid date clamping

The [Temporal.PlainDate.from()](Web-JavaScript-Reference-Global_Objects-Temporal-PlainDate-from--01f18d98be.md), [Temporal.PlainDate.prototype.with()](Web-JavaScript-Reference-Global_Objects-Temporal-PlainDate-with--c5453365ce.md), [Temporal.PlainDate.prototype.add()](Web-JavaScript-Reference-Global_Objects-Temporal-PlainDate-add--759bcff2d1.md), [Temporal.PlainDate.prototype.subtract()](Web-JavaScript-Reference-Global_Objects-Temporal-PlainDate-subtra--d5f7f9af72.md) methods, and their counterparts in other `Temporal` objects, allow constructing dates using calendar-specific properties. The date components may be out of range. In the ISO calendar, this is always an _overflow_, such as the month being greater than 12 or the day being greater than the number of days, and fixing it would only involve clamping the value to the maximum allowed value. In other calendars, the invalid case may be more complex. When using the `overflow: "constrain"` option, invalid dates are fixed to a valid one in the following way:

- If the day doesn't exist but the month does: pick the closest day in the same month. If there are two equally-close dates in that month, pick the later one.
- If the month is a leap month that doesn't exist in the year: pick another date according to the cultural conventions of that calendar's users. Usually this will result in the same day in the month before or after where that month would normally fall in a leap year.
- If the month doesn't exist in the year for other reasons: pick the closest date that is still in the same year. If there are two equally-close dates in that year, pick the later one.
- If the entire year doesn't exist: pick the closest date in a different year. If there are two equally-close dates, pick the later one.

## Constructor

- [Temporal.PlainDate()](Web-JavaScript-Reference-Global_Objects-Temporal-PlainDate-PlainD--80a6d6065b.md)
  - : Creates a new `Temporal.PlainDate` object by directly supplying the underlying data.

## Static methods

- [Temporal.PlainDate.compare()](Web-JavaScript-Reference-Global_Objects-Temporal-PlainDate-compar--9e234ba073.md)
  - : Returns a number (-1, 0, or 1) indicating whether the first date comes before, is the same as, or comes after the second date. Equivalent to comparing the year, month, and day fields of the underlying ISO 8601 dates.
- [Temporal.PlainDate.from()](Web-JavaScript-Reference-Global_Objects-Temporal-PlainDate-from--01f18d98be.md)
  - : Creates a new `Temporal.PlainDate` object from another `Temporal.PlainDate` object, an object with date properties, or an [RFC 9557](#rfc_9557_format) string.

## Instance properties

These properties are defined on `Temporal.PlainDate.prototype` and shared by all `Temporal.PlainDate` instances.

- [Temporal.PlainDate.prototype.calendarId](https://developer.mozilla.org/en-US/docs/Web/JavaScript/Reference/Global_Objects/Temporal/PlainDate/calendarId)
  - : Returns a string representing the [calendar](Web-JavaScript-Reference-Global_Objects-Temporal--e81a5185fd.md) used to interpret the internal ISO 8601 date.
- [Temporal.PlainDate.prototype.constructor](Web-JavaScript-Reference-Global_Objects-Object-constructor--1d621e169f.md)
  - : The constructor function that created the instance object. For `Temporal.PlainDate` instances, the initial value is the [Temporal.PlainDate()](Web-JavaScript-Reference-Global_Objects-Temporal-PlainDate-PlainD--80a6d6065b.md) constructor.
- [Temporal.PlainDate.prototype.day](Web-JavaScript-Reference-Global_Objects-Temporal-PlainDate-day--2bbe24b5e8.md)
  - : Returns a positive integer representing the 1-based day index in the month of this date, which is the same day number you would see on a calendar. [Calendar](Web-JavaScript-Reference-Global_Objects-Temporal--e81a5185fd.md)-dependent. Generally starts at 1 and is continuous, but not always.
- [Temporal.PlainDate.prototype.dayOfWeek](Web-JavaScript-Reference-Global_Objects-Temporal-PlainDate-dayOfW--6fbb674a77.md)
  - : Returns a positive integer representing the 1-based day index in the week of this date. Days in a week are numbered sequentially from `1` to [daysInWeek](https://developer.mozilla.org/en-US/docs/Web/JavaScript/Reference/Global_Objects/Temporal/PlainDate/daysInWeek), with each number mapping to its name. [Calendar](Web-JavaScript-Reference-Global_Objects-Temporal--e81a5185fd.md)-dependent. 1 usually represents Monday in the calendar, even when locales using the calendar may consider a different day as the first day of the week (see [Intl.Locale.prototype.getWeekInfo()](Web-JavaScript-Reference-Global_Objects-Intl-Locale-getWeekInfo--0b88e33b98.md)).
- [Temporal.PlainDate.prototype.dayOfYear](Web-JavaScript-Reference-Global_Objects-Temporal-PlainDate-dayOfY--5e3446361e.md)
  - : Returns a positive integer representing the 1-based day index in the year of this date. The first day of this year is `1`, and the last day is the [daysInYear](https://developer.mozilla.org/en-US/docs/Web/JavaScript/Reference/Global_Objects/Temporal/PlainDate/daysInYear). [Calendar](Web-JavaScript-Reference-Global_Objects-Temporal--e81a5185fd.md)-dependent.
- [Temporal.PlainDate.prototype.daysInMonth](https://developer.mozilla.org/en-US/docs/Web/JavaScript/Reference/Global_Objects/Temporal/PlainDate/daysInMonth)
  - : Returns a positive integer representing the number of days in the month of this date. [Calendar](Web-JavaScript-Reference-Global_Objects-Temporal--e81a5185fd.md)-dependent.
- [Temporal.PlainDate.prototype.daysInWeek](https://developer.mozilla.org/en-US/docs/Web/JavaScript/Reference/Global_Objects/Temporal/PlainDate/daysInWeek)
  - : Returns a positive integer representing the number of days in the week of this date. [Calendar](Web-JavaScript-Reference-Global_Objects-Temporal--e81a5185fd.md)-dependent. For the ISO 8601 calendar, this is always 7, but in other calendar systems it may differ from week to week.
- [Temporal.PlainDate.prototype.daysInYear](https://developer.mozilla.org/en-US/docs/Web/JavaScript/Reference/Global_Objects/Temporal/PlainDate/daysInYear)
  - : Returns a positive integer representing the number of days in the year of this date. [Calendar](Web-JavaScript-Reference-Global_Objects-Temporal--e81a5185fd.md)-dependent. For the ISO 8601 calendar, this is 365, or 366 in a leap year.
- [Temporal.PlainDate.prototype.era](Web-JavaScript-Reference-Global_Objects-Temporal-PlainDate-era--f9e9c6a651.md)
  - : Returns a calendar-specific lowercase string representing the era of this date, or `undefined` if the calendar does not use eras (e.g., ISO 8601). `era` and `eraYear` together uniquely identify a year in a calendar, in the same way that `year` does. [Calendar](Web-JavaScript-Reference-Global_Objects-Temporal--e81a5185fd.md)-dependent. For Gregorian, it is either `"ce"` or `"bce"`.
- [Temporal.PlainDate.prototype.eraYear](Web-JavaScript-Reference-Global_Objects-Temporal-PlainDate-eraYea--81647bcc61.md)
  - : Returns a non-negative integer representing the year of this date within the era, or `undefined` if the calendar does not use eras (e.g., ISO 8601). The year index usually starts from 1 (more common) or 0, and years in an era can decrease with time (e.g., Gregorian BCE). `era` and `eraYear` together uniquely identify a year in a calendar, in the same way that `year` does. [Calendar](Web-JavaScript-Reference-Global_Objects-Temporal--e81a5185fd.md)-dependent.
- [Temporal.PlainDate.prototype.inLeapYear](https://developer.mozilla.org/en-US/docs/Web/JavaScript/Reference/Global_Objects/Temporal/PlainDate/inLeapYear)
  - : Returns a boolean indicating whether this date is in a leap year. A leap year is a year that has more days (due to a leap day or leap month) than a common year. [Calendar](Web-JavaScript-Reference-Global_Objects-Temporal--e81a5185fd.md)-dependent.
- [Temporal.PlainDate.prototype.month](Web-JavaScript-Reference-Global_Objects-Temporal-PlainDate-month--19d41adc85.md)
  - : Returns a positive integer representing the 1-based month index in the year of this date. The first month of this year is `1`, and the last month is the [monthsInYear](https://developer.mozilla.org/en-US/docs/Web/JavaScript/Reference/Global_Objects/Temporal/PlainDate/monthsInYear). [Calendar](Web-JavaScript-Reference-Global_Objects-Temporal--e81a5185fd.md)-dependent. Note that unlike [Date.prototype.getMonth()](https://developer.mozilla.org/en-US/docs/Web/JavaScript/Reference/Global_Objects/Date/prototype/getMonth), the index is 1-based. If the calendar has leap months, then the month with the same [monthCode](Web-JavaScript-Reference-Global_Objects-Temporal-PlainDate-monthC--5d1debf8d1.md) may have different `month` indexes for different years.
- [Temporal.PlainDate.prototype.monthCode](Web-JavaScript-Reference-Global_Objects-Temporal-PlainDate-monthC--5d1debf8d1.md)
  - : Returns a calendar-specific string representing the month of this date. [Calendar](Web-JavaScript-Reference-Global_Objects-Temporal--e81a5185fd.md)-dependent. Usually it is `M` plus a two-digit month number. For leap months, it is the previous month's code followed by `L`. If the leap month is the first month of the year, the code is `M00L`.
- [Temporal.PlainDate.prototype.monthsInYear](https://developer.mozilla.org/en-US/docs/Web/JavaScript/Reference/Global_Objects/Temporal/PlainDate/monthsInYear)
  - : Returns a positive integer representing the number of months in the year of this date. [Calendar](Web-JavaScript-Reference-Global_Objects-Temporal--e81a5185fd.md)-dependent. For the ISO 8601 calendar, this is always 12, but in other calendar systems it may differ.
- [Temporal.PlainDate.prototype.weekOfYear](Web-JavaScript-Reference-Global_Objects-Temporal-PlainDate-weekOf--914cca8b72.md)
  - : Returns a positive integer representing the 1-based week index in the [yearOfWeek](https://developer.mozilla.org/en-US/docs/Web/JavaScript/Reference/Global_Objects/Temporal/PlainDate/yearOfWeek) of this date, or `undefined` if the calendar does not have a well-defined week system. The first week of the year is `1`. [Calendar](Web-JavaScript-Reference-Global_Objects-Temporal--e81a5185fd.md)-dependent. Note that for ISO 8601, the first and last few days of the year may be attributed to the last week of the previous year or the first week of the next year.
- [Temporal.PlainDate.prototype.year](Web-JavaScript-Reference-Global_Objects-Temporal-PlainDate-year--57bd285464.md)
  - : Returns an integer representing the number of years of this date relative to the start of a calendar-specific epoch year. [Calendar](Web-JavaScript-Reference-Global_Objects-Temporal--e81a5185fd.md)-dependent. Usually year 1 is either the first year of the latest era or the ISO 8601 year `0001`. If the epoch is in the middle of the year, that year will have the same value before and after the start date of the era.
- [Temporal.PlainDate.prototype.yearOfWeek](https://developer.mozilla.org/en-US/docs/Web/JavaScript/Reference/Global_Objects/Temporal/PlainDate/yearOfWeek)
  - : Returns an integer representing the year to be paired with the [weekOfYear](Web-JavaScript-Reference-Global_Objects-Temporal-PlainDate-weekOf--914cca8b72.md) of this date, or `undefined` if the calendar does not have a well-defined week system. [Calendar](Web-JavaScript-Reference-Global_Objects-Temporal--e81a5185fd.md)-dependent. Usually this is the year of the date, but for ISO 8601, the first and last few days of the year may be attributed to the last week of the previous year or the first week of the next year, causing the `yearOfWeek` to differ by 1.
- `Temporal.PlainDate.prototype[Symbol.toStringTag]`
  - : The initial value of the [`[Symbol.toStringTag]`](Web-JavaScript-Reference-Global_Objects-Symbol-toStringTag--37edc488fc.md) property is the string `"Temporal.PlainDate"`. This property is used in [Object.prototype.toString()](https://developer.mozilla.org/en-US/docs/Web/JavaScript/Reference/Global_Objects/Object/prototype/toString).

## Instance methods

- [Temporal.PlainDate.prototype.add()](Web-JavaScript-Reference-Global_Objects-Temporal-PlainDate-add--759bcff2d1.md)
  - : Returns a new `Temporal.PlainDate` object representing this date moved forward by a given duration (in a form convertible by [Temporal.Duration.from()](Web-JavaScript-Reference-Global_Objects-Temporal-Duration-from--cf48c60738.md)).
- [Temporal.PlainDate.prototype.equals()](https://developer.mozilla.org/en-US/docs/Web/JavaScript/Reference/Global_Objects/Temporal/PlainDate/equals)
  - : Returns `true` if this date is equivalent in value to another date (in a form convertible by [Temporal.PlainDate.from()](Web-JavaScript-Reference-Global_Objects-Temporal-PlainDate-from--01f18d98be.md)), and `false` otherwise. They are compared both by their date values and their calendars.
- [Temporal.PlainDate.prototype.since()](Web-JavaScript-Reference-Global_Objects-Temporal-PlainDate-since--154d034639.md)
  - : Returns a new [Temporal.Duration](Web-JavaScript-Reference-Global_Objects-Temporal-Duration--95e3caaa8f.md) object representing the duration from another date (in a form convertible by [Temporal.PlainDate.from()](Web-JavaScript-Reference-Global_Objects-Temporal-PlainDate-from--01f18d98be.md)) to this date. The duration is positive if the other date is before this date, and negative if after.
- [Temporal.PlainDate.prototype.subtract()](Web-JavaScript-Reference-Global_Objects-Temporal-PlainDate-subtra--d5f7f9af72.md)
  - : Returns a new `Temporal.PlainDate` object representing this date moved backward by a given duration (in a form convertible by [Temporal.Duration.from()](Web-JavaScript-Reference-Global_Objects-Temporal-Duration-from--cf48c60738.md)).
- [Temporal.PlainDate.prototype.toJSON()](Web-JavaScript-Reference-Global_Objects-Temporal-PlainDate-toJSON--5db8b1844b.md)
  - : Returns a string representing this date in the same [RFC 9557 format](#rfc_9557_format) as calling [toString()](Web-JavaScript-Reference-Global_Objects-Temporal-PlainDate-toStri--449accf3df.md). Intended to be implicitly called by [JSON.stringify()](Web-JavaScript-Reference-Global_Objects-JSON-stringify--ccf30de23e.md).
- [Temporal.PlainDate.prototype.toLocaleString()](Web-JavaScript-Reference-Global_Objects-Temporal-PlainDate-toLoca--1860c0bf64.md)
  - : Returns a string with a language-sensitive representation of this date.
- [Temporal.PlainDate.prototype.toPlainDateTime()](https://developer.mozilla.org/en-US/docs/Web/JavaScript/Reference/Global_Objects/Temporal/PlainDate/toPlainDateTime)
  - : Returns a new [Temporal.PlainDateTime](Web-JavaScript-Reference-Global_Objects-Temporal-PlainDateTime--6561d8d7ee.md) object representing this date and a supplied time in the same calendar system.
- [Temporal.PlainDate.prototype.toPlainMonthDay()](https://developer.mozilla.org/en-US/docs/Web/JavaScript/Reference/Global_Objects/Temporal/PlainDate/toPlainMonthDay)
  - : Returns a new [Temporal.PlainMonthDay](Web-JavaScript-Reference-Global_Objects-Temporal-PlainMonthDay--5da041b42c.md) object representing the [monthCode](Web-JavaScript-Reference-Global_Objects-Temporal-PlainDate-monthC--5d1debf8d1.md) and [day](Web-JavaScript-Reference-Global_Objects-Temporal-PlainDate-day--2bbe24b5e8.md) of this date in the same calendar system.
- [Temporal.PlainDate.prototype.toPlainYearMonth()](https://developer.mozilla.org/en-US/docs/Web/JavaScript/Reference/Global_Objects/Temporal/PlainDate/toPlainYearMonth)
  - : Returns a new [Temporal.PlainYearMonth](Web-JavaScript-Reference-Global_Objects-Temporal-PlainYearMonth--23d756d1ee.md) object representing the [year](Web-JavaScript-Reference-Global_Objects-Temporal-PlainDate-year--57bd285464.md) and [month](Web-JavaScript-Reference-Global_Objects-Temporal-PlainDate-month--19d41adc85.md) of this date in the same calendar system.
- [Temporal.PlainDate.prototype.toString()](Web-JavaScript-Reference-Global_Objects-Temporal-PlainDate-toStri--449accf3df.md)
  - : Returns a string representing this date in the [RFC 9557 format](#rfc_9557_format).
- [Temporal.PlainDate.prototype.toZonedDateTime()](Web-JavaScript-Reference-Global_Objects-Temporal-PlainDate-toZone--97fc063a39.md)
  - : Returns a new [Temporal.ZonedDateTime](Web-JavaScript-Reference-Global_Objects-Temporal-ZonedDateTime--d4f5d3050d.md) object representing this date, a supplied time, and a supplied time zone, in the same calendar system.
- [Temporal.PlainDate.prototype.until()](Web-JavaScript-Reference-Global_Objects-Temporal-PlainDate-until--50b2460b3c.md)
  - : Returns a new [Temporal.Duration](Web-JavaScript-Reference-Global_Objects-Temporal-Duration--95e3caaa8f.md) object representing the duration from this date to another date (in a form convertible by [Temporal.PlainDate.from()](Web-JavaScript-Reference-Global_Objects-Temporal-PlainDate-from--01f18d98be.md)). The duration is positive if the other date is after this date, and negative if before.
- [Temporal.PlainDate.prototype.valueOf()](Web-JavaScript-Reference-Global_Objects-Temporal-PlainDate-valueO--ba84866cf4.md)
  - : Throws a [TypeError](Web-JavaScript-Reference-Global_Objects-TypeError--6d994e6ace.md), which prevents `Temporal.PlainDate` instances from being [implicitly converted to primitives](Web-JavaScript-Guide-Data_structures--9be14f31a3.md) when used in arithmetic or comparison operations.
- [Temporal.PlainDate.prototype.with()](Web-JavaScript-Reference-Global_Objects-Temporal-PlainDate-with--c5453365ce.md)
  - : Returns a new `Temporal.PlainDate` object representing this date with some fields replaced by new values.
- [Temporal.PlainDate.prototype.withCalendar()](https://developer.mozilla.org/en-US/docs/Web/JavaScript/Reference/Global_Objects/Temporal/PlainDate/withCalendar)
  - : Returns a new `Temporal.PlainDate` object representing this date interpreted in the new calendar system.

## Specifications

[Specification links — open upstream](https://developer.mozilla.org/en-US/docs/Web/JavaScript/Reference/Global_Objects/Temporal/PlainDate)

## Browser compatibility

[Browser compatibility table — open upstream](https://developer.mozilla.org/en-US/docs/Web/JavaScript/Reference/Global_Objects/Temporal/PlainDate)

## See also

- [Temporal](Web-JavaScript-Reference-Global_Objects-Temporal--e81a5185fd.md)
- [Temporal.Duration](Web-JavaScript-Reference-Global_Objects-Temporal-Duration--95e3caaa8f.md)
- [Temporal.PlainDateTime](Web-JavaScript-Reference-Global_Objects-Temporal-PlainDateTime--6561d8d7ee.md)
- [Temporal.PlainMonthDay](Web-JavaScript-Reference-Global_Objects-Temporal-PlainMonthDay--5da041b42c.md)
- [Temporal.PlainYearMonth](Web-JavaScript-Reference-Global_Objects-Temporal-PlainYearMonth--23d756d1ee.md)
- [Temporal.ZonedDateTime](Web-JavaScript-Reference-Global_Objects-Temporal-ZonedDateTime--d4f5d3050d.md)
