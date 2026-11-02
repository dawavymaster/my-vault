---
title: MDN — Temporal
date: '2026-10-24'
tags:
- research
- studio-knowledge
- mdn
type: imported-reference
source_url: https://developer.mozilla.org/en-US/docs/Web/JavaScript/Reference/Global_Objects/Temporal
source_revision: c6a89971a820ca6b76479a7ffc1b32c09aae2415
source_sha256: 4be01c83470e57c7237030f51464fbf13e22b3c0003e7714b5dbc6172dafb68b
review_status: automatically-converted; not individually manually studied
implementation_status: examples not executed
license: CC-BY-SA-2.5 prose; code terms depend on original date
platform: Web APIs and studio tooling; not Roblox APIs
source_prose_words: 3736
---

# MDN — Temporal

Related: [Topic index](INDEX.md) · [Scope and conversion guide](../READ%20ME.md) · [Date](Web-JavaScript-Reference-Global_Objects-Date--efe0dc9010.md) · [Intl](Web-JavaScript-Reference-Global_Objects-Intl--280c28db7b.md) · [Intl.DateTimeFormat](Web-JavaScript-Reference-Global_Objects-Intl-DateTimeFormat--5e159bf561.md) · [Intl.DurationFormat](Web-JavaScript-Reference-Global_Objects-Intl-DurationFormat--97542aa8f3.md) · [Intl.RelativeTimeFormat](Web-JavaScript-Reference-Global_Objects-Intl-RelativeTimeFormat--d31d02b385.md) · [Intl.supportedValuesOf()](Web-JavaScript-Reference-Global_Objects-Intl-supportedValuesOf--821e711428.md)

> **Evidence:** licensed primary reference, automatically converted from a pinned source. Not a manual study or a tested SMASH implementation. Web-specific syntax must not be pasted into Luau.

## Attribution and scope

Original authors: **MDN contributors**. [Canonical page](https://developer.mozilla.org/en-US/docs/Web/JavaScript/Reference/Global_Objects/Temporal) · [Pinned source](https://github.com/mdn/content/blob/c6a89971a820ca6b76479a7ffc1b32c09aae2415/files/en-us/web/javascript/reference/global_objects/temporal/index.md) · [Contributor history](https://github.com/mdn/content/commits/c6a89971a820ca6b76479a7ffc1b32c09aae2415/files/en-us/web/javascript/reference/global_objects/temporal/index.md).

Prose and this converted prose derivative: [CC BY-SA 2.5](https://creativecommons.org/licenses/by-sa/2.5/). Code examples have date-dependent CC0 or MIT terms; [complete upstream license](../Records/MDN-LICENSE.txt). Changes: local navigation, provenance metadata, template fallbacks and linked rather than copied media. Dynamic compatibility tables and executable samples are not bundled.

- page-type: `javascript-namespace`
- browser-compat: `javascript.builtins.Temporal`

## Reference text

The **`Temporal`** object enables date and time management in various scenarios, including built-in time zone and calendar representation, wall-clock time conversions, arithmetics, formatting, and more. It is designed as a full replacement for the [Date](Web-JavaScript-Reference-Global_Objects-Date--efe0dc9010.md) object.

## Description

Unlike most global objects, `Temporal` is not a constructor. You cannot use it with the [`new` operator](Web-JavaScript-Reference-Operators-new--d988be5629.md) or invoke the `Temporal` object as a function. All properties and methods of `Temporal` are static (just like the [Math](Web-JavaScript-Reference-Global_Objects-Math--f536c744b9.md) object).

`Temporal` has an intricate and powerful API. It exposes over 200 utility methods via several classes, so it could appear very complex. We will provide a high-level overview of how these APIs are related to each other.

### Background and concepts

JavaScript has had the [Date](Web-JavaScript-Reference-Global_Objects-Date--efe0dc9010.md) object for handling date and time since its first days. However, the `Date` API is based on the poorly designed `java.util.Date` class from Java, which was replaced in the early 2010s; but, because of JavaScript's goal of backward compatibility, `Date` sticks around in the language.

The important lesson to preface the whole introduction is that **date handling is complex**. Most of the problems of `Date` are fixable by adding more methods, but a fundamental design flaw remains: it exposes so many methods on the same object that developers are often confused about what to use, leading to unexpected pitfalls. A well-designed API not only needs to do more, but also should do _less_ with each level of abstraction, because preventing misuse is as important as enabling use cases.

`Date` objects wear two hats simultaneously:

- As a [timestamp](Web-JavaScript-Reference-Global_Objects-Date--efe0dc9010.md): the number of milliseconds or nanoseconds elapsed since a fixed point in time (known as the _epoch_).
- As a combination of [components](Web-JavaScript-Reference-Global_Objects-Date--efe0dc9010.md): year, month, day, hour, minute, second, millisecond, and nanosecond. The year, month, and day identifiers only make sense with reference to a _calendar system_. The whole combination maps to a unique instant in history when associated with a time zone. `Date` objects provide methods for reading and modifying these components.

[Time zones](Web-JavaScript-Reference-Global_Objects-Temporal-ZonedDateTime--d4f5d3050d.md) underlie a significant number of date-related bugs. When interacting with a `Date` via the "combination of components" model, the time can only be in two time zones: UTC and local (device), and there's no way to specify an arbitrary time zone. Also lacking is the concept of "no time zone": this is known as a _calendar date_ (for dates) or _wall-clock time_ (for times), which is a time you "read off a calendar or clock". For example, if you are setting a daily wake up alarm, you will want to set it to "8:00AM" regardless of whether it is daylight saving time or not, whether you have traveled to a different time zone, etc.

A second feature lacking from `Date` is a [calendar system](#calendars). Most people may be familiar with the Gregorian calendar, where there are two eras, BC and AD; there are 12 months; each month has a different number of days; there's a leap year every 4 years; and so on. However, some of these concepts may not apply when you are working with another calendar system, such as the Hebrew calendar, the Chinese calendar, the Japanese calendar, etc. With `Date`, you can only work with the Gregorian calendar model.

There are many other undesirable legacies about `Date`, such as all setters being mutating (which often causes unwanted side effects), the [date time string format](Web-JavaScript-Reference-Global_Objects-Date--efe0dc9010.md) being impossible to parse in a consistent way, etc. In the end, the best solution is to build a new API from scratch, which is what `Temporal` is.

### API overview

`Temporal` is a namespace, like [Intl](Web-JavaScript-Reference-Global_Objects-Intl--280c28db7b.md). It contains several classes and namespaces, each of which is designed to handle a specific aspect of date and time management. The classes can be grouped as such:

- Representing a time duration (a difference between two time points): [Temporal.Duration](Web-JavaScript-Reference-Global_Objects-Temporal-Duration--95e3caaa8f.md)
- Representing a time point:
  - Representing a unique instant in history:
    - As a timestamp: [Temporal.Instant](Web-JavaScript-Reference-Global_Objects-Temporal-Instant--95a8ac49f3.md)
    - As a date-time component combination paired with a time zone: [Temporal.ZonedDateTime](Web-JavaScript-Reference-Global_Objects-Temporal-ZonedDateTime--d4f5d3050d.md)
  - Representing a time-zone-unaware date/time (which are all prefixed with "Plain"):
    - Date (year, month, day) + time (hour, minute, second, millisecond, microsecond, nanosecond): [Temporal.PlainDateTime](Web-JavaScript-Reference-Global_Objects-Temporal-PlainDateTime--6561d8d7ee.md) (Note: `ZonedDateTime` is equivalent to `PlainDateTime` plus a time zone)
      - Date (year, month, day): [Temporal.PlainDate](Web-JavaScript-Reference-Global_Objects-Temporal-PlainDate--1f5897ab8a.md)
        - Year, month: [Temporal.PlainYearMonth](Web-JavaScript-Reference-Global_Objects-Temporal-PlainYearMonth--23d756d1ee.md)
        - Month, day: [Temporal.PlainMonthDay](Web-JavaScript-Reference-Global_Objects-Temporal-PlainMonthDay--5da041b42c.md)
      - Time (hour, minute, second, millisecond, microsecond, nanosecond): [Temporal.PlainTime](Web-JavaScript-Reference-Global_Objects-Temporal-PlainTime--0ec99845fd.md)

Furthermore, there's also another utility namespace, [Temporal.Now](Web-JavaScript-Reference-Global_Objects-Temporal-Now--b068d17a72.md), which provides methods for getting the current time in various formats.

### Shared class interface

There are many classes in the `Temporal` namespace, but they share many similar methods. The following table lists all methods of each class (except [conversion methods](#conversion_between_classes)):

<table>
<thead>
<tr>
<td></td>
<th><code>Instant</code></th>
<th><code>ZonedDateTime</code></th>
<th><code>PlainDateTime</code></th>
<th><code>PlainDate</code></th>
<th><code>PlainTime</code></th>
<th><code>PlainYearMonth</code></th>
<th><code>PlainMonthDay</code></th>
</tr>
</thead>
<tbody>
<tr>
<th>Construction</th>
<td>[Instant()](https://developer.mozilla.org/en-US/docs/Web/JavaScript/Reference/Global_Objects/Temporal/Instant/Instant)<br>[Instant.from()](Web-JavaScript-Reference-Global_Objects-Temporal-Instant-from--aec3d76eff.md)<br>[Instant.fromEpochMilliseconds()](Web-JavaScript-Reference-Global_Objects-Temporal-Instant-fromEpoc--81afb18f4e.md)<br>[Instant.fromEpochNanoseconds()](https://developer.mozilla.org/en-US/docs/Web/JavaScript/Reference/Global_Objects/Temporal/Instant/fromEpochNanoseconds)</td>
<td>[ZonedDateTime()](Web-JavaScript-Reference-Global_Objects-Temporal-ZonedDateTime-Zo--d8bd2fa797.md)<br>[ZonedDateTime.from()](Web-JavaScript-Reference-Global_Objects-Temporal-ZonedDateTime-fr--95242fc1a2.md)</td>
<td>[PlainDateTime()](Web-JavaScript-Reference-Global_Objects-Temporal-PlainDateTime-Pl--4eff8997ba.md)<br>[PlainDateTime.from()](Web-JavaScript-Reference-Global_Objects-Temporal-PlainDateTime-fr--ffd2c59b38.md)</td>
<td>[PlainDate()](Web-JavaScript-Reference-Global_Objects-Temporal-PlainDate-PlainD--80a6d6065b.md)<br>[PlainDate.from()](Web-JavaScript-Reference-Global_Objects-Temporal-PlainDate-from--01f18d98be.md)</td>
<td>[PlainTime()](Web-JavaScript-Reference-Global_Objects-Temporal-PlainTime-PlainT--6353aac60d.md)<br>[PlainTime.from()](Web-JavaScript-Reference-Global_Objects-Temporal-PlainTime-from--792bbb77d4.md)</td>
<td>[PlainYearMonth()](Web-JavaScript-Reference-Global_Objects-Temporal-PlainYearMonth-P--31d8adf4d9.md)<br>[PlainYearMonth.from()](Web-JavaScript-Reference-Global_Objects-Temporal-PlainYearMonth-f--0ca2d75849.md)</td>
<td>[PlainMonthDay()](Web-JavaScript-Reference-Global_Objects-Temporal-PlainMonthDay-Pl--3f28a34c9f.md)<br>[PlainMonthDay.from()](Web-JavaScript-Reference-Global_Objects-Temporal-PlainMonthDay-fr--81e46f3204.md)</td>
</tr>
<tr>
<th>Updater</th>
<td>N/A</td>
<td>[with()](Web-JavaScript-Reference-Global_Objects-Temporal-ZonedDateTime-wi--b116c9b5fc.md)<br>[withCalendar()](https://developer.mozilla.org/en-US/docs/Web/JavaScript/Reference/Global_Objects/Temporal/ZonedDateTime/withCalendar)<br>[withTimeZone()](Web-JavaScript-Reference-Global_Objects-Temporal-ZonedDateTime-wi--ee0da3e87b.md)<br>[withPlainTime()](Web-JavaScript-Reference-Global_Objects-Temporal-ZonedDateTime-wi--09965f66cc.md)</td>
<td>[with()](Web-JavaScript-Reference-Global_Objects-Temporal-PlainDateTime-wi--04615964e0.md)<br>[withCalendar()](https://developer.mozilla.org/en-US/docs/Web/JavaScript/Reference/Global_Objects/Temporal/PlainDateTime/withCalendar)<br>[withPlainTime()](https://developer.mozilla.org/en-US/docs/Web/JavaScript/Reference/Global_Objects/Temporal/PlainDateTime/withPlainTime)</td>
<td>[with()](Web-JavaScript-Reference-Global_Objects-Temporal-PlainDate-with--c5453365ce.md)<br>[withCalendar()](https://developer.mozilla.org/en-US/docs/Web/JavaScript/Reference/Global_Objects/Temporal/PlainDate/withCalendar)</td>
<td>[with()](Web-JavaScript-Reference-Global_Objects-Temporal-PlainTime-with--06305a60d1.md)</td>
<td>[with()](Web-JavaScript-Reference-Global_Objects-Temporal-PlainYearMonth-w--e1b9c33254.md)</td>
<td>[with()](Web-JavaScript-Reference-Global_Objects-Temporal-PlainMonthDay-wi--b1f5337ef4.md)</td>
</tr>
<tr>
<th>Arithmetic</th>
<td>[add()](Web-JavaScript-Reference-Global_Objects-Temporal-Instant-add--bb81a42eed.md)<br>[subtract()](Web-JavaScript-Reference-Global_Objects-Temporal-Instant-subtract--78a89b0c82.md)<br>[since()](Web-JavaScript-Reference-Global_Objects-Temporal-Instant-since--e6936fb0ff.md)<br>[until()](Web-JavaScript-Reference-Global_Objects-Temporal-Instant-until--5d65c5bcca.md)</td>
<td>[add()](Web-JavaScript-Reference-Global_Objects-Temporal-ZonedDateTime-ad--3ce9a7851d.md)<br>[subtract()](Web-JavaScript-Reference-Global_Objects-Temporal-ZonedDateTime-su--797fdbf66f.md)<br>[since()](Web-JavaScript-Reference-Global_Objects-Temporal-ZonedDateTime-si--58d813b1b8.md)<br>[until()](Web-JavaScript-Reference-Global_Objects-Temporal-ZonedDateTime-un--accd06d104.md)</td>
<td>[add()](Web-JavaScript-Reference-Global_Objects-Temporal-PlainDateTime-ad--8f4420e619.md)<br>[subtract()](Web-JavaScript-Reference-Global_Objects-Temporal-PlainDateTime-su--c389bf6f64.md)<br>[since()](Web-JavaScript-Reference-Global_Objects-Temporal-PlainDateTime-si--8481a76e5a.md)<br>[until()](Web-JavaScript-Reference-Global_Objects-Temporal-PlainDateTime-un--2f8dde7cd3.md)</td>
<td>[add()](Web-JavaScript-Reference-Global_Objects-Temporal-PlainDate-add--759bcff2d1.md)<br>[subtract()](Web-JavaScript-Reference-Global_Objects-Temporal-PlainDate-subtra--d5f7f9af72.md)<br>[since()](Web-JavaScript-Reference-Global_Objects-Temporal-PlainDate-since--154d034639.md)<br>[until()](Web-JavaScript-Reference-Global_Objects-Temporal-PlainDate-until--50b2460b3c.md)</td>
<td>[add()](Web-JavaScript-Reference-Global_Objects-Temporal-PlainTime-add--3306f81272.md)<br>[subtract()](https://developer.mozilla.org/en-US/docs/Web/JavaScript/Reference/Global_Objects/Temporal/PlainTime/subtract)<br>[since()](Web-JavaScript-Reference-Global_Objects-Temporal-PlainTime-since--cc40a473da.md)<br>[until()](Web-JavaScript-Reference-Global_Objects-Temporal-PlainTime-until--0da6e233fd.md)</td>
<td>[add()](Web-JavaScript-Reference-Global_Objects-Temporal-PlainYearMonth-a--f04eeede1d.md)<br>[subtract()](Web-JavaScript-Reference-Global_Objects-Temporal-PlainYearMonth-s--6b2ed67f99.md)<br>[since()](Web-JavaScript-Reference-Global_Objects-Temporal-PlainYearMonth-s--fcfaca8f4a.md)<br>[until()](Web-JavaScript-Reference-Global_Objects-Temporal-PlainYearMonth-u--fc4382cf5b.md)</td>
<td>N/A</td>
</tr>
<tr>
<th>Rounding</th>
<td>[round()](Web-JavaScript-Reference-Global_Objects-Temporal-Instant-round--f5f3679dba.md)</td>
<td>[round()](Web-JavaScript-Reference-Global_Objects-Temporal-ZonedDateTime-ro--45cd353210.md)</td>
<td>[round()](Web-JavaScript-Reference-Global_Objects-Temporal-PlainDateTime-ro--527c70f96f.md)</td>
<td>N/A</td>
<td>[round()](Web-JavaScript-Reference-Global_Objects-Temporal-PlainTime-round--bf7fe4d0f9.md)</td>
<td>N/A</td>
<td>N/A</td>
</tr>
<tr>
<th>Comparison</th>
<td>[equals()](https://developer.mozilla.org/en-US/docs/Web/JavaScript/Reference/Global_Objects/Temporal/Instant/equals)<br>[Instant.compare()](https://developer.mozilla.org/en-US/docs/Web/JavaScript/Reference/Global_Objects/Temporal/Instant/compare)</td>
<td>[equals()](Web-JavaScript-Reference-Global_Objects-Temporal-ZonedDateTime-eq--a79e731b9c.md)<br>[ZonedDateTime.compare()](Web-JavaScript-Reference-Global_Objects-Temporal-ZonedDateTime-co--44aa663cf7.md)</td>
<td>[equals()](https://developer.mozilla.org/en-US/docs/Web/JavaScript/Reference/Global_Objects/Temporal/PlainDateTime/equals)<br>[PlainDateTime.compare()](Web-JavaScript-Reference-Global_Objects-Temporal-PlainDateTime-co--03fbb92964.md)</td>
<td>[equals()](https://developer.mozilla.org/en-US/docs/Web/JavaScript/Reference/Global_Objects/Temporal/PlainDate/equals)<br>[PlainDate.compare()](Web-JavaScript-Reference-Global_Objects-Temporal-PlainDate-compar--9e234ba073.md)</td>
<td>[equals()](https://developer.mozilla.org/en-US/docs/Web/JavaScript/Reference/Global_Objects/Temporal/PlainTime/equals)<br>[PlainTime.compare()](Web-JavaScript-Reference-Global_Objects-Temporal-PlainTime-compar--93c710863a.md)</td>
<td>[equals()](Web-JavaScript-Reference-Global_Objects-Temporal-PlainYearMonth-e--f8e0c1efc4.md)<br>[PlainYearMonth.compare()](Web-JavaScript-Reference-Global_Objects-Temporal-PlainYearMonth-c--b5791cf170.md)</td>
<td>[equals()](Web-JavaScript-Reference-Global_Objects-Temporal-PlainMonthDay-eq--9237111685.md)</td>
</tr>
<tr>
<th>Serialization</th>
<td>[toJSON()](Web-JavaScript-Reference-Global_Objects-Temporal-Instant-toJSON--8decb5550a.md)<br>[toLocaleString()](Web-JavaScript-Reference-Global_Objects-Temporal-Instant-toLocale--540f8f8078.md)<br>[toString()](Web-JavaScript-Reference-Global_Objects-Temporal-Instant-toString--eb0605c2a4.md)<br>[valueOf()](Web-JavaScript-Reference-Global_Objects-Temporal-Instant-valueOf--d64de5d26a.md)</td>
<td>[toJSON()](Web-JavaScript-Reference-Global_Objects-Temporal-ZonedDateTime-to--44434f4adf.md)<br>[toLocaleString()](Web-JavaScript-Reference-Global_Objects-Temporal-ZonedDateTime-to--94a0082cf9.md)<br>[toString()](Web-JavaScript-Reference-Global_Objects-Temporal-ZonedDateTime-to--4a51213e6a.md)<br>[valueOf()](Web-JavaScript-Reference-Global_Objects-Temporal-ZonedDateTime-va--0df4b60f48.md)</td>
<td>[toJSON()](Web-JavaScript-Reference-Global_Objects-Temporal-PlainDateTime-to--df48d6939b.md)<br>[toLocaleString()](Web-JavaScript-Reference-Global_Objects-Temporal-PlainDateTime-to--5afa256180.md)<br>[toString()](Web-JavaScript-Reference-Global_Objects-Temporal-PlainDateTime-to--7cab64c888.md)<br>[valueOf()](Web-JavaScript-Reference-Global_Objects-Temporal-PlainDateTime-va--ecdf6e19ef.md)</td>
<td>[toJSON()](Web-JavaScript-Reference-Global_Objects-Temporal-PlainDate-toJSON--5db8b1844b.md)<br>[toLocaleString()](Web-JavaScript-Reference-Global_Objects-Temporal-PlainDate-toLoca--1860c0bf64.md)<br>[toString()](Web-JavaScript-Reference-Global_Objects-Temporal-PlainDate-toStri--449accf3df.md)<br>[valueOf()](Web-JavaScript-Reference-Global_Objects-Temporal-PlainDate-valueO--ba84866cf4.md)</td>
<td>[toJSON()](https://developer.mozilla.org/en-US/docs/Web/JavaScript/Reference/Global_Objects/Temporal/PlainTime/toJSON)<br>[toLocaleString()](Web-JavaScript-Reference-Global_Objects-Temporal-PlainTime-toLoca--c6a2486289.md)<br>[toString()](Web-JavaScript-Reference-Global_Objects-Temporal-PlainTime-toStri--21ee53768d.md)<br>[valueOf()](Web-JavaScript-Reference-Global_Objects-Temporal-PlainTime-valueO--3f06f1726f.md)</td>
<td>[toJSON()](Web-JavaScript-Reference-Global_Objects-Temporal-PlainYearMonth-t--3decfad890.md)<br>[toLocaleString()](Web-JavaScript-Reference-Global_Objects-Temporal-PlainYearMonth-t--fcb290f1a5.md)<br>[toString()](Web-JavaScript-Reference-Global_Objects-Temporal-PlainYearMonth-t--18df557672.md)<br>[valueOf()](Web-JavaScript-Reference-Global_Objects-Temporal-PlainYearMonth-v--f047144383.md)</td>
<td>[toJSON()](Web-JavaScript-Reference-Global_Objects-Temporal-PlainMonthDay-to--953937258f.md)<br>[toLocaleString()](Web-JavaScript-Reference-Global_Objects-Temporal-PlainMonthDay-to--686ea8a641.md)<br>[toString()](Web-JavaScript-Reference-Global_Objects-Temporal-PlainMonthDay-to--28833dd0d6.md)<br>[valueOf()](https://developer.mozilla.org/en-US/docs/Web/JavaScript/Reference/Global_Objects/Temporal/PlainMonthDay/valueOf)</td>
</tr>
</tbody>
</table>

The following table summarizes which properties are available on each class, giving you a sense of what information each class can represent.

<table>
<thead>
<tr>
<td></td>
<th><code>Instant</code></th>
<th><code>ZonedDateTime</code></th>
<th><code>PlainDateTime</code></th>
<th><code>PlainDate</code></th>
<th><code>PlainTime</code></th>
<th><code>PlainYearMonth</code></th>
<th><code>PlainMonthDay</code></th>
</tr>
</thead>
<tbody>
<tr>
<th>Calendar</th>
<td>N/A</td>
<td>[calendarId](https://developer.mozilla.org/en-US/docs/Web/JavaScript/Reference/Global_Objects/Temporal/ZonedDateTime/calendarId)</td>
<td>[calendarId](https://developer.mozilla.org/en-US/docs/Web/JavaScript/Reference/Global_Objects/Temporal/PlainDateTime/calendarId)</td>
<td>[calendarId](https://developer.mozilla.org/en-US/docs/Web/JavaScript/Reference/Global_Objects/Temporal/PlainDate/calendarId)</td>
<td>N/A</td>
<td>[calendarId](https://developer.mozilla.org/en-US/docs/Web/JavaScript/Reference/Global_Objects/Temporal/PlainYearMonth/calendarId)</td>
<td>[calendarId](https://developer.mozilla.org/en-US/docs/Web/JavaScript/Reference/Global_Objects/Temporal/PlainMonthDay/calendarId)</td>
</tr>
<tr>
<th>Year-related</th>
<td>N/A</td>
<td>[era](https://developer.mozilla.org/en-US/docs/Web/JavaScript/Reference/Global_Objects/Temporal/ZonedDateTime/era)<br>[eraYear](https://developer.mozilla.org/en-US/docs/Web/JavaScript/Reference/Global_Objects/Temporal/ZonedDateTime/eraYear)<br>[year](https://developer.mozilla.org/en-US/docs/Web/JavaScript/Reference/Global_Objects/Temporal/ZonedDateTime/year)<br>[inLeapYear](https://developer.mozilla.org/en-US/docs/Web/JavaScript/Reference/Global_Objects/Temporal/ZonedDateTime/inLeapYear)<br>[monthsInYear](https://developer.mozilla.org/en-US/docs/Web/JavaScript/Reference/Global_Objects/Temporal/ZonedDateTime/monthsInYear)<br>[daysInYear](https://developer.mozilla.org/en-US/docs/Web/JavaScript/Reference/Global_Objects/Temporal/ZonedDateTime/daysInYear)</td>
<td>[era](https://developer.mozilla.org/en-US/docs/Web/JavaScript/Reference/Global_Objects/Temporal/PlainDateTime/era)<br>[eraYear](https://developer.mozilla.org/en-US/docs/Web/JavaScript/Reference/Global_Objects/Temporal/PlainDateTime/eraYear)<br>[year](https://developer.mozilla.org/en-US/docs/Web/JavaScript/Reference/Global_Objects/Temporal/PlainDateTime/year)<br>[inLeapYear](https://developer.mozilla.org/en-US/docs/Web/JavaScript/Reference/Global_Objects/Temporal/PlainDateTime/inLeapYear)<br>[monthsInYear](https://developer.mozilla.org/en-US/docs/Web/JavaScript/Reference/Global_Objects/Temporal/PlainDateTime/monthsInYear)<br>[daysInYear](https://developer.mozilla.org/en-US/docs/Web/JavaScript/Reference/Global_Objects/Temporal/PlainDateTime/daysInYear)</td>
<td>[era](Web-JavaScript-Reference-Global_Objects-Temporal-PlainDate-era--f9e9c6a651.md)<br>[eraYear](Web-JavaScript-Reference-Global_Objects-Temporal-PlainDate-eraYea--81647bcc61.md)<br>[year](Web-JavaScript-Reference-Global_Objects-Temporal-PlainDate-year--57bd285464.md)<br>[inLeapYear](https://developer.mozilla.org/en-US/docs/Web/JavaScript/Reference/Global_Objects/Temporal/PlainDate/inLeapYear)<br>[monthsInYear](https://developer.mozilla.org/en-US/docs/Web/JavaScript/Reference/Global_Objects/Temporal/PlainDate/monthsInYear)<br>[daysInYear](https://developer.mozilla.org/en-US/docs/Web/JavaScript/Reference/Global_Objects/Temporal/PlainDate/daysInYear)</td>
<td>N/A</td>
<td>[era](https://developer.mozilla.org/en-US/docs/Web/JavaScript/Reference/Global_Objects/Temporal/PlainYearMonth/era)<br>[eraYear](https://developer.mozilla.org/en-US/docs/Web/JavaScript/Reference/Global_Objects/Temporal/PlainYearMonth/eraYear)<br>[year](https://developer.mozilla.org/en-US/docs/Web/JavaScript/Reference/Global_Objects/Temporal/PlainYearMonth/year)<br>[inLeapYear](https://developer.mozilla.org/en-US/docs/Web/JavaScript/Reference/Global_Objects/Temporal/PlainYearMonth/inLeapYear)<br>[monthsInYear](https://developer.mozilla.org/en-US/docs/Web/JavaScript/Reference/Global_Objects/Temporal/PlainYearMonth/monthsInYear)<br>[daysInYear](https://developer.mozilla.org/en-US/docs/Web/JavaScript/Reference/Global_Objects/Temporal/PlainYearMonth/daysInYear)</td>
<td>N/A</td>
</tr>
<tr>
<th>Month-related</th>
<td>N/A</td>
<td>[month](https://developer.mozilla.org/en-US/docs/Web/JavaScript/Reference/Global_Objects/Temporal/ZonedDateTime/month)<br>[monthCode](https://developer.mozilla.org/en-US/docs/Web/JavaScript/Reference/Global_Objects/Temporal/ZonedDateTime/monthCode)<br>[daysInMonth](https://developer.mozilla.org/en-US/docs/Web/JavaScript/Reference/Global_Objects/Temporal/ZonedDateTime/daysInMonth)</td>
<td>[month](https://developer.mozilla.org/en-US/docs/Web/JavaScript/Reference/Global_Objects/Temporal/PlainDateTime/month)<br>[monthCode](https://developer.mozilla.org/en-US/docs/Web/JavaScript/Reference/Global_Objects/Temporal/PlainDateTime/monthCode)<br>[daysInMonth](https://developer.mozilla.org/en-US/docs/Web/JavaScript/Reference/Global_Objects/Temporal/PlainDateTime/daysInMonth)</td>
<td>[month](Web-JavaScript-Reference-Global_Objects-Temporal-PlainDate-month--19d41adc85.md)<br>[monthCode](Web-JavaScript-Reference-Global_Objects-Temporal-PlainDate-monthC--5d1debf8d1.md)<br>[daysInMonth](https://developer.mozilla.org/en-US/docs/Web/JavaScript/Reference/Global_Objects/Temporal/PlainDate/daysInMonth)</td>
<td>N/A</td>
<td>[month](https://developer.mozilla.org/en-US/docs/Web/JavaScript/Reference/Global_Objects/Temporal/PlainYearMonth/month)<br>[monthCode](https://developer.mozilla.org/en-US/docs/Web/JavaScript/Reference/Global_Objects/Temporal/PlainYearMonth/monthCode)<br>[daysInMonth](https://developer.mozilla.org/en-US/docs/Web/JavaScript/Reference/Global_Objects/Temporal/PlainYearMonth/daysInMonth)</td>
<td>[monthCode](Web-JavaScript-Reference-Global_Objects-Temporal-PlainMonthDay-mo--e319b23993.md)</td>
</tr>
<tr>
<th>Week-related</th>
<td>N/A</td>
<td>[weekOfYear](https://developer.mozilla.org/en-US/docs/Web/JavaScript/Reference/Global_Objects/Temporal/ZonedDateTime/weekOfYear)<br>[yearOfWeek](https://developer.mozilla.org/en-US/docs/Web/JavaScript/Reference/Global_Objects/Temporal/ZonedDateTime/yearOfWeek)<br>[daysInWeek](https://developer.mozilla.org/en-US/docs/Web/JavaScript/Reference/Global_Objects/Temporal/ZonedDateTime/daysInWeek)</td>
<td>[weekOfYear](https://developer.mozilla.org/en-US/docs/Web/JavaScript/Reference/Global_Objects/Temporal/PlainDateTime/weekOfYear)<br>[yearOfWeek](https://developer.mozilla.org/en-US/docs/Web/JavaScript/Reference/Global_Objects/Temporal/PlainDateTime/yearOfWeek)<br>[daysInWeek](https://developer.mozilla.org/en-US/docs/Web/JavaScript/Reference/Global_Objects/Temporal/PlainDateTime/daysInWeek)</td>
<td>[weekOfYear](Web-JavaScript-Reference-Global_Objects-Temporal-PlainDate-weekOf--914cca8b72.md)<br>[yearOfWeek](https://developer.mozilla.org/en-US/docs/Web/JavaScript/Reference/Global_Objects/Temporal/PlainDate/yearOfWeek)<br>[daysInWeek](https://developer.mozilla.org/en-US/docs/Web/JavaScript/Reference/Global_Objects/Temporal/PlainDate/daysInWeek)</td>
<td>N/A</td>
<td>N/A</td>
<td>N/A</td>
</tr>
<tr>
<th>Day-related</th>
<td>N/A</td>
<td>[day](Web-JavaScript-Reference-Global_Objects-Temporal-ZonedDateTime-da--22376e42c9.md)<br>[dayOfWeek](https://developer.mozilla.org/en-US/docs/Web/JavaScript/Reference/Global_Objects/Temporal/ZonedDateTime/dayOfWeek)<br>[dayOfYear](https://developer.mozilla.org/en-US/docs/Web/JavaScript/Reference/Global_Objects/Temporal/ZonedDateTime/dayOfYear)</td>
<td>[day](https://developer.mozilla.org/en-US/docs/Web/JavaScript/Reference/Global_Objects/Temporal/PlainDateTime/day)<br>[dayOfWeek](https://developer.mozilla.org/en-US/docs/Web/JavaScript/Reference/Global_Objects/Temporal/PlainDateTime/dayOfWeek)<br>[dayOfYear](https://developer.mozilla.org/en-US/docs/Web/JavaScript/Reference/Global_Objects/Temporal/PlainDateTime/dayOfYear)</td>
<td>[day](Web-JavaScript-Reference-Global_Objects-Temporal-PlainDate-day--2bbe24b5e8.md)<br>[dayOfWeek](Web-JavaScript-Reference-Global_Objects-Temporal-PlainDate-dayOfW--6fbb674a77.md)<br>[dayOfYear](Web-JavaScript-Reference-Global_Objects-Temporal-PlainDate-dayOfY--5e3446361e.md)</td>
<td>N/A</td>
<td>N/A</td>
<td>[day](Web-JavaScript-Reference-Global_Objects-Temporal-PlainMonthDay-da--c452775c49.md)</td>
</tr>
<tr>
<th>Time components</th>
<td>N/A</td>
<td>[hour](https://developer.mozilla.org/en-US/docs/Web/JavaScript/Reference/Global_Objects/Temporal/ZonedDateTime/hour)<br>[minute](Web-JavaScript-Reference-Global_Objects-Temporal-ZonedDateTime-mi--faa7eb1cfd.md)<br>[second](Web-JavaScript-Reference-Global_Objects-Temporal-ZonedDateTime-se--8578e543a1.md)<br>[millisecond](https://developer.mozilla.org/en-US/docs/Web/JavaScript/Reference/Global_Objects/Temporal/ZonedDateTime/millisecond)<br>[microsecond](https://developer.mozilla.org/en-US/docs/Web/JavaScript/Reference/Global_Objects/Temporal/ZonedDateTime/microsecond)<br>[nanosecond](https://developer.mozilla.org/en-US/docs/Web/JavaScript/Reference/Global_Objects/Temporal/ZonedDateTime/nanosecond)</td>
<td>[hour](https://developer.mozilla.org/en-US/docs/Web/JavaScript/Reference/Global_Objects/Temporal/PlainDateTime/hour)<br>[minute](https://developer.mozilla.org/en-US/docs/Web/JavaScript/Reference/Global_Objects/Temporal/PlainDateTime/minute)<br>[second](https://developer.mozilla.org/en-US/docs/Web/JavaScript/Reference/Global_Objects/Temporal/PlainDateTime/second)<br>[millisecond](https://developer.mozilla.org/en-US/docs/Web/JavaScript/Reference/Global_Objects/Temporal/PlainDateTime/millisecond)<br>[microsecond](https://developer.mozilla.org/en-US/docs/Web/JavaScript/Reference/Global_Objects/Temporal/PlainDateTime/microsecond)<br>[nanosecond](https://developer.mozilla.org/en-US/docs/Web/JavaScript/Reference/Global_Objects/Temporal/PlainDateTime/nanosecond)</td>
<td>N/A</td>
<td>[hour](https://developer.mozilla.org/en-US/docs/Web/JavaScript/Reference/Global_Objects/Temporal/PlainTime/hour)<br>[minute](https://developer.mozilla.org/en-US/docs/Web/JavaScript/Reference/Global_Objects/Temporal/PlainTime/minute)<br>[second](https://developer.mozilla.org/en-US/docs/Web/JavaScript/Reference/Global_Objects/Temporal/PlainTime/second)<br>[millisecond](https://developer.mozilla.org/en-US/docs/Web/JavaScript/Reference/Global_Objects/Temporal/PlainTime/millisecond)<br>[microsecond](https://developer.mozilla.org/en-US/docs/Web/JavaScript/Reference/Global_Objects/Temporal/PlainTime/microsecond)<br>[nanosecond](https://developer.mozilla.org/en-US/docs/Web/JavaScript/Reference/Global_Objects/Temporal/PlainTime/nanosecond)</td>
<td>N/A</td>
<td>N/A</td>
</tr>
<tr>
<th>Time zone</th>
<td>N/A</td>
<td>[timeZoneId](Web-JavaScript-Reference-Global_Objects-Temporal-ZonedDateTime-ti--1e78ec5bb7.md)<br>[offset](https://developer.mozilla.org/en-US/docs/Web/JavaScript/Reference/Global_Objects/Temporal/ZonedDateTime/offset)<br>[offsetNanoseconds](https://developer.mozilla.org/en-US/docs/Web/JavaScript/Reference/Global_Objects/Temporal/ZonedDateTime/offsetNanoseconds)<br>[hoursInDay](https://developer.mozilla.org/en-US/docs/Web/JavaScript/Reference/Global_Objects/Temporal/ZonedDateTime/hoursInDay)<br>[getTimeZoneTransition()](Web-JavaScript-Reference-Global_Objects-Temporal-ZonedDateTime-ge--874d6c3ea1.md)<br>[startOfDay()](https://developer.mozilla.org/en-US/docs/Web/JavaScript/Reference/Global_Objects/Temporal/ZonedDateTime/startOfDay)</td>
<td>N/A</td>
<td>N/A</td>
<td>N/A</td>
<td>N/A</td>
<td>N/A</td>
</tr>
<tr>
<th>Epoch time</th>
<td>[epochMilliseconds](https://developer.mozilla.org/en-US/docs/Web/JavaScript/Reference/Global_Objects/Temporal/Instant/epochMilliseconds)<br>[epochNanoseconds](https://developer.mozilla.org/en-US/docs/Web/JavaScript/Reference/Global_Objects/Temporal/Instant/epochNanoseconds)</td>
<td>[epochMilliseconds](https://developer.mozilla.org/en-US/docs/Web/JavaScript/Reference/Global_Objects/Temporal/ZonedDateTime/epochMilliseconds)<br>[epochNanoseconds](https://developer.mozilla.org/en-US/docs/Web/JavaScript/Reference/Global_Objects/Temporal/ZonedDateTime/epochNanoseconds)</td>
<td>N/A</td>
<td>N/A</td>
<td>N/A</td>
<td>N/A</td>
<td>N/A</td>
</tr>
</tbody>
</table>

### Conversion between classes

The table below summarizes all conversion methods that exist on each class.

<table>
<tbody>
<tr>
<td rowspan="2" colspan="2"></td>
<td colspan="7">How to convert from...</td>
</tr>
<tr>
<th><code>Instant</code></th>
<th><code>ZonedDateTime</code></th>
<th><code>PlainDateTime</code></th>
<th><code>PlainDate</code></th>
<th><code>PlainTime</code></th>
<th><code>PlainYearMonth</code></th>
<th><code>PlainMonthDay</code></th>
</tr>
<tr><td rowspan="7">to...</td><th><code>Instant</code></th><td>/</td><td>[toInstant()](https://developer.mozilla.org/en-US/docs/Web/JavaScript/Reference/Global_Objects/Temporal/ZonedDateTime/toInstant)</td><td colspan="5">Convert to <code>ZonedDateTime</code> first</td></tr>
<tr><th><code>ZonedDateTime</code></th><td>[toZonedDateTimeISO()](https://developer.mozilla.org/en-US/docs/Web/JavaScript/Reference/Global_Objects/Temporal/Instant/toZonedDateTimeISO)</td><td>/</td><td>[toZonedDateTime()](Web-JavaScript-Reference-Global_Objects-Temporal-PlainDateTime-to--31fa458702.md)</td><td>[toZonedDateTime()](Web-JavaScript-Reference-Global_Objects-Temporal-PlainDate-toZone--97fc063a39.md)</td><td>[PlainDate#toZonedDateTime()](Web-JavaScript-Reference-Global_Objects-Temporal-PlainDate-toZone--97fc063a39.md) (pass as argument)</td><td rowspan="2" colspan="2">Convert to <code>PlainDate</code> first</td></tr>
<tr><th><code>PlainDateTime</code></th><td rowspan="5">Convert to <code>ZonedDateTime</code> first</td><td>[toPlainDateTime()](https://developer.mozilla.org/en-US/docs/Web/JavaScript/Reference/Global_Objects/Temporal/ZonedDateTime/toPlainDateTime)</td><td>/</td><td>[toPlainDateTime()](https://developer.mozilla.org/en-US/docs/Web/JavaScript/Reference/Global_Objects/Temporal/PlainDate/toPlainDateTime)</td><td>[PlainDate#toPlainDateTime()](https://developer.mozilla.org/en-US/docs/Web/JavaScript/Reference/Global_Objects/Temporal/PlainDate/toPlainDateTime) (pass as argument)</td></tr>
<tr><th><code>PlainDate</code></th><td>[toPlainDate()](https://developer.mozilla.org/en-US/docs/Web/JavaScript/Reference/Global_Objects/Temporal/ZonedDateTime/toPlainDate)</td><td>[toPlainDate()](https://developer.mozilla.org/en-US/docs/Web/JavaScript/Reference/Global_Objects/Temporal/PlainDateTime/toPlainDate)</td><td>/</td><td>No overlap in information</td><td>[toPlainDate()](https://developer.mozilla.org/en-US/docs/Web/JavaScript/Reference/Global_Objects/Temporal/PlainYearMonth/toPlainDate)</td><td>[toPlainDate()](Web-JavaScript-Reference-Global_Objects-Temporal-PlainMonthDay-to--fe911a9b54.md)</td></tr>
<tr><th><code>PlainTime</code></th><td>[toPlainTime()](https://developer.mozilla.org/en-US/docs/Web/JavaScript/Reference/Global_Objects/Temporal/ZonedDateTime/toPlainTime)</td><td>[toPlainTime()](https://developer.mozilla.org/en-US/docs/Web/JavaScript/Reference/Global_Objects/Temporal/PlainDateTime/toPlainTime)</td><td>No overlap in information</td><td>/</td><td colspan="2">No overlap in information</td></tr>
<tr><th><code>PlainYearMonth</code></th><td rowspan="2" colspan="2">Convert to <code>PlainDate</code> first</td><td>[toPlainYearMonth()](https://developer.mozilla.org/en-US/docs/Web/JavaScript/Reference/Global_Objects/Temporal/PlainDate/toPlainYearMonth)</td><td rowspan="2">No overlap in information</td><td>/</td><td>Convert to <code>PlainDate</code> first</td></tr>
<tr><th><code>PlainMonthDay</code></th><td>[toPlainMonthDay()](https://developer.mozilla.org/en-US/docs/Web/JavaScript/Reference/Global_Objects/Temporal/PlainDate/toPlainMonthDay)</td><td>Convert to <code>PlainDate</code> first</td><td>/</td></tr>
</tbody>
</table>

With these tables, you should have a basic idea of how to navigate the `Temporal` API.

### Calendars

A calendar is a way to organize days, typically into periods of weeks, months, years, and eras. Most of the world uses the Gregorian calendar, but there are many other calendars in use, especially in religious and cultural contexts. By default, all calendar-aware `Temporal` objects use the ISO 8601 calendar system, which is based on the Gregorian calendar and defines additional week-numbering rules. [`Intl.supportedValuesOf()`](Web-JavaScript-Reference-Global_Objects-Intl-supportedValuesOf--821e711428.md) lists most of the calendars likely to be supported by browsers. Here we provide a brief overview of how calendar systems are formed to help you internalize what factors may vary between calendars.

There are three prominent periodic events on Earth: its rotation around the sun (365.242 days for one revolution), the moon's rotation around the Earth (29.53 days from new moon to new moon), and its rotation around its axis (24 hours from sunrise to sunrise). Every culture has the same measure of a "day", which is 24 hours. Occasional changes such as daylight saving time are not part of the calendar, but are part of the [time zone](Web-JavaScript-Reference-Global_Objects-Temporal-ZonedDateTime--d4f5d3050d.md)'s information.

- Some calendars primarily define one year as 365.242 days on average, by defining years to have 365 days, and adding an extra day, the _leap day_, about every 4 years. Then, the year may be further divided into parts called months. These calendars are called _solar calendars_. The Gregorian calendar and the Solar Hijri calendar are solar calendars.
- Some calendars primarily define one month as 29.5 days on average, by defining months to alternate between 29 and 30 days. Then, 12 months may be grouped into a year of 354 days. These calendars are called _lunar calendars_. The Islamic calendar is a lunar calendar. Because a lunar year is artificial and does not correlate with the season cycle, lunar calendars are generally rarer.
- Some calendars also primarily define months based on lunar cycles, like lunar calendars. Then, to compensate for the 11-day discrepancy with the solar year, an extra month, the _leap month_, is added about every 3 years. These calendars are called _lunisolar calendars_. The Hebrew calendar and the Chinese calendar are lunisolar calendars.

In `Temporal`, every date under one calendar system is uniquely identified by three components: `year`, `month`, and `day`. While `year` is typically a positive integer, it may also be zero or negative, and increases monotonically with time. The year `1` (or `0`, if it exists) is known as the calendar epoch, and is arbitrary for each calendar. `month` is a positive integer that increments by 1 every time, starting at `1` and ending at `date.monthsInYear`, then resetting back to `1` as the year advances. `day` is also a positive integer, but it may not start at 1 or increment by 1 every time, because political changes may cause days to be skipped or repeated. But in general, `day` monotonically increases and resets as the month advances.

In addition to `year`, a year can also be uniquely identified by the combination of `era` and `eraYear`, for calendars that use eras. For example, the Gregorian calendar uses the era "CE" (Common Era) and "BCE" (Before Common Era), and the year `-1` is the same as `{ era: "bce", eraYear: 2 }` (note that year `0` always exists for all calendars; for the Gregorian calendar, it corresponds to 1 BCE due to [astronomical year numbering](https://en.wikipedia.org/wiki/Astronomical_year_numbering)). `era` is a lowercase string, and `eraYear` is an arbitrary integer that may be zero or negative, or even decrease with time (usually for the oldest era).

> [!NOTE]
> Always use `era` and `eraYear` as a pair; don't use one property without also using the other. In addition, to avoid conflicts, don't combine `year` and `era`/`eraYear` when designating a year. Pick one year representation and use it consistently.
>
> Be careful of the following incorrect assumptions about years:
>
> - Don't assume that `era` and `eraYear` are always present; they may be `undefined`.
> - Don't assume that `era` is a user-friendly string; use `toLocaleString()` to format your date instead.
> - Don't assume that two `year` values from different calendars are comparable; use the `compare()` static method instead.
> - Don't assume that years have 365/366 days and 12 months; use `daysInYear` and `monthsInYear` instead.
> - Don't assume that leap years (`inLeapYear` is `true`) have one extra day; they may have an extra month.

In addition to `month`, a month in a year can also be uniquely identified by the `monthCode`. `monthCode` usually maps to the month's name, but `month` does not. For example, in the case of lunisolar calendars, two months with the same `monthCode`, where one belongs to a leap year and the other one does not, will have different `month` values if they come after the leap month, due to the insertion of an extra month.

> [!NOTE]
> To avoid conflicts, don't combine `month` and `monthCode` when designating a month. Pick one month representation and use it consistently. `month` is more useful if you need the order of months in a year (e.g., when looping through the months), while `monthCode` is more useful if you need the name of the month (e.g., when storing birthdays).
>
> Be careful of the following incorrect assumptions about months:
>
> - Don't assume that `monthCode` and `month` always correspond.
> - Don't assume the number of days in a month; use `daysInMonth` instead.
> - Don't assume that `monthCode` is a user-friendly string; use `toLocaleString()` to format your date instead.
> - Generally, don't cache the name of months in an array or object. Even though `monthCode` usually maps to the month's name within one calendar, we recommend always computing the month's name using, for example, `date.toLocaleString("en-US", { calendar: date.calendarId, month: "long" })`.

In addition to `day` (which is a month-based index), a day in a year can also be uniquely identified by the `dayOfYear`. `dayOfYear` is a positive integer that increments by 1 every time, starting at `1` and ending at `date.daysInYear`.

The concept of a "week" is not connected with any astronomical event, but is a cultural construct. While the most common length is `7` days, weeks can also have 4, 5, 6, 8, or more days — or even lack a fixed number of days altogether. To get the specific number of days of the week of a date, use the date's `daysInWeek`. `Temporal` identifies weeks by the combination of `weekOfYear` and `yearOfWeek`. `weekOfYear` is a positive integer that increments by 1 every time, starting at `1`, then resetting back to `1` as the year advances. `yearOfWeek` is generally the same as `year`, but may be different at the start or end of each year, because one week may cross two years, and `yearOfWeek` picks one of the two years based on the calendar's rules.

> [!NOTE]
> Always use `weekOfYear` and `yearOfWeek` as a pair; don't use `weekOfYear` and `year`.
>
> Be careful of the following incorrect assumptions about weeks:
>
> - Don't assume that `weekOfYear` and `yearOfWeek` are always present; they may be `undefined`.
> - Don't assume that weeks are always 7 days long; use `daysInWeek` instead.
> - Note that the current `Temporal` API does not support year-week dates, so you can't construct dates using these properties or serialize dates to year-week representations. They are only informational properties.

### RFC 9557 format

All `Temporal` classes can be serialized and deserialized using the format specified in [RFC 9557](https://datatracker.ietf.org/doc/html/rfc9557), which is based on [ISO 8601 / RFC 3339](https://datatracker.ietf.org/doc/html/rfc3339). The format, in its full form, is as follows (spaces are only for readability and should not be present in the actual string):

```plain
YYYY-MM-DD T HH:mm:ss.sssssssss Z/±HH:mm [time_zone_id] [u-ca=calendar_id]
```

Different classes have different requirements for the presence of each component, so you will find a section titled "RFC 9557 format" in each class's documentation, which specifies the format recognized by that class.

This is very similar to the [date time string format](Web-JavaScript-Reference-Global_Objects-Date--efe0dc9010.md) used by [Date](Web-JavaScript-Reference-Global_Objects-Date--efe0dc9010.md), which is also based on ISO 8601. The main addition is the ability to specify micro- and nanosecond components, and the ability to specify the time zone and calendar system.

### Representable dates

All `Temporal` objects that represent a specific calendar date impose a similar limit on the range of representable dates, which is ±10<sup>8</sup> days (inclusive) from the Unix epoch, or the range of instants from `-271821-04-20T00:00:00` to `+275760-09-13T00:00:00`. This is the same range as [valid dates](Web-JavaScript-Reference-Global_Objects-Date--efe0dc9010.md). More specifically:

- [Temporal.Instant](Web-JavaScript-Reference-Global_Objects-Temporal-Instant--95a8ac49f3.md) and [Temporal.ZonedDateTime](Web-JavaScript-Reference-Global_Objects-Temporal-ZonedDateTime--d4f5d3050d.md) apply this limit directly on its `epochNanoseconds` value.
- [Temporal.PlainDateTime](Web-JavaScript-Reference-Global_Objects-Temporal-PlainDateTime--6561d8d7ee.md) interprets the date-time in the UTC time zone and requires it to be ±(10<sup>8</sup> + 1) days (exclusive) from the Unix epoch, so its valid range is `-271821-04-19T00:00:00` to `+275760-09-14T00:00:00`, exclusive. This allows any `ZonedDateTime` to be converted to a `PlainDateTime` regardless of its offset.
- [Temporal.PlainDate](Web-JavaScript-Reference-Global_Objects-Temporal-PlainDate--1f5897ab8a.md) applies the same check as `PlainDateTime` to the noon (`12:00:00`) of that date, so its valid range is `-271821-04-19` to `+275760-09-13`. This allows any `PlainDateTime` to be converted to a `PlainDate` regardless of its time, and vice versa.
- [Temporal.PlainYearMonth](Web-JavaScript-Reference-Global_Objects-Temporal-PlainYearMonth--23d756d1ee.md) has the valid range of `-271821-04` to `+275760-09`. This allows any `PlainDate` to be converted to a `PlainYearMonth` regardless of its date (except if a non-ISO month's first day falls in the ISO month `-271821-03`).

The `Temporal` objects will refuse to construct an instance representing a date/time beyond this limit. This includes:

- Using the constructor or `from()` static method.
- Using the `with()` method to update calendar fields.
- Using `add()`, `subtract()`, `round()`, or any other method to derive new instances.

## Static properties

- [Temporal.Duration](Web-JavaScript-Reference-Global_Objects-Temporal-Duration--95e3caaa8f.md)
  - : Represents a difference between two time points, which can be used in date/time arithmetic. It is fundamentally represented as a combination of years, months, weeks, days, hours, minutes, seconds, milliseconds, microseconds, and nanoseconds values.
- [Temporal.Instant](Web-JavaScript-Reference-Global_Objects-Temporal-Instant--95a8ac49f3.md)
  - : Represents a unique point in time, with nanosecond precision. It is fundamentally represented as the number of nanoseconds since the Unix epoch (midnight at the beginning of January 1, 1970, UTC), without any time zone or calendar system.
- [Temporal.Now](Web-JavaScript-Reference-Global_Objects-Temporal-Now--b068d17a72.md)
  - : Provides methods for getting the current time in various formats.
- [Temporal.PlainDate](Web-JavaScript-Reference-Global_Objects-Temporal-PlainDate--1f5897ab8a.md)
  - : Represents a calendar date (a date without a time or time zone); for example, an event on a calendar which happens during the whole day no matter which time zone it's happening in. It is fundamentally represented as an ISO 8601 calendar date, with year, month, and day fields, and an associated calendar system.
- [Temporal.PlainDateTime](Web-JavaScript-Reference-Global_Objects-Temporal-PlainDateTime--6561d8d7ee.md)
  - : Represents a date (calendar date) and time (wall-clock time) without a time zone. It is fundamentally represented as a combination of a [date](Web-JavaScript-Reference-Global_Objects-Temporal-PlainDate--1f5897ab8a.md) (with an associated calendar system) and a [time](Web-JavaScript-Reference-Global_Objects-Temporal-PlainTime--0ec99845fd.md).
- [Temporal.PlainMonthDay](Web-JavaScript-Reference-Global_Objects-Temporal-PlainMonthDay--5da041b42c.md)
  - : Represents the month and day of a calendar date, without a year or time zone; for example, an event on a calendar that recurs every year and happens during the whole day. It is fundamentally represented as an ISO 8601 calendar date, with year, month, and day fields, and an associated calendar system. The year is used to disambiguate the month-day in non-ISO calendar systems.
- [Temporal.PlainTime](Web-JavaScript-Reference-Global_Objects-Temporal-PlainTime--0ec99845fd.md)
  - : Represents a time without a date or time zone; for example, a recurring event that happens at the same time every day. It is fundamentally represented as a combination of hour, minute, second, millisecond, microsecond, and nanosecond values.
- [Temporal.PlainYearMonth](Web-JavaScript-Reference-Global_Objects-Temporal-PlainYearMonth--23d756d1ee.md)
  - : Represents the year and month of a calendar date, without a day or time zone; for example, an event on a calendar that happens during the whole month. It is fundamentally represented as an ISO 8601 calendar date, with year, month, and day fields, and an associated calendar system. The day is used to disambiguate the year-month in non-ISO calendar systems.
- [Temporal.ZonedDateTime](Web-JavaScript-Reference-Global_Objects-Temporal-ZonedDateTime--d4f5d3050d.md)
  - : Represents a date and time with a time zone. It is fundamentally represented as a combination of an [instant](Web-JavaScript-Reference-Global_Objects-Temporal-Instant--95a8ac49f3.md), a time zone, and a calendar system.
- `Temporal[Symbol.toStringTag]`
  - : The initial value of the [`[Symbol.toStringTag]`](Web-JavaScript-Reference-Global_Objects-Symbol-toStringTag--37edc488fc.md) property is the string `"Temporal"`. This property is used in [Object.prototype.toString()](https://developer.mozilla.org/en-US/docs/Web/JavaScript/Reference/Global_Objects/Object/prototype/toString).

## Specifications

[Specification links — open upstream](https://developer.mozilla.org/en-US/docs/Web/JavaScript/Reference/Global_Objects/Temporal)

## Browser compatibility

[Browser compatibility table — open upstream](https://developer.mozilla.org/en-US/docs/Web/JavaScript/Reference/Global_Objects/Temporal)

## See also

- [Intl.DateTimeFormat](Web-JavaScript-Reference-Global_Objects-Intl-DateTimeFormat--5e159bf561.md)
- [Intl.RelativeTimeFormat](Web-JavaScript-Reference-Global_Objects-Intl-RelativeTimeFormat--d31d02b385.md)
- [Intl.DurationFormat](Web-JavaScript-Reference-Global_Objects-Intl-DurationFormat--97542aa8f3.md)
- [Temporal polyfill by proposal champions](https://www.npmjs.com/package/@js-temporal/polyfill)
- [Temporal polyfill by FullCalendar](https://www.npmjs.com/package/temporal-polyfill)
