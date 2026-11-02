---
title: MDN — Temporal.PlainMonthDay
date: '2026-10-24'
tags:
- research
- studio-knowledge
- mdn
type: imported-reference
source_url: https://developer.mozilla.org/en-US/docs/Web/JavaScript/Reference/Global_Objects/Temporal/PlainMonthDay
source_revision: c6a89971a820ca6b76479a7ffc1b32c09aae2415
source_sha256: d94cf5aeb9e0813176913dcb0eb7c42e2ae84e5e2a235a3c04006c6e1818cad7
review_status: automatically-converted; not individually manually studied
implementation_status: examples not executed
license: CC-BY-SA-2.5 prose; code terms depend on original date
platform: Web APIs and studio tooling; not Roblox APIs
source_prose_words: 906
---

# MDN — Temporal.PlainMonthDay

Related: [Topic index](INDEX.md) · [Scope and conversion guide](../READ%20ME.md) · [JavaScript data types and data structures](Web-JavaScript-Guide-Data_structures--9be14f31a3.md) · [Intl.supportedValuesOf()](Web-JavaScript-Reference-Global_Objects-Intl-supportedValuesOf--821e711428.md) · [JSON.stringify()](Web-JavaScript-Reference-Global_Objects-JSON-stringify--ccf30de23e.md) · [Object.prototype.constructor](Web-JavaScript-Reference-Global_Objects-Object-constructor--1d621e169f.md) · [Symbol.toStringTag](Web-JavaScript-Reference-Global_Objects-Symbol-toStringTag--37edc488fc.md) · [Temporal](Web-JavaScript-Reference-Global_Objects-Temporal--e81a5185fd.md)

> **Evidence:** licensed primary reference, automatically converted from a pinned source. Not a manual study or a tested SMASH implementation. Web-specific syntax must not be pasted into Luau.

## Attribution and scope

Original authors: **MDN contributors**. [Canonical page](https://developer.mozilla.org/en-US/docs/Web/JavaScript/Reference/Global_Objects/Temporal/PlainMonthDay) · [Pinned source](https://github.com/mdn/content/blob/c6a89971a820ca6b76479a7ffc1b32c09aae2415/files/en-us/web/javascript/reference/global_objects/temporal/plainmonthday/index.md) · [Contributor history](https://github.com/mdn/content/commits/c6a89971a820ca6b76479a7ffc1b32c09aae2415/files/en-us/web/javascript/reference/global_objects/temporal/plainmonthday/index.md).

Prose and this converted prose derivative: [CC BY-SA 2.5](https://creativecommons.org/licenses/by-sa/2.5/). Code examples have date-dependent CC0 or MIT terms; [complete upstream license](../Records/MDN-LICENSE.txt). Changes: local navigation, provenance metadata, template fallbacks and linked rather than copied media. Dynamic compatibility tables and executable samples are not bundled.

- page-type: `javascript-class`
- browser-compat: `javascript.builtins.Temporal.PlainMonthDay`

## Reference text

The **`Temporal.PlainMonthDay`** object represents the month and day of a calendar date, without a year or time zone; for example, an event on a calendar that recurs every year and happens during the whole day. It is fundamentally represented as an ISO 8601 calendar date, with year, month, and day fields, and an associated calendar system. The year is used to disambiguate the month-day in non-ISO calendar systems.

## Description

A `PlainMonthDay` is essentially the month-day part of a [Temporal.PlainDate](Web-JavaScript-Reference-Global_Objects-Temporal-PlainDate--1f5897ab8a.md) object, without the year. Because the meaning of a month-day can change from year to year (for example, whether it exists, or what the month-day of the next day is), this object doesn't provide much functionality on its own, such as comparison, addition, or subtraction. It doesn't even have a [month](Web-JavaScript-Reference-Global_Objects-Temporal-PlainDate-month--19d41adc85.md) property, because the month index is not meaningful without a year (for example, two months from two years with the same index can have different names in the case of leap months).

### RFC 9557 format

`PlainMonthDay` objects can be serialized and parsed using the [RFC 9557](https://datatracker.ietf.org/doc/html/rfc9557) format, an extension to the [ISO 8601 / RFC 3339](https://datatracker.ietf.org/doc/html/rfc3339) format. The string has the following form (spaces are only for readability and should not be present in the actual string):

```plain
YYYY-MM-DD [u-ca=calendar_id]
```

- `YYYY` *[optional]*
  - : Either a four-digit number, or a six-digit number with a `+` or `-` sign. It is required for non-ISO calendars, and optional otherwise. If omitted, you can either replace `YYYY-` with `--` (so the string looks like `--MM-DD` or `--MMDD`), or omit the `YYYY-` part entirely (so the string looks like `MM-DD` or `MMDD`). Note that the reference year actually stored may be different from the one you provide, but the represented month-day is the same. See [Temporal.PlainMonthDay.from()](Web-JavaScript-Reference-Global_Objects-Temporal-PlainMonthDay-fr--81e46f3204.md) for more information.
- `MM`
  - : A two-digit number from `01` to `12`.
- `DD`
  - : A two-digit number from `01` to `31`. The `YYYY`, `MM`, and `DD` components can be separated by `-` or nothing.
- `[u-ca=calendar_id]` *[optional]*
  - : Replace `calendar_id` with the calendar to use. See [`Intl.supportedValuesOf()`](Web-JavaScript-Reference-Global_Objects-Intl-supportedValuesOf--821e711428.md) for a list of commonly supported calendar types. Defaults to `[u-ca=iso8601]`. May have a _critical flag_ by prefixing the key with `!`: e.g., `[!u-ca=iso8601]`. This flag generally tells other systems that it cannot be ignored if they don't support it. The `Temporal` parser will throw an error if the annotations contain two or more calendar annotations and one of them is critical. Note that the `YYYY-MM-DD` is always interpreted as an ISO 8601 calendar date and then converted to the specified calendar.

As an input, you may optionally include the time, offset, and time zone identifier, in the same format as [`PlainDateTime`](Web-JavaScript-Reference-Global_Objects-Temporal-PlainDateTime--6561d8d7ee.md), but they will be ignored. Other annotations in the `[key=value]` format are also ignored, and they must not have the critical flag.

When serializing, you can configure whether to display the calendar ID, and whether to add a critical flag for it.

## Constructor

- [Temporal.PlainMonthDay()](Web-JavaScript-Reference-Global_Objects-Temporal-PlainMonthDay-Pl--3f28a34c9f.md)
  - : Creates a new `Temporal.PlainMonthDay` object by directly supplying the underlying data.

## Static methods

- [Temporal.PlainMonthDay.from()](Web-JavaScript-Reference-Global_Objects-Temporal-PlainMonthDay-fr--81e46f3204.md)
  - : Creates a new `Temporal.PlainMonthDay` object from another `Temporal.PlainMonthDay` object, an object with month and day properties, or an [RFC 9557](#rfc_9557_format) string.

## Instance properties

These properties are defined on `Temporal.PlainMonthDay.prototype` and shared by all `Temporal.PlainMonthDay` instances.

- [Temporal.PlainMonthDay.prototype.calendarId](https://developer.mozilla.org/en-US/docs/Web/JavaScript/Reference/Global_Objects/Temporal/PlainMonthDay/calendarId)
  - : Returns a string representing the [calendar](Web-JavaScript-Reference-Global_Objects-Temporal--e81a5185fd.md) used to interpret the internal ISO 8601 date.
- [Temporal.PlainMonthDay.prototype.constructor](Web-JavaScript-Reference-Global_Objects-Object-constructor--1d621e169f.md)
  - : The constructor function that created the instance object. For `Temporal.PlainMonthDay` instances, the initial value is the [Temporal.PlainMonthDay()](Web-JavaScript-Reference-Global_Objects-Temporal-PlainMonthDay-Pl--3f28a34c9f.md) constructor.
- [Temporal.PlainMonthDay.prototype.day](Web-JavaScript-Reference-Global_Objects-Temporal-PlainMonthDay-da--c452775c49.md)
  - : Returns a positive integer representing the 1-based day index in the month of this date, which is the same day number you would see on a calendar. [Calendar](Web-JavaScript-Reference-Global_Objects-Temporal--e81a5185fd.md)-dependent. Generally starts at 1 and is continuous, but not always.
- [Temporal.PlainMonthDay.prototype.monthCode](Web-JavaScript-Reference-Global_Objects-Temporal-PlainMonthDay-mo--e319b23993.md)
  - : Returns a calendar-specific string representing the month of this date. [Calendar](Web-JavaScript-Reference-Global_Objects-Temporal--e81a5185fd.md)-dependent. Usually it is `M` plus a two-digit month number. For leap months, it is the previous month's code followed by `L`. If the leap month is the first month of the year, the code is `M00L`.
- `Temporal.PlainMonthDay.prototype[Symbol.toStringTag]`
  - : The initial value of the [`[Symbol.toStringTag]`](Web-JavaScript-Reference-Global_Objects-Symbol-toStringTag--37edc488fc.md) property is the string `"Temporal.PlainMonthDay"`. This property is used in [Object.prototype.toString()](https://developer.mozilla.org/en-US/docs/Web/JavaScript/Reference/Global_Objects/Object/prototype/toString).

## Instance methods

- [Temporal.PlainMonthDay.prototype.equals()](Web-JavaScript-Reference-Global_Objects-Temporal-PlainMonthDay-eq--9237111685.md)
  - : Returns `true` if this month-day is equivalent in value to another month-day (in a form convertible by [Temporal.PlainMonthDay.from()](Web-JavaScript-Reference-Global_Objects-Temporal-PlainMonthDay-fr--81e46f3204.md)), and `false` otherwise. They are compared both by their date values and their calendars.
- [Temporal.PlainMonthDay.prototype.toJSON()](Web-JavaScript-Reference-Global_Objects-Temporal-PlainMonthDay-to--953937258f.md)
  - : Returns a string representing this month-day in the same [RFC 9557 format](#rfc_9557_format) as calling [toString()](Web-JavaScript-Reference-Global_Objects-Temporal-PlainMonthDay-to--28833dd0d6.md). Intended to be implicitly called by [JSON.stringify()](Web-JavaScript-Reference-Global_Objects-JSON-stringify--ccf30de23e.md).
- [Temporal.PlainMonthDay.prototype.toLocaleString()](Web-JavaScript-Reference-Global_Objects-Temporal-PlainMonthDay-to--686ea8a641.md)
  - : Returns a string with a language-sensitive representation of this month-day.
- [Temporal.PlainMonthDay.prototype.toPlainDate()](Web-JavaScript-Reference-Global_Objects-Temporal-PlainMonthDay-to--fe911a9b54.md)
  - : Returns a new [Temporal.PlainDate](Web-JavaScript-Reference-Global_Objects-Temporal-PlainDate--1f5897ab8a.md) object representing this month-day and a supplied year in the same calendar system.
- [Temporal.PlainMonthDay.prototype.toString()](Web-JavaScript-Reference-Global_Objects-Temporal-PlainMonthDay-to--28833dd0d6.md)
  - : Returns a string representing this month-day in the [RFC 9557 format](#rfc_9557_format).
- [Temporal.PlainMonthDay.prototype.valueOf()](https://developer.mozilla.org/en-US/docs/Web/JavaScript/Reference/Global_Objects/Temporal/PlainMonthDay/valueOf)
  - : Throws a [TypeError](Web-JavaScript-Reference-Global_Objects-TypeError--6d994e6ace.md), which prevents `Temporal.PlainMonthDay` instances from being [implicitly converted to primitives](Web-JavaScript-Guide-Data_structures--9be14f31a3.md) when used in arithmetic or comparison operations.
- [Temporal.PlainMonthDay.prototype.with()](Web-JavaScript-Reference-Global_Objects-Temporal-PlainMonthDay-wi--b1f5337ef4.md)
  - : Returns a new `Temporal.PlainMonthDay` object representing this month-day with some fields replaced by new values.

## Examples

### Getting the next occurrence of a festival

```js
// Chinese New Years are on 1/1 in the Chinese calendar
const chineseNewYear = Temporal.PlainMonthDay.from({
  monthCode: "M01",
  day: 1,
  calendar: "chinese",
});
const currentYear = Temporal.Now.plainDateISO().withCalendar("chinese").year;
let nextCNY = chineseNewYear.toPlainDate({ year: currentYear });
if (Temporal.PlainDate.compare(nextCNY, Temporal.Now.plainDateISO()) <= 0) {
  nextCNY = nextCNY.add({ years: 1 });
}
console.log(
  `The next Chinese New Year is on ${nextCNY.withCalendar("iso8601").toLocaleString()}`,
);
```

## Specifications

[Specification links — open upstream](https://developer.mozilla.org/en-US/docs/Web/JavaScript/Reference/Global_Objects/Temporal/PlainMonthDay)

## Browser compatibility

[Browser compatibility table — open upstream](https://developer.mozilla.org/en-US/docs/Web/JavaScript/Reference/Global_Objects/Temporal/PlainMonthDay)

## See also

- [Temporal](Web-JavaScript-Reference-Global_Objects-Temporal--e81a5185fd.md)
- [Temporal.PlainDate](Web-JavaScript-Reference-Global_Objects-Temporal-PlainDate--1f5897ab8a.md)
- [Temporal.PlainYearMonth](Web-JavaScript-Reference-Global_Objects-Temporal-PlainYearMonth--23d756d1ee.md)
