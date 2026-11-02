---
title: MDN — Temporal.PlainDateTime
date: '2026-10-24'
tags:
- research
- studio-knowledge
- mdn
type: imported-reference
source_url: https://developer.mozilla.org/en-US/docs/Web/JavaScript/Reference/Global_Objects/Temporal/PlainDateTime
source_revision: c6a89971a820ca6b76479a7ffc1b32c09aae2415
source_sha256: 68f1fa925bc5d2322edfc8350f9d0b265e10a4e2592b55ed269bb72921efe9be
review_status: automatically-converted; not individually manually studied
implementation_status: examples not executed
license: CC-BY-SA-2.5 prose; code terms depend on original date
platform: Web APIs and studio tooling; not Roblox APIs
source_prose_words: 2068
---

# MDN — Temporal.PlainDateTime

Related: [Topic index](INDEX.md) · [Scope and conversion guide](../READ%20ME.md) · [JavaScript data types and data structures](Web-JavaScript-Guide-Data_structures--9be14f31a3.md) · [Intl.Locale.prototype.getWeekInfo()](Web-JavaScript-Reference-Global_Objects-Intl-Locale-getWeekInfo--0b88e33b98.md) · [Intl.supportedValuesOf()](Web-JavaScript-Reference-Global_Objects-Intl-supportedValuesOf--821e711428.md) · [JSON.stringify()](Web-JavaScript-Reference-Global_Objects-JSON-stringify--ccf30de23e.md) · [Object.prototype.constructor](Web-JavaScript-Reference-Global_Objects-Object-constructor--1d621e169f.md) · [Symbol.toStringTag](Web-JavaScript-Reference-Global_Objects-Symbol-toStringTag--37edc488fc.md)

> **Evidence:** licensed primary reference, automatically converted from a pinned source. Not a manual study or a tested SMASH implementation. Web-specific syntax must not be pasted into Luau.

## Attribution and scope

Original authors: **MDN contributors**. [Canonical page](https://developer.mozilla.org/en-US/docs/Web/JavaScript/Reference/Global_Objects/Temporal/PlainDateTime) · [Pinned source](https://github.com/mdn/content/blob/c6a89971a820ca6b76479a7ffc1b32c09aae2415/files/en-us/web/javascript/reference/global_objects/temporal/plaindatetime/index.md) · [Contributor history](https://github.com/mdn/content/commits/c6a89971a820ca6b76479a7ffc1b32c09aae2415/files/en-us/web/javascript/reference/global_objects/temporal/plaindatetime/index.md).

Prose and this converted prose derivative: [CC BY-SA 2.5](https://creativecommons.org/licenses/by-sa/2.5/). Code examples have date-dependent CC0 or MIT terms; [complete upstream license](../Records/MDN-LICENSE.txt). Changes: local navigation, provenance metadata, template fallbacks and linked rather than copied media. Dynamic compatibility tables and executable samples are not bundled.

- page-type: `javascript-class`
- browser-compat: `javascript.builtins.Temporal.PlainDateTime`

## Reference text

The **`Temporal.PlainDateTime`** object represents a date (calendar date) and time (wall-clock time) without a time zone. It is fundamentally represented as a combination of a [date](Web-JavaScript-Reference-Global_Objects-Temporal-PlainDate--1f5897ab8a.md) (with an associated calendar system) and a [time](Web-JavaScript-Reference-Global_Objects-Temporal-PlainTime--0ec99845fd.md).

## Description

A `PlainDateTime` is essentially the combination of a [Temporal.PlainDate](Web-JavaScript-Reference-Global_Objects-Temporal-PlainDate--1f5897ab8a.md) and a [Temporal.PlainTime](Web-JavaScript-Reference-Global_Objects-Temporal-PlainTime--0ec99845fd.md). Because the date and time information don't have much interaction, all general information about date properties is documented in the `PlainDate` object, and all general information about time properties is documented in the `PlainTime` object.

If the date-time represents a specific instant that should remain invariant across time zones, you should use the [Temporal.ZonedDateTime](Web-JavaScript-Reference-Global_Objects-Temporal-ZonedDateTime--d4f5d3050d.md) object instead. Use `PlainDateTime` when you need to represent an event happening at a specific wall-clock time that may be a different instant in different time zones.

### RFC 9557 format

`PlainDateTime` objects can be serialized and parsed using the [RFC 9557](https://datatracker.ietf.org/doc/html/rfc9557) format, an extension to the [ISO 8601 / RFC 3339](https://datatracker.ietf.org/doc/html/rfc3339) format. The string has the following form (spaces are only for readability and should not be present in the actual string):

```plain
YYYY-MM-DD T HH:mm:ss.sssssssss [u-ca=calendar_id]
```

- `YYYY`
  - : Either a four-digit number, or a six-digit number with a `+` or `-` sign.
- `MM`
  - : A two-digit number from `01` to `12`.
- `DD`
  - : A two-digit number from `01` to `31`. The `YYYY`, `MM`, and `DD` components can be separated by `-` or nothing.
- `T` *[optional]*
  - : The date-time separator, which can be `T`, `t`, or a space. Present if and only if `HH` is present.
- `HH` *[optional]*
  - : A two-digit number from `00` to `23`. Defaults to `00`.
- `mm` *[optional]*
  - : A two-digit number from `00` to `59`. Defaults to `00`.
- `ss.sssssssss` *[optional]*
  - : A two-digit number from `00` to `59`. May optionally be followed by a `.` or `,` and one to nine digits. Defaults to `00`. The `HH`, `mm`, and `ss` components can be separated by `:` or nothing. You can omit either just `ss` or both `ss` and `mm`, so the time can be one of three forms: `HH`, `HH:mm`, or `HH:mm:ss.sssssssss`.
- `[u-ca=calendar_id]` *[optional]*
  - : Replace `calendar_id` with the calendar to use. See [`Intl.supportedValuesOf()`](Web-JavaScript-Reference-Global_Objects-Intl-supportedValuesOf--821e711428.md) for a list of commonly supported calendar types. Defaults to `[u-ca=iso8601]`. May have a _critical flag_ by prefixing the key with `!`: e.g., `[!u-ca=iso8601]`. This flag generally tells other systems that it cannot be ignored if they don't support it. The `Temporal` parser will throw an error if the annotations contain two or more calendar annotations and one of them is critical. Note that the `YYYY-MM-DD` is always interpreted as an ISO 8601 calendar date and then converted to the specified calendar.

As an input, you may optionally include the offset and time zone identifier, in the same format as [`ZonedDateTime`](Web-JavaScript-Reference-Global_Objects-Temporal-ZonedDateTime--d4f5d3050d.md), but they will be ignored. Note that the offset must _not_ be `Z`. Other annotations in the `[key=value]` format are also ignored, and they must not have the critical flag.

When serializing, you can configure the fractional second digits, whether to display the calendar ID, and whether to add a critical flag for it.

## Constructor

- [Temporal.PlainDateTime()](Web-JavaScript-Reference-Global_Objects-Temporal-PlainDateTime-Pl--4eff8997ba.md)
  - : Creates a new `Temporal.PlainDateTime` object by directly supplying the underlying data.

## Static methods

- [Temporal.PlainDateTime.compare()](Web-JavaScript-Reference-Global_Objects-Temporal-PlainDateTime-co--03fbb92964.md)
  - : Returns a number (-1, 0, or 1) indicating whether the first date-time comes before, is the same as, or comes after the second date-time. Equivalent to first comparing their dates, then comparing their times if the dates are the same.
- [Temporal.PlainDateTime.from()](Web-JavaScript-Reference-Global_Objects-Temporal-PlainDateTime-fr--ffd2c59b38.md)
  - : Creates a new `Temporal.PlainDateTime` object from another `Temporal.PlainDateTime` object, an object with date and time properties, or an [RFC 9557](#rfc_9557_format) string.

## Instance properties

These properties are defined on `Temporal.PlainDateTime.prototype` and shared by all `Temporal.PlainDateTime` instances.

- [Temporal.PlainDateTime.prototype.calendarId](https://developer.mozilla.org/en-US/docs/Web/JavaScript/Reference/Global_Objects/Temporal/PlainDateTime/calendarId)
  - : Returns a string representing the [calendar](Web-JavaScript-Reference-Global_Objects-Temporal--e81a5185fd.md) used to interpret the internal ISO 8601 date.
- [Temporal.PlainDateTime.prototype.constructor](Web-JavaScript-Reference-Global_Objects-Object-constructor--1d621e169f.md)
  - : The constructor function that created the instance object. For `Temporal.PlainDateTime` instances, the initial value is the [Temporal.PlainDateTime()](Web-JavaScript-Reference-Global_Objects-Temporal-PlainDateTime-Pl--4eff8997ba.md) constructor.
- [Temporal.PlainDateTime.prototype.day](https://developer.mozilla.org/en-US/docs/Web/JavaScript/Reference/Global_Objects/Temporal/PlainDateTime/day)
  - : Returns a positive integer representing the 1-based day index in the month of this date, which is the same day number you would see on a calendar. [Calendar](Web-JavaScript-Reference-Global_Objects-Temporal--e81a5185fd.md)-dependent. Generally starts at 1 and is continuous, but not always.
- [Temporal.PlainDateTime.prototype.dayOfWeek](https://developer.mozilla.org/en-US/docs/Web/JavaScript/Reference/Global_Objects/Temporal/PlainDateTime/dayOfWeek)
  - : Returns a positive integer representing the 1-based day index in the week of this date. Days in a week are numbered sequentially from `1` to [daysInWeek](https://developer.mozilla.org/en-US/docs/Web/JavaScript/Reference/Global_Objects/Temporal/PlainDateTime/daysInWeek), with each number mapping to its name. [Calendar](Web-JavaScript-Reference-Global_Objects-Temporal--e81a5185fd.md)-dependent. 1 usually represents Monday in the calendar, even when locales using the calendar may consider a different day as the first day of the week (see [Intl.Locale.prototype.getWeekInfo()](Web-JavaScript-Reference-Global_Objects-Intl-Locale-getWeekInfo--0b88e33b98.md)).
- [Temporal.PlainDateTime.prototype.dayOfYear](https://developer.mozilla.org/en-US/docs/Web/JavaScript/Reference/Global_Objects/Temporal/PlainDateTime/dayOfYear)
  - : Returns a positive integer representing the 1-based day index in the year of this date. The first day of this year is `1`, and the last day is the [daysInYear](https://developer.mozilla.org/en-US/docs/Web/JavaScript/Reference/Global_Objects/Temporal/PlainDateTime/daysInYear). [Calendar](Web-JavaScript-Reference-Global_Objects-Temporal--e81a5185fd.md)-dependent.
- [Temporal.PlainDateTime.prototype.daysInMonth](https://developer.mozilla.org/en-US/docs/Web/JavaScript/Reference/Global_Objects/Temporal/PlainDateTime/daysInMonth)
  - : Returns a positive integer representing the number of days in the month of this date. [Calendar](Web-JavaScript-Reference-Global_Objects-Temporal--e81a5185fd.md)-dependent.
- [Temporal.PlainDateTime.prototype.daysInWeek](https://developer.mozilla.org/en-US/docs/Web/JavaScript/Reference/Global_Objects/Temporal/PlainDateTime/daysInWeek)
  - : Returns a positive integer representing the number of days in the week of this date. [Calendar](Web-JavaScript-Reference-Global_Objects-Temporal--e81a5185fd.md)-dependent. For the ISO 8601 calendar, this is always 7, but in other calendar systems it may differ from week to week.
- [Temporal.PlainDateTime.prototype.daysInYear](https://developer.mozilla.org/en-US/docs/Web/JavaScript/Reference/Global_Objects/Temporal/PlainDateTime/daysInYear)
  - : Returns a positive integer representing the number of days in the year of this date. [Calendar](Web-JavaScript-Reference-Global_Objects-Temporal--e81a5185fd.md)-dependent. For the ISO 8601 calendar, this is 365, or 366 in a leap year.
- [Temporal.PlainDateTime.prototype.era](https://developer.mozilla.org/en-US/docs/Web/JavaScript/Reference/Global_Objects/Temporal/PlainDateTime/era)
  - : Returns a calendar-specific lowercase string representing the era of this date, or `undefined` if the calendar does not use eras (e.g., ISO 8601). `era` and `eraYear` together uniquely identify a year in a calendar, in the same way that `year` does. [Calendar](Web-JavaScript-Reference-Global_Objects-Temporal--e81a5185fd.md)-dependent. For Gregorian, it is either `"ce"` or `"bce"`.
- [Temporal.PlainDateTime.prototype.eraYear](https://developer.mozilla.org/en-US/docs/Web/JavaScript/Reference/Global_Objects/Temporal/PlainDateTime/eraYear)
  - : Returns a non-negative integer representing the year of this date within the era, or `undefined` if the calendar does not use eras (e.g., ISO 8601). The year index usually starts from 1 (more common) or 0, and years in an era can decrease with time (e.g., Gregorian BCE). `era` and `eraYear` together uniquely identify a year in a calendar, in the same way that `year` does. [Calendar](Web-JavaScript-Reference-Global_Objects-Temporal--e81a5185fd.md)-dependent.
- [Temporal.PlainDateTime.prototype.hour](https://developer.mozilla.org/en-US/docs/Web/JavaScript/Reference/Global_Objects/Temporal/PlainDateTime/hour)
  - : Returns an integer from 0 to 23 representing the hour component of this time.
- [Temporal.PlainDateTime.prototype.inLeapYear](https://developer.mozilla.org/en-US/docs/Web/JavaScript/Reference/Global_Objects/Temporal/PlainDateTime/inLeapYear)
  - : Returns a boolean indicating whether this date is in a leap year. A leap year is a year that has more days (due to a leap day or leap month) than a common year. [Calendar](Web-JavaScript-Reference-Global_Objects-Temporal--e81a5185fd.md)-dependent.
- [Temporal.PlainDateTime.prototype.microsecond](https://developer.mozilla.org/en-US/docs/Web/JavaScript/Reference/Global_Objects/Temporal/PlainDateTime/microsecond)
  - : Returns an integer from 0 to 999 representing the microsecond (10<sup>-6</sup> second) component of this time.
- [Temporal.PlainDateTime.prototype.millisecond](https://developer.mozilla.org/en-US/docs/Web/JavaScript/Reference/Global_Objects/Temporal/PlainDateTime/millisecond)
  - : Returns an integer from 0 to 999 representing the millisecond (10<sup>-3</sup> second) component of this time.
- [Temporal.PlainDateTime.prototype.minute](https://developer.mozilla.org/en-US/docs/Web/JavaScript/Reference/Global_Objects/Temporal/PlainDateTime/minute)
  - : Returns an integer from 0 to 59 representing the minute component of this time.
- [Temporal.PlainDateTime.prototype.month](https://developer.mozilla.org/en-US/docs/Web/JavaScript/Reference/Global_Objects/Temporal/PlainDateTime/month)
  - : Returns a positive integer representing the 1-based month index in the year of this date. The first month of this year is `1`, and the last month is the [monthsInYear](https://developer.mozilla.org/en-US/docs/Web/JavaScript/Reference/Global_Objects/Temporal/PlainDateTime/monthsInYear). [Calendar](Web-JavaScript-Reference-Global_Objects-Temporal--e81a5185fd.md)-dependent. Note that unlike [Date.prototype.getMonth()](https://developer.mozilla.org/en-US/docs/Web/JavaScript/Reference/Global_Objects/Date/prototype/getMonth), the index is 1-based. If the calendar has leap months, then the month with the same [monthCode](https://developer.mozilla.org/en-US/docs/Web/JavaScript/Reference/Global_Objects/Temporal/PlainDateTime/monthCode) may have different `month` indexes for different years.
- [Temporal.PlainDateTime.prototype.monthCode](https://developer.mozilla.org/en-US/docs/Web/JavaScript/Reference/Global_Objects/Temporal/PlainDateTime/monthCode)
  - : Returns a calendar-specific string representing the month of this date. [Calendar](Web-JavaScript-Reference-Global_Objects-Temporal--e81a5185fd.md)-dependent. Usually it is `M` plus a two-digit month number. For leap months, it is the previous month's code followed by `L`. If the leap month is the first month of the year, the code is `M00L`.
- [Temporal.PlainDateTime.prototype.monthsInYear](https://developer.mozilla.org/en-US/docs/Web/JavaScript/Reference/Global_Objects/Temporal/PlainDateTime/monthsInYear)
  - : Returns a positive integer representing the number of months in the year of this date. [Calendar](Web-JavaScript-Reference-Global_Objects-Temporal--e81a5185fd.md)-dependent. For the ISO 8601 calendar, this is always 12, but in other calendar systems it may differ.
- [Temporal.PlainDateTime.prototype.nanosecond](https://developer.mozilla.org/en-US/docs/Web/JavaScript/Reference/Global_Objects/Temporal/PlainDateTime/nanosecond)
  - : Returns an integer from 0 to 999 representing the nanosecond (10<sup>-9</sup> second) component of this time.
- [Temporal.PlainDateTime.prototype.second](https://developer.mozilla.org/en-US/docs/Web/JavaScript/Reference/Global_Objects/Temporal/PlainDateTime/second)
  - : Returns an integer from 0 to 59 representing the second component of this time.
- [Temporal.PlainDateTime.prototype.weekOfYear](https://developer.mozilla.org/en-US/docs/Web/JavaScript/Reference/Global_Objects/Temporal/PlainDateTime/weekOfYear)
  - : Returns a positive integer representing the 1-based week index in the [yearOfWeek](https://developer.mozilla.org/en-US/docs/Web/JavaScript/Reference/Global_Objects/Temporal/PlainDateTime/yearOfWeek) of this date, or `undefined` if the calendar does not have a well-defined week system. The first week of the year is `1`. [Calendar](Web-JavaScript-Reference-Global_Objects-Temporal--e81a5185fd.md)-dependent. Note that for ISO 8601, the first and last few days of the year may be attributed to the last week of the previous year or the first week of the next year.
- [Temporal.PlainDateTime.prototype.year](https://developer.mozilla.org/en-US/docs/Web/JavaScript/Reference/Global_Objects/Temporal/PlainDateTime/year)
  - : Returns an integer representing the number of years of this date relative to the start of a calendar-specific epoch year. [Calendar](Web-JavaScript-Reference-Global_Objects-Temporal--e81a5185fd.md)-dependent. Usually year 1 is either the first year of the latest era or the ISO 8601 year `0001`. If the epoch is in the middle of the year, that year will have the same value before and after the start date of the era.
- [Temporal.PlainDateTime.prototype.yearOfWeek](https://developer.mozilla.org/en-US/docs/Web/JavaScript/Reference/Global_Objects/Temporal/PlainDateTime/yearOfWeek)
  - : Returns an integer representing the year to be paired with the [weekOfYear](https://developer.mozilla.org/en-US/docs/Web/JavaScript/Reference/Global_Objects/Temporal/PlainDateTime/weekOfYear) of this date, or `undefined` if the calendar does not have a well-defined week system. [Calendar](Web-JavaScript-Reference-Global_Objects-Temporal--e81a5185fd.md)-dependent. Usually this is the year of the date, but for ISO 8601, the first and last few days of the year may be attributed to the last week of the previous year or the first week of the next year, causing the `yearOfWeek` to differ by 1.
- `Temporal.PlainDateTime.prototype[Symbol.toStringTag]`
  - : The initial value of the [`[Symbol.toStringTag]`](Web-JavaScript-Reference-Global_Objects-Symbol-toStringTag--37edc488fc.md) property is the string `"Temporal.PlainDateTime"`. This property is used in [Object.prototype.toString()](https://developer.mozilla.org/en-US/docs/Web/JavaScript/Reference/Global_Objects/Object/prototype/toString).

## Instance methods

- [Temporal.PlainDateTime.prototype.add()](Web-JavaScript-Reference-Global_Objects-Temporal-PlainDateTime-ad--8f4420e619.md)
  - : Returns a new `Temporal.PlainDateTime` object representing this date-time moved forward by a given duration (in a form convertible by [Temporal.Duration.from()](Web-JavaScript-Reference-Global_Objects-Temporal-Duration-from--cf48c60738.md)).
- [Temporal.PlainDateTime.prototype.equals()](https://developer.mozilla.org/en-US/docs/Web/JavaScript/Reference/Global_Objects/Temporal/PlainDateTime/equals)
  - : Returns `true` if this date-time is equivalent in value to another date-time (in a form convertible by [Temporal.PlainDateTime.from()](Web-JavaScript-Reference-Global_Objects-Temporal-PlainDateTime-fr--ffd2c59b38.md)), and `false` otherwise. They are compared both by their date and time values and their calendars, so two date-times from different calendars may be considered equal by [Temporal.PlainDateTime.compare()](Web-JavaScript-Reference-Global_Objects-Temporal-PlainDateTime-co--03fbb92964.md) but not by `equals()`.
- [Temporal.PlainDateTime.prototype.round()](Web-JavaScript-Reference-Global_Objects-Temporal-PlainDateTime-ro--527c70f96f.md)
  - : Returns a new `Temporal.PlainDateTime` object representing this date-time rounded to the given unit.
- [Temporal.PlainDateTime.prototype.since()](Web-JavaScript-Reference-Global_Objects-Temporal-PlainDateTime-si--8481a76e5a.md)
  - : Returns a new [Temporal.Duration](Web-JavaScript-Reference-Global_Objects-Temporal-Duration--95e3caaa8f.md) object representing the duration from another date-time (in a form convertible by [Temporal.PlainDateTime.from()](Web-JavaScript-Reference-Global_Objects-Temporal-PlainDateTime-fr--ffd2c59b38.md)) to this date-time. The duration is positive if the other date-time is before this date-time, and negative if after.
- [Temporal.PlainDateTime.prototype.subtract()](Web-JavaScript-Reference-Global_Objects-Temporal-PlainDateTime-su--c389bf6f64.md)
  - : Returns a new `Temporal.PlainDateTime` object representing this date-time moved backward by a given duration (in a form convertible by [Temporal.Duration.from()](Web-JavaScript-Reference-Global_Objects-Temporal-Duration-from--cf48c60738.md)).
- [Temporal.PlainDateTime.prototype.toJSON()](Web-JavaScript-Reference-Global_Objects-Temporal-PlainDateTime-to--df48d6939b.md)
  - : Returns a string representing this date-time in the same [RFC 9557 format](#rfc_9557_format) as calling [toString()](Web-JavaScript-Reference-Global_Objects-Temporal-PlainDateTime-to--7cab64c888.md). Intended to be implicitly called by [JSON.stringify()](Web-JavaScript-Reference-Global_Objects-JSON-stringify--ccf30de23e.md).
- [Temporal.PlainDateTime.prototype.toLocaleString()](Web-JavaScript-Reference-Global_Objects-Temporal-PlainDateTime-to--5afa256180.md)
  - : Returns a string with a language-sensitive representation of this date-time.
- [Temporal.PlainDateTime.prototype.toPlainDate()](https://developer.mozilla.org/en-US/docs/Web/JavaScript/Reference/Global_Objects/Temporal/PlainDateTime/toPlainDate)
  - : Returns a new [Temporal.PlainDate](Web-JavaScript-Reference-Global_Objects-Temporal-PlainDate--1f5897ab8a.md) object representing the date part (year, month, day) of this date-time in the same calendar system.
- [Temporal.PlainDateTime.prototype.toPlainTime()](https://developer.mozilla.org/en-US/docs/Web/JavaScript/Reference/Global_Objects/Temporal/PlainDateTime/toPlainTime)
  - : Returns a new [Temporal.PlainTime](Web-JavaScript-Reference-Global_Objects-Temporal-PlainTime--0ec99845fd.md) object representing the time part (hour, minute, second, and subsecond components) of this date-time.
- [Temporal.PlainDateTime.prototype.toString()](Web-JavaScript-Reference-Global_Objects-Temporal-PlainDateTime-to--7cab64c888.md)
  - : Returns a string representing this date-time in the [RFC 9557 format](#rfc_9557_format).
- [Temporal.PlainDateTime.prototype.toZonedDateTime()](Web-JavaScript-Reference-Global_Objects-Temporal-PlainDateTime-to--31fa458702.md)
  - : Returns a new [Temporal.ZonedDateTime](Web-JavaScript-Reference-Global_Objects-Temporal-ZonedDateTime--d4f5d3050d.md) instance representing the same date-time as this plain date-time, but in the specified time zone.
- [Temporal.PlainDateTime.prototype.until()](Web-JavaScript-Reference-Global_Objects-Temporal-PlainDateTime-un--2f8dde7cd3.md)
  - : Returns a new [Temporal.Duration](Web-JavaScript-Reference-Global_Objects-Temporal-Duration--95e3caaa8f.md) object representing the duration from this date-time to another date-time (in a form convertible by [Temporal.PlainDateTime.from()](Web-JavaScript-Reference-Global_Objects-Temporal-PlainDateTime-fr--ffd2c59b38.md)). The duration is positive if the other date-time is after this date-time, and negative if before.
- [Temporal.PlainDateTime.prototype.valueOf()](Web-JavaScript-Reference-Global_Objects-Temporal-PlainDateTime-va--ecdf6e19ef.md)
  - : Throws a [TypeError](Web-JavaScript-Reference-Global_Objects-TypeError--6d994e6ace.md), which prevents `Temporal.PlainDateTime` instances from being [implicitly converted to primitives](Web-JavaScript-Guide-Data_structures--9be14f31a3.md) when used in arithmetic or comparison operations.
- [Temporal.PlainDateTime.prototype.with()](Web-JavaScript-Reference-Global_Objects-Temporal-PlainDateTime-wi--04615964e0.md)
  - : Returns a new `Temporal.PlainDateTime` object representing this date-time with some fields replaced by new values.
- [Temporal.PlainDateTime.prototype.withCalendar()](https://developer.mozilla.org/en-US/docs/Web/JavaScript/Reference/Global_Objects/Temporal/PlainDateTime/withCalendar)
  - : Returns a new `Temporal.PlainDateTime` object representing this date-time interpreted in the new calendar system.
- [Temporal.PlainDateTime.prototype.withPlainTime()](https://developer.mozilla.org/en-US/docs/Web/JavaScript/Reference/Global_Objects/Temporal/PlainDateTime/withPlainTime)
  - : Returns a new `Temporal.PlainDateTime` object representing this date-time with the time part entirely replaced by the new time (in a form convertible by [Temporal.PlainTime.from()](Web-JavaScript-Reference-Global_Objects-Temporal-PlainTime-from--792bbb77d4.md)).

## Specifications

[Specification links — open upstream](https://developer.mozilla.org/en-US/docs/Web/JavaScript/Reference/Global_Objects/Temporal/PlainDateTime)

## Browser compatibility

[Browser compatibility table — open upstream](https://developer.mozilla.org/en-US/docs/Web/JavaScript/Reference/Global_Objects/Temporal/PlainDateTime)

## See also

- [Temporal](Web-JavaScript-Reference-Global_Objects-Temporal--e81a5185fd.md)
- [Temporal.Duration](Web-JavaScript-Reference-Global_Objects-Temporal-Duration--95e3caaa8f.md)
- [Temporal.PlainDate](Web-JavaScript-Reference-Global_Objects-Temporal-PlainDate--1f5897ab8a.md)
- [Temporal.PlainTime](Web-JavaScript-Reference-Global_Objects-Temporal-PlainTime--0ec99845fd.md)
- [Temporal.ZonedDateTime](Web-JavaScript-Reference-Global_Objects-Temporal-ZonedDateTime--d4f5d3050d.md)
