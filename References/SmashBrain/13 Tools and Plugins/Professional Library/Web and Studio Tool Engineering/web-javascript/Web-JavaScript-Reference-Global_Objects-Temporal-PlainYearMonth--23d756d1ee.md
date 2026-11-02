---
title: MDN — Temporal.PlainYearMonth
date: '2026-10-24'
tags:
- research
- studio-knowledge
- mdn
type: imported-reference
source_url: https://developer.mozilla.org/en-US/docs/Web/JavaScript/Reference/Global_Objects/Temporal/PlainYearMonth
source_revision: c6a89971a820ca6b76479a7ffc1b32c09aae2415
source_sha256: 73d2f0473edd379b11fc9034e0ebfa5e96494bd3f4a8d7ef3c80a8e6009a8341
review_status: automatically-converted; not individually manually studied
implementation_status: examples not executed
license: CC-BY-SA-2.5 prose; code terms depend on original date
platform: Web APIs and studio tooling; not Roblox APIs
source_prose_words: 1372
---

# MDN — Temporal.PlainYearMonth

Related: [Topic index](INDEX.md) · [Scope and conversion guide](../READ%20ME.md) · [JavaScript data types and data structures](Web-JavaScript-Guide-Data_structures--9be14f31a3.md) · [Intl.supportedValuesOf()](Web-JavaScript-Reference-Global_Objects-Intl-supportedValuesOf--821e711428.md) · [JSON.stringify()](Web-JavaScript-Reference-Global_Objects-JSON-stringify--ccf30de23e.md) · [Object.prototype.constructor](Web-JavaScript-Reference-Global_Objects-Object-constructor--1d621e169f.md) · [Symbol.toStringTag](Web-JavaScript-Reference-Global_Objects-Symbol-toStringTag--37edc488fc.md) · [Temporal](Web-JavaScript-Reference-Global_Objects-Temporal--e81a5185fd.md)

> **Evidence:** licensed primary reference, automatically converted from a pinned source. Not a manual study or a tested SMASH implementation. Web-specific syntax must not be pasted into Luau.

## Attribution and scope

Original authors: **MDN contributors**. [Canonical page](https://developer.mozilla.org/en-US/docs/Web/JavaScript/Reference/Global_Objects/Temporal/PlainYearMonth) · [Pinned source](https://github.com/mdn/content/blob/c6a89971a820ca6b76479a7ffc1b32c09aae2415/files/en-us/web/javascript/reference/global_objects/temporal/plainyearmonth/index.md) · [Contributor history](https://github.com/mdn/content/commits/c6a89971a820ca6b76479a7ffc1b32c09aae2415/files/en-us/web/javascript/reference/global_objects/temporal/plainyearmonth/index.md).

Prose and this converted prose derivative: [CC BY-SA 2.5](https://creativecommons.org/licenses/by-sa/2.5/). Code examples have date-dependent CC0 or MIT terms; [complete upstream license](../Records/MDN-LICENSE.txt). Changes: local navigation, provenance metadata, template fallbacks and linked rather than copied media. Dynamic compatibility tables and executable samples are not bundled.

- page-type: `javascript-class`
- browser-compat: `javascript.builtins.Temporal.PlainYearMonth`

## Reference text

The **`Temporal.PlainYearMonth`** object represents the year and month of a calendar date, without a day or time zone; for example, an event on a calendar that happens during the whole month. It is fundamentally represented as an ISO 8601 calendar date, with year, month, and day fields, and an associated calendar system. The day is used to disambiguate the year-month in non-ISO calendar systems.

## Description

A `PlainYearMonth` is essentially the year-month part of a [Temporal.PlainDate](Web-JavaScript-Reference-Global_Objects-Temporal-PlainDate--1f5897ab8a.md) object, without the day.

### RFC 9557 format

`PlainYearMonth` objects can be serialized and parsed using the [RFC 9557](https://datatracker.ietf.org/doc/html/rfc9557) format, an extension to the [ISO 8601 / RFC 3339](https://datatracker.ietf.org/doc/html/rfc3339) format. The string has the following form (spaces are only for readability and should not be present in the actual string):

```plain
YYYY-MM-DD [u-ca=calendar_id]
```

- `YYYY`
  - : Either a four-digit number, or a six-digit number with a `+` or `-` sign.
- `MM`
  - : A two-digit number from `01` to `12`.
- `DD` *[optional]*
  - : A two-digit number from `01` to `31`. It is required for non-ISO calendars, and optional otherwise. If omitted, the string looks like `YYYY-MM` or `YYYYMM`. Note that the reference day actually stored may be different from the one you provide, but the represented year-month is the same. See [Temporal.PlainYearMonth.from()](Web-JavaScript-Reference-Global_Objects-Temporal-PlainYearMonth-f--0ca2d75849.md) for more information. The `YYYY`, `MM`, and `DD` components can be separated by `-` or nothing.
- `[u-ca=calendar_id]` *[optional]*
  - : Replace `calendar_id` with the calendar to use. See [`Intl.supportedValuesOf()`](Web-JavaScript-Reference-Global_Objects-Intl-supportedValuesOf--821e711428.md) for a list of commonly supported calendar types. Defaults to `[u-ca=iso8601]`. May have a _critical flag_ by prefixing the key with `!`: e.g., `[!u-ca=iso8601]`. This flag generally tells other systems that it cannot be ignored if they don't support it. The `Temporal` parser will throw an error if the annotations contain two or more calendar annotations and one of them is critical. Note that the `YYYY-MM-DD` is always interpreted as an ISO 8601 calendar date and then converted to the specified calendar.

As an input, you may optionally include the time, offset, and time zone identifier, in the same format as [`PlainDateTime`](Web-JavaScript-Reference-Global_Objects-Temporal-PlainDateTime--6561d8d7ee.md), but they will be ignored. Other annotations in the `[key=value]` format are also ignored, and they must not have the critical flag.

When serializing, you can configure whether to display the calendar ID, and whether to add a critical flag for it.

## Constructor

- [Temporal.PlainYearMonth()](Web-JavaScript-Reference-Global_Objects-Temporal-PlainYearMonth-P--31d8adf4d9.md)
  - : Creates a new `Temporal.PlainYearMonth` object by directly supplying the underlying data.

## Static methods

- [Temporal.PlainYearMonth.compare()](Web-JavaScript-Reference-Global_Objects-Temporal-PlainYearMonth-c--b5791cf170.md)
  - : Returns a number (-1, 0, or 1) indicating whether the first year-month comes before, is the same as, or comes after the second year-month. Equivalent to comparing their underlying ISO 8601 dates. Two year-months from different calendars may be considered equal if they start on the same ISO date.
- [Temporal.PlainYearMonth.from()](Web-JavaScript-Reference-Global_Objects-Temporal-PlainYearMonth-f--0ca2d75849.md)
  - : Creates a new `Temporal.PlainYearMonth` object from another `Temporal.PlainYearMonth` object, an object with year and month properties, or an [RFC 9557](#rfc_9557_format) string.

## Instance properties

These properties are defined on `Temporal.PlainYearMonth.prototype` and shared by all `Temporal.PlainYearMonth` instances.

- [Temporal.PlainYearMonth.prototype.calendarId](https://developer.mozilla.org/en-US/docs/Web/JavaScript/Reference/Global_Objects/Temporal/PlainYearMonth/calendarId)
  - : Returns a string representing the [calendar](Web-JavaScript-Reference-Global_Objects-Temporal--e81a5185fd.md) used to interpret the internal ISO 8601 date.
- [Temporal.PlainYearMonth.prototype.constructor](Web-JavaScript-Reference-Global_Objects-Object-constructor--1d621e169f.md)
  - : The constructor function that created the instance object. For `Temporal.PlainYearMonth` instances, the initial value is the [Temporal.PlainYearMonth()](Web-JavaScript-Reference-Global_Objects-Temporal-PlainYearMonth-P--31d8adf4d9.md) constructor.
- [Temporal.PlainYearMonth.prototype.daysInMonth](https://developer.mozilla.org/en-US/docs/Web/JavaScript/Reference/Global_Objects/Temporal/PlainYearMonth/daysInMonth)
  - : Returns a positive integer representing the number of days in the month of this date. [Calendar](Web-JavaScript-Reference-Global_Objects-Temporal--e81a5185fd.md)-dependent.
- [Temporal.PlainYearMonth.prototype.daysInYear](https://developer.mozilla.org/en-US/docs/Web/JavaScript/Reference/Global_Objects/Temporal/PlainYearMonth/daysInYear)
  - : Returns a positive integer representing the number of days in the year of this date. [Calendar](Web-JavaScript-Reference-Global_Objects-Temporal--e81a5185fd.md)-dependent. For the ISO 8601 calendar, this is 365, or 366 in a leap year.
- [Temporal.PlainYearMonth.prototype.era](https://developer.mozilla.org/en-US/docs/Web/JavaScript/Reference/Global_Objects/Temporal/PlainYearMonth/era)
  - : Returns a calendar-specific lowercase string representing the era of this year-month, or `undefined` if the calendar does not use eras (e.g., ISO 8601). `era` and `eraYear` together uniquely identify a year in a calendar, in the same way that `year` does. [Calendar](Web-JavaScript-Reference-Global_Objects-Temporal--e81a5185fd.md)-dependent. For Gregorian, it is either `"ce"` or `"bce"`.
- [Temporal.PlainYearMonth.prototype.eraYear](https://developer.mozilla.org/en-US/docs/Web/JavaScript/Reference/Global_Objects/Temporal/PlainYearMonth/eraYear)
  - : Returns a non-negative integer representing the year of this year-month within the era, or `undefined` if the calendar does not use eras (e.g., ISO 8601). The year index usually starts from 1 (more common) or 0, and years in an era can decrease with time (e.g., Gregorian BCE). `era` and `eraYear` together uniquely identify a year in a calendar, in the same way that `year` does. [Calendar](Web-JavaScript-Reference-Global_Objects-Temporal--e81a5185fd.md)-dependent.
- [Temporal.PlainYearMonth.prototype.inLeapYear](https://developer.mozilla.org/en-US/docs/Web/JavaScript/Reference/Global_Objects/Temporal/PlainYearMonth/inLeapYear)
  - : Returns a boolean indicating whether this year-month is in a leap year. A leap year is a year that has more days (due to a leap day or leap month) than a common year. [Calendar](Web-JavaScript-Reference-Global_Objects-Temporal--e81a5185fd.md)-dependent.
- [Temporal.PlainYearMonth.prototype.month](https://developer.mozilla.org/en-US/docs/Web/JavaScript/Reference/Global_Objects/Temporal/PlainYearMonth/month)
  - : Returns a positive integer representing the 1-based month index in the year of this year-month. The first month of this year is `1`, and the last month is the [monthsInYear](https://developer.mozilla.org/en-US/docs/Web/JavaScript/Reference/Global_Objects/Temporal/PlainYearMonth/monthsInYear). [Calendar](Web-JavaScript-Reference-Global_Objects-Temporal--e81a5185fd.md)-dependent. Note that unlike [Date.prototype.getMonth()](https://developer.mozilla.org/en-US/docs/Web/JavaScript/Reference/Global_Objects/Date/prototype/getMonth), the index is 1-based. If the calendar has leap months, then the month with the same [monthCode](Web-JavaScript-Reference-Global_Objects-Temporal-PlainDate-monthC--5d1debf8d1.md) may have different `month` indexes for different years.
- [Temporal.PlainYearMonth.prototype.monthCode](https://developer.mozilla.org/en-US/docs/Web/JavaScript/Reference/Global_Objects/Temporal/PlainYearMonth/monthCode)
  - : Returns a calendar-specific string representing the month of this year-month. [Calendar](Web-JavaScript-Reference-Global_Objects-Temporal--e81a5185fd.md)-dependent. Usually it is `M` plus a two-digit month number. For leap months, it is the previous month's code followed by `L`. If the leap month is the first month of the year, the code is `M00L`.
- [Temporal.PlainYearMonth.prototype.monthsInYear](https://developer.mozilla.org/en-US/docs/Web/JavaScript/Reference/Global_Objects/Temporal/PlainYearMonth/monthsInYear)
  - : Returns a positive integer representing the number of months in the year of this date. [Calendar](Web-JavaScript-Reference-Global_Objects-Temporal--e81a5185fd.md)-dependent. For the ISO 8601 calendar, this is always 12, but in other calendar systems it may differ.
- [Temporal.PlainYearMonth.prototype.year](https://developer.mozilla.org/en-US/docs/Web/JavaScript/Reference/Global_Objects/Temporal/PlainYearMonth/year)
  - : Returns an integer representing the number of years of this year-month relative to the start of a calendar-specific epoch year. [Calendar](Web-JavaScript-Reference-Global_Objects-Temporal--e81a5185fd.md)-dependent. Usually year 1 is either the first year of the latest era or the ISO 8601 year `0001`. If the epoch is in the middle of the year, that year will have the same value before and after the start date of the era.
- `Temporal.PlainYearMonth.prototype[Symbol.toStringTag]`
  - : The initial value of the [`[Symbol.toStringTag]`](Web-JavaScript-Reference-Global_Objects-Symbol-toStringTag--37edc488fc.md) property is the string `"Temporal.PlainYearMonth"`. This property is used in [Object.prototype.toString()](https://developer.mozilla.org/en-US/docs/Web/JavaScript/Reference/Global_Objects/Object/prototype/toString).

## Instance methods

- [Temporal.PlainYearMonth.prototype.add()](Web-JavaScript-Reference-Global_Objects-Temporal-PlainYearMonth-a--f04eeede1d.md)
  - : Returns a new `Temporal.PlainYearMonth` object representing this year-month moved forward by a given duration (in a form convertible by [Temporal.Duration.from()](Web-JavaScript-Reference-Global_Objects-Temporal-Duration-from--cf48c60738.md)).
- [Temporal.PlainYearMonth.prototype.equals()](Web-JavaScript-Reference-Global_Objects-Temporal-PlainYearMonth-e--f8e0c1efc4.md)
  - : Returns `true` if this year-month is equivalent in value to another year-month (in a form convertible by [Temporal.PlainYearMonth.from()](Web-JavaScript-Reference-Global_Objects-Temporal-PlainYearMonth-f--0ca2d75849.md)), and `false` otherwise. They are compared both by their underlying ISO date values and their calendars, so two year-months from different calendars may be considered equal by [Temporal.PlainYearMonth.compare()](Web-JavaScript-Reference-Global_Objects-Temporal-PlainYearMonth-c--b5791cf170.md) but not by `equals()`.
- [Temporal.PlainYearMonth.prototype.since()](Web-JavaScript-Reference-Global_Objects-Temporal-PlainYearMonth-s--fcfaca8f4a.md)
  - : Returns a new [Temporal.Duration](Web-JavaScript-Reference-Global_Objects-Temporal-Duration--95e3caaa8f.md) object representing the duration from another year-month (in a form convertible by [Temporal.PlainYearMonth.from()](Web-JavaScript-Reference-Global_Objects-Temporal-PlainYearMonth-f--0ca2d75849.md)) to this year-month. The duration is positive if the other month is before this month, and negative if after.
- [Temporal.PlainYearMonth.prototype.subtract()](Web-JavaScript-Reference-Global_Objects-Temporal-PlainYearMonth-s--6b2ed67f99.md)
  - : Returns a new `Temporal.PlainYearMonth` object representing this year-month moved backward by a given duration (in a form convertible by [Temporal.Duration.from()](Web-JavaScript-Reference-Global_Objects-Temporal-Duration-from--cf48c60738.md)).
- [Temporal.PlainYearMonth.prototype.toJSON()](Web-JavaScript-Reference-Global_Objects-Temporal-PlainYearMonth-t--3decfad890.md)
  - : Returns a string representing this year-month in the same [RFC 9557 format](#rfc_9557_format) as calling [toString()](Web-JavaScript-Reference-Global_Objects-Temporal-PlainYearMonth-t--18df557672.md). Intended to be implicitly called by [JSON.stringify()](Web-JavaScript-Reference-Global_Objects-JSON-stringify--ccf30de23e.md).
- [Temporal.PlainYearMonth.prototype.toLocaleString()](Web-JavaScript-Reference-Global_Objects-Temporal-PlainYearMonth-t--fcb290f1a5.md)
  - : Returns a string with a language-sensitive representation of this year-month.
- [Temporal.PlainYearMonth.prototype.toPlainDate()](https://developer.mozilla.org/en-US/docs/Web/JavaScript/Reference/Global_Objects/Temporal/PlainYearMonth/toPlainDate)
  - : Returns a new [Temporal.PlainDate](Web-JavaScript-Reference-Global_Objects-Temporal-PlainDate--1f5897ab8a.md) object representing this year-month and a supplied day in the same calendar system.
- [Temporal.PlainYearMonth.prototype.toString()](Web-JavaScript-Reference-Global_Objects-Temporal-PlainYearMonth-t--18df557672.md)
  - : Returns a string representing this year-month in the [RFC 9557 format](#rfc_9557_format).
- [Temporal.PlainYearMonth.prototype.until()](Web-JavaScript-Reference-Global_Objects-Temporal-PlainYearMonth-u--fc4382cf5b.md)
  - : Returns a new [Temporal.Duration](Web-JavaScript-Reference-Global_Objects-Temporal-Duration--95e3caaa8f.md) object representing the duration from this year-month to another year-month (in a form convertible by [Temporal.PlainYearMonth.from()](Web-JavaScript-Reference-Global_Objects-Temporal-PlainYearMonth-f--0ca2d75849.md)). The duration is positive if the other month is after this month, and negative if before.
- [Temporal.PlainYearMonth.prototype.valueOf()](Web-JavaScript-Reference-Global_Objects-Temporal-PlainYearMonth-v--f047144383.md)
  - : Throws a [TypeError](Web-JavaScript-Reference-Global_Objects-TypeError--6d994e6ace.md), which prevents `Temporal.PlainYearMonth` instances from being [implicitly converted to primitives](Web-JavaScript-Guide-Data_structures--9be14f31a3.md) when used in arithmetic or comparison operations.
- [Temporal.PlainYearMonth.prototype.with()](Web-JavaScript-Reference-Global_Objects-Temporal-PlainYearMonth-w--e1b9c33254.md)
  - : Returns a new `Temporal.PlainYearMonth` object representing this year-month with some fields replaced by new values.

## Specifications

[Specification links — open upstream](https://developer.mozilla.org/en-US/docs/Web/JavaScript/Reference/Global_Objects/Temporal/PlainYearMonth)

## Browser compatibility

[Browser compatibility table — open upstream](https://developer.mozilla.org/en-US/docs/Web/JavaScript/Reference/Global_Objects/Temporal/PlainYearMonth)

## See also

- [Temporal](Web-JavaScript-Reference-Global_Objects-Temporal--e81a5185fd.md)
- [Temporal.PlainDate](Web-JavaScript-Reference-Global_Objects-Temporal-PlainDate--1f5897ab8a.md)
- [Temporal.PlainMonthDay](Web-JavaScript-Reference-Global_Objects-Temporal-PlainMonthDay--5da041b42c.md)
