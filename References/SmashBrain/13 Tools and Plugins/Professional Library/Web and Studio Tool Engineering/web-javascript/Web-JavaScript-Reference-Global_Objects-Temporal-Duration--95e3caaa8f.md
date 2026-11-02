---
title: MDN — Temporal.Duration
date: '2026-10-24'
tags:
- research
- studio-knowledge
- mdn
type: imported-reference
source_url: https://developer.mozilla.org/en-US/docs/Web/JavaScript/Reference/Global_Objects/Temporal/Duration
source_revision: c6a89971a820ca6b76479a7ffc1b32c09aae2415
source_sha256: 6752480db250c3e218c8d00d17307acd6dfd65d71c16c74dc9350036b9088a39
review_status: automatically-converted; not individually manually studied
implementation_status: examples not executed
license: CC-BY-SA-2.5 prose; code terms depend on original date
platform: Web APIs and studio tooling; not Roblox APIs
source_prose_words: 1685
---

# MDN — Temporal.Duration

Related: [Topic index](INDEX.md) · [Scope and conversion guide](../READ%20ME.md) · [JavaScript data types and data structures](Web-JavaScript-Guide-Data_structures--9be14f31a3.md) · [Intl.DurationFormat](Web-JavaScript-Reference-Global_Objects-Intl-DurationFormat--97542aa8f3.md) · [JSON.stringify()](Web-JavaScript-Reference-Global_Objects-JSON-stringify--ccf30de23e.md) · [Object.prototype.constructor](Web-JavaScript-Reference-Global_Objects-Object-constructor--1d621e169f.md) · [Symbol.toStringTag](Web-JavaScript-Reference-Global_Objects-Symbol-toStringTag--37edc488fc.md) · [Temporal](Web-JavaScript-Reference-Global_Objects-Temporal--e81a5185fd.md)

> **Evidence:** licensed primary reference, automatically converted from a pinned source. Not a manual study or a tested SMASH implementation. Web-specific syntax must not be pasted into Luau.

## Attribution and scope

Original authors: **MDN contributors**. [Canonical page](https://developer.mozilla.org/en-US/docs/Web/JavaScript/Reference/Global_Objects/Temporal/Duration) · [Pinned source](https://github.com/mdn/content/blob/c6a89971a820ca6b76479a7ffc1b32c09aae2415/files/en-us/web/javascript/reference/global_objects/temporal/duration/index.md) · [Contributor history](https://github.com/mdn/content/commits/c6a89971a820ca6b76479a7ffc1b32c09aae2415/files/en-us/web/javascript/reference/global_objects/temporal/duration/index.md).

Prose and this converted prose derivative: [CC BY-SA 2.5](https://creativecommons.org/licenses/by-sa/2.5/). Code examples have date-dependent CC0 or MIT terms; [complete upstream license](../Records/MDN-LICENSE.txt). Changes: local navigation, provenance metadata, template fallbacks and linked rather than copied media. Dynamic compatibility tables and executable samples are not bundled.

- page-type: `javascript-class`
- browser-compat: `javascript.builtins.Temporal.Duration`

## Reference text

The **`Temporal.Duration`** object represents a difference between two time points, which can be used in date/time arithmetic. It is fundamentally represented as a combination of years, months, weeks, days, hours, minutes, seconds, milliseconds, microseconds, and nanoseconds values.

## Description

### ISO 8601 duration format

`Duration` objects can be serialized and parsed using the [ISO 8601 duration format](https://en.wikipedia.org/wiki/ISO_8601#Durations) (with some extensions specified by ECMAScript). The string has the following form (spaces are only for readability and should not be present in the actual string):

```plain
±P nY nM nW nD T nH nM nS
```

- `±` *[optional]*
  - : An optional sign character (`+` or `-`), which represents positive or negative duration. Default is positive.
- `P`
  - : A literal character `P` or `p` that stands for "period".
- `nY`, `nM`, `nW`, `nD`, `nH`, `nM`, `nS`
  - : A number followed by a literal character, which represents the number of years (`Y`), months (`M`), weeks (`W`), days (`D`), hours (`H`), minutes (`M`), or seconds (`S`), respectively. All except the last existing component must be an integer. The last component, if it is a time component (hours, minutes, or seconds), may have a fractional part of 1 to 9 digits, led by a dot or a comma, such as `PT0.0021S` or `PT1.1H`. Any zero components may be omitted, but at least one component should be present (even if it has value zero, in which case the duration is zero).
- `T`
  - : A literal character `T` or `t` that separates the date part from the time part, which should be present if and only if there's at least one component after it.

Here are some examples:

| ISO 8601           | Meaning                                                                  |
| ------------------ | ------------------------------------------------------------------------ |
| `P1Y1M1DT1H1M1.1S` | 1 year, 1 month, 1 day, 1 hour, 1 minute, 1 second, and 100 milliseconds |
| `P40D`             | 40 days                                                                  |
| `P1Y1D`            | 1 year and 1 day                                                         |
| `P3DT4H59M`        | 3 days, 4 hours and 59 minutes                                           |
| `PT2H30M`          | 2 hours and 30 minutes                                                   |
| `P1M`              | 1 month                                                                  |
| `PT1M`             | 1 minute                                                                 |
| `PT0.0021S`        | 2.1 milliseconds (2 milliseconds and 100 microseconds)                   |
| `PT0S`             | Zero (canonical representation)                                          |
| `P0D`              | Zero                                                                     |

> [!NOTE]
> According to the ISO 8601-1 standard, weeks are not allowed to appear together with any other units, and durations can only be positive. As extensions to the standard, ISO 8601-2, which Temporal uses, allows a sign character at the start of the string, and allows combining weeks with other units. Therefore, if your duration is serialized to a string like `P3W1D`, `+P1M`, or `-P1M`, note that other programs may not accept it.

When serializing, the output respects the stored components as much as possible, preserving [unbalanced](#duration_balancing) components. However, subsecond components are serialized as a single fractional second, so their precise values, if unbalanced may be lost. The plus sign is omitted for positive durations. The zero duration is always serialized as `PT0S`.

### Calendar durations

A _calendar duration_ is one that contains any of the [calendar](Web-JavaScript-Reference-Global_Objects-Temporal--e81a5185fd.md) units: weeks, months, and years. A non-calendar duration is portable and can participate in date/time arithmetic without any calendar information, because they unambiguously represent a fixed amount of time. However, a calendar duration is not portable because the number of days in a month or year depends on the calendar system and the reference time point. Therefore, attempting to perform any arithmetic operation on a calendar durations throws an error because durations don't keep track of a calendar themselves. For example, if we are in May of the Gregorian calendar, then "1 month" is "31 days", but if we are in April, then "1 month" becomes "30 days". To add or subtract calendar durations, you need to add them to dates instead:

```js
const dur1 = Temporal.Duration.from({ years: 1 });
const dur2 = Temporal.Duration.from({ months: 1 });

dur1.add(dur2); // RangeError: for calendar duration arithmetic, use date arithmetic relative to a starting point

const startingPoint = Temporal.PlainDate.from("2021-01-01"); // ISO 8601 calendar
startingPoint.add(dur1).add(dur2).since(startingPoint); // "P396D"
```

Other operations, `round()`, `total()`, and `compare()`, take a `relativeTo` option to provide the necessary calendar and reference time information. This option can be a [Temporal.PlainDate](Web-JavaScript-Reference-Global_Objects-Temporal-PlainDate--1f5897ab8a.md), [Temporal.PlainDateTime](Web-JavaScript-Reference-Global_Objects-Temporal-PlainDateTime--6561d8d7ee.md), [Temporal.ZonedDateTime](Web-JavaScript-Reference-Global_Objects-Temporal-ZonedDateTime--d4f5d3050d.md), or otherwise an object or string that's convertible using [Temporal.ZonedDateTime.from()](Web-JavaScript-Reference-Global_Objects-Temporal-ZonedDateTime-fr--95242fc1a2.md) (if the `timeZone` option is provided or the string contains time zone annotation) or [Temporal.PlainDate.from()](Web-JavaScript-Reference-Global_Objects-Temporal-PlainDate-from--01f18d98be.md).

Note that `days` to `hours` conversion is also technically ambiguous because the length of a day may vary due to offset changes, such as daylight saving time. You can provide a zoned `relativeTo` to account for these changes; otherwise 24-hour days are assumed.

### Duration balancing

There are many ways to represent the same duration: for example, "1 minute and 30 seconds" and "90 seconds" are equivalent. However, depending on the context, one representation may be more appropriate than the other. Therefore, generally, the `Duration` object preserves the input values as much as possible, so that when you format it, it will be displayed as you expect.

Each component of a duration has its optimal range; hours should be from 0 to 23, minutes from 0 to 59, and so on. When a component overflows its optimal range, the excess may be "carried" into the next larger component. To carry over, we need to answer the question of "how many X are in a Y?", which is a complicated question for [calendar units](#calendar_durations), so in this case a calendar is needed. Also note that by default, `days` are directly carried into `months`; the weeks unit is only carried into if explicitly requested. If we carry as much as possible, the eventual result where all components are within their optimal range is called a "balanced" duration. Unbalanced durations usually come in the "top-heavy" form, where the largest unit is unbalanced (e.g., "27 hours and 30 minutes"); other forms, such as "23 hours and 270 minutes", are rarely seen.

The [round()](Web-JavaScript-Reference-Global_Objects-Temporal-Duration-round--f442df937d.md) method always balances the duration into the "top-heavy" form, up to the `largestUnit` option. With a manual `largestUnit` option that's large enough, you can fully balance the duration. Similarly, the [add()](Web-JavaScript-Reference-Global_Objects-Temporal-Duration-add--4e3eb4a7f0.md) and [subtract()](Web-JavaScript-Reference-Global_Objects-Temporal-Duration-subtrac--06a52f8cba.md) methods balance the result duration to the largest unit of the input durations.

Note that because the ISO 8601 duration format represents subsecond components as one single fraction number, it is not possible to preserve unbalanced subsecond components during serialization using the default format. For example, "1000 milliseconds" is serialized as `"PT1S"`, and then deserialized as "1 second". If you need to preserve the subsecond components' magnitudes, you need to manually serialize it as a JSON object instead (because by default the [toJSON()](Web-JavaScript-Reference-Global_Objects-Temporal-Duration-toJSON--0720a63cf9.md) method serializes the duration in the ISO 8601 format).

### Duration sign

Because a duration is a difference between two time points, it can be positive, negative, or zero. For example, if you are displaying event times in relative time, then negative durations may represent events in the past, and positive durations for the future. In our representation using a combination of time components, the sign is stored within each component: a negative duration always has all components negative (or zero), and a positive duration always has all components positive (or zero). Constructing a duration with components of mixed signs is invalid and will be rejected by the constructor or the [with()](Web-JavaScript-Reference-Global_Objects-Temporal-Duration-with--695613b3ce.md) method. The `add()` and `subtract()` methods will balance the result duration to avoid mixed signs.

## Constructor

- [Temporal.Duration()](Web-JavaScript-Reference-Global_Objects-Temporal-Duration-Duratio--99e7aa07b5.md)
  - : Creates a new `Temporal.Duration` object by directly supplying the underlying data.

## Static methods

- [Temporal.Duration.compare()](Web-JavaScript-Reference-Global_Objects-Temporal-Duration-compare--d46667f02e.md)
  - : Returns a number (-1, 0, or 1) indicating whether the first duration is shorter, equal to, or longer than the second duration.
- [Temporal.Duration.from()](Web-JavaScript-Reference-Global_Objects-Temporal-Duration-from--cf48c60738.md)
  - : Creates a new `Temporal.Duration` object from another `Temporal.Duration` object, an object with duration properties, or an ISO 8601 string.

## Instance properties

These properties are defined on `Temporal.Duration.prototype` and shared by all `Temporal.Duration` instances.

- [Temporal.Duration.prototype.blank](https://developer.mozilla.org/en-US/docs/Web/JavaScript/Reference/Global_Objects/Temporal/Duration/blank)
  - : Returns a boolean that is `true` if this duration represents a zero duration, and `false` otherwise. Equivalent to `duration.sign === 0`.
- [Temporal.Duration.prototype.constructor](Web-JavaScript-Reference-Global_Objects-Object-constructor--1d621e169f.md)
  - : The constructor function that created the instance object. For `Temporal.Duration` instances, the initial value is the [Temporal.Duration()](Web-JavaScript-Reference-Global_Objects-Temporal-Duration-Duratio--99e7aa07b5.md) constructor.
- [Temporal.Duration.prototype.days](https://developer.mozilla.org/en-US/docs/Web/JavaScript/Reference/Global_Objects/Temporal/Duration/days)
  - : Returns an integer representing the number of days in the duration.
- [Temporal.Duration.prototype.hours](https://developer.mozilla.org/en-US/docs/Web/JavaScript/Reference/Global_Objects/Temporal/Duration/hours)
  - : Returns an integer representing the number of hours in the duration.
- [Temporal.Duration.prototype.microseconds](https://developer.mozilla.org/en-US/docs/Web/JavaScript/Reference/Global_Objects/Temporal/Duration/microseconds)
  - : Returns an integer representing the number of microseconds in the duration.
- [Temporal.Duration.prototype.milliseconds](https://developer.mozilla.org/en-US/docs/Web/JavaScript/Reference/Global_Objects/Temporal/Duration/milliseconds)
  - : Returns an integer representing the number of milliseconds in the duration.
- [Temporal.Duration.prototype.minutes](https://developer.mozilla.org/en-US/docs/Web/JavaScript/Reference/Global_Objects/Temporal/Duration/minutes)
  - : Returns an integer representing the number of minutes in the duration.
- [Temporal.Duration.prototype.months](https://developer.mozilla.org/en-US/docs/Web/JavaScript/Reference/Global_Objects/Temporal/Duration/months)
  - : Returns an integer representing the number of months in the duration.
- [Temporal.Duration.prototype.nanoseconds](https://developer.mozilla.org/en-US/docs/Web/JavaScript/Reference/Global_Objects/Temporal/Duration/nanoseconds)
  - : Returns an integer representing the number of nanoseconds in the duration.
- [Temporal.Duration.prototype.seconds](https://developer.mozilla.org/en-US/docs/Web/JavaScript/Reference/Global_Objects/Temporal/Duration/seconds)
  - : Returns an integer representing the number of seconds in the duration.
- [Temporal.Duration.prototype.sign](https://developer.mozilla.org/en-US/docs/Web/JavaScript/Reference/Global_Objects/Temporal/Duration/sign)
  - : Returns `1` if this duration is positive, `-1` if negative, and `0` if zero.
- [Temporal.Duration.prototype.weeks](https://developer.mozilla.org/en-US/docs/Web/JavaScript/Reference/Global_Objects/Temporal/Duration/weeks)
  - : Returns an integer representing the number of weeks in the duration.
- [Temporal.Duration.prototype.years](https://developer.mozilla.org/en-US/docs/Web/JavaScript/Reference/Global_Objects/Temporal/Duration/years)
  - : Returns an integer representing the number of years in the duration.
- `Temporal.Duration.prototype[Symbol.toStringTag]`
  - : The initial value of the [`[Symbol.toStringTag]`](Web-JavaScript-Reference-Global_Objects-Symbol-toStringTag--37edc488fc.md) property is the string `"Temporal.Duration"`. This property is used in [Object.prototype.toString()](https://developer.mozilla.org/en-US/docs/Web/JavaScript/Reference/Global_Objects/Object/prototype/toString).

## Instance methods

- [Temporal.Duration.prototype.abs()](https://developer.mozilla.org/en-US/docs/Web/JavaScript/Reference/Global_Objects/Temporal/Duration/abs)
  - : Returns a new `Temporal.Duration` object with the absolute value of this duration (all fields keep the same magnitude, but sign becomes positive).
- [Temporal.Duration.prototype.add()](Web-JavaScript-Reference-Global_Objects-Temporal-Duration-add--4e3eb4a7f0.md)
  - : Returns a new `Temporal.Duration` object with the sum of this duration and a given duration (in a form convertible by [Temporal.Duration.from()](Web-JavaScript-Reference-Global_Objects-Temporal-Duration-from--cf48c60738.md)). The result is [balanced](#duration_balancing).
- [Temporal.Duration.prototype.negated()](https://developer.mozilla.org/en-US/docs/Web/JavaScript/Reference/Global_Objects/Temporal/Duration/negated)
  - : Returns a new `Temporal.Duration` object with the negated value of this duration (all fields keep the same magnitude, but sign becomes reversed).
- [Temporal.Duration.prototype.round()](Web-JavaScript-Reference-Global_Objects-Temporal-Duration-round--f442df937d.md)
  - : Returns a new `Temporal.Duration` object with the duration rounded to the given smallest unit and/or [balanced](#duration_balancing) to the given largest unit.
- [Temporal.Duration.prototype.subtract()](Web-JavaScript-Reference-Global_Objects-Temporal-Duration-subtrac--06a52f8cba.md)
  - : Returns a new `Temporal.Duration` object with the difference between this duration and a given duration (in a form convertible by [Temporal.Duration.from()](Web-JavaScript-Reference-Global_Objects-Temporal-Duration-from--cf48c60738.md)). Equivalent to [adding](Web-JavaScript-Reference-Global_Objects-Temporal-Duration-add--4e3eb4a7f0.md) the [negated](https://developer.mozilla.org/en-US/docs/Web/JavaScript/Reference/Global_Objects/Temporal/Duration/negated) value of the other duration.
- [Temporal.Duration.prototype.toJSON()](Web-JavaScript-Reference-Global_Objects-Temporal-Duration-toJSON--0720a63cf9.md)
  - : Returns a string representing this duration in the same [ISO 8601 format](#iso_8601_duration_format) as calling [toString()](Web-JavaScript-Reference-Global_Objects-Temporal-Duration-toStrin--ffacf5064b.md). Intended to be implicitly called by [JSON.stringify()](Web-JavaScript-Reference-Global_Objects-JSON-stringify--ccf30de23e.md).
- [Temporal.Duration.prototype.toLocaleString()](Web-JavaScript-Reference-Global_Objects-Temporal-Duration-toLocal--5ad0fc5cd5.md)
  - : Returns a string with a language-sensitive representation of this duration. In implementations with [`Intl.DurationFormat` API](Web-JavaScript-Reference-Global_Objects-Intl-DurationFormat--97542aa8f3.md) support, this method delegates to `Intl.DurationFormat`.
- [Temporal.Duration.prototype.toString()](Web-JavaScript-Reference-Global_Objects-Temporal-Duration-toStrin--ffacf5064b.md)
  - : Returns a string representing this duration in the [ISO 8601 format](#iso_8601_duration_format).
- [Temporal.Duration.prototype.total()](Web-JavaScript-Reference-Global_Objects-Temporal-Duration-total--ac08b0f607.md)
  - : Returns a number representing the total duration in the given unit.
- [Temporal.Duration.prototype.valueOf()](Web-JavaScript-Reference-Global_Objects-Temporal-Duration-valueOf--a339807b08.md)
  - : Throws a [TypeError](Web-JavaScript-Reference-Global_Objects-TypeError--6d994e6ace.md), which prevents `Temporal.Duration` instances from being [implicitly converted to primitives](Web-JavaScript-Guide-Data_structures--9be14f31a3.md) when used in arithmetic or comparison operations.
- [Temporal.Duration.prototype.with()](Web-JavaScript-Reference-Global_Objects-Temporal-Duration-with--695613b3ce.md)
  - : Returns a new `Temporal.Duration` object representing this duration with some fields replaced by new values.

## Specifications

[Specification links — open upstream](https://developer.mozilla.org/en-US/docs/Web/JavaScript/Reference/Global_Objects/Temporal/Duration)

## Browser compatibility

[Browser compatibility table — open upstream](https://developer.mozilla.org/en-US/docs/Web/JavaScript/Reference/Global_Objects/Temporal/Duration)

## See also

- [Temporal](Web-JavaScript-Reference-Global_Objects-Temporal--e81a5185fd.md)
