---
title: MDN — Date
date: '2026-10-24'
tags:
- research
- studio-knowledge
- mdn
type: imported-reference
source_url: https://developer.mozilla.org/en-US/docs/Web/JavaScript/Reference/Global_Objects/Date
source_revision: c6a89971a820ca6b76479a7ffc1b32c09aae2415
source_sha256: 6a2e703c64f63d544508c9f57826961928c1cfed370d5905b8d65ec840982ff1
review_status: automatically-converted; not individually manually studied
implementation_status: examples not executed
license: CC-BY-SA-2.5 prose; code terms depend on original date
platform: Web APIs and studio tooling; not Roblox APIs
source_prose_words: 2928
---

# MDN — Date

Related: [Topic index](INDEX.md) · [Scope and conversion guide](../READ%20ME.md) · [Testing](../learn_web_development/Learn_web_development-Extensions-Testing--c312b23a91.md) · [Performance: now() method](../web-api/Web-API-Performance-now--d52a9670c0.md) · [Date() constructor](Web-JavaScript-Reference-Global_Objects-Date-Date--cedebb2cf8.md) · [Date.prototypeSymbol.toPrimitive()](Web-JavaScript-Reference-Global_Objects-Date-Symbol-toPrimitive--8e7efe92e4.md) · [Date.UTC()](Web-JavaScript-Reference-Global_Objects-Date-UTC--50c25dff71.md) · [Date.prototype.getTime()](Web-JavaScript-Reference-Global_Objects-Date-getTime--937f9a1567.md)

> **Evidence:** licensed primary reference, automatically converted from a pinned source. Not a manual study or a tested SMASH implementation. Web-specific syntax must not be pasted into Luau.

## Attribution and scope

Original authors: **MDN contributors**. [Canonical page](https://developer.mozilla.org/en-US/docs/Web/JavaScript/Reference/Global_Objects/Date) · [Pinned source](https://github.com/mdn/content/blob/c6a89971a820ca6b76479a7ffc1b32c09aae2415/files/en-us/web/javascript/reference/global_objects/date/index.md) · [Contributor history](https://github.com/mdn/content/commits/c6a89971a820ca6b76479a7ffc1b32c09aae2415/files/en-us/web/javascript/reference/global_objects/date/index.md).

Prose and this converted prose derivative: [CC BY-SA 2.5](https://creativecommons.org/licenses/by-sa/2.5/). Code examples have date-dependent CC0 or MIT terms; [complete upstream license](../Records/MDN-LICENSE.txt). Changes: local navigation, provenance metadata, template fallbacks and linked rather than copied media. Dynamic compatibility tables and executable samples are not bundled.

- page-type: `javascript-class`
- browser-compat: `javascript.builtins.Date`

## Reference text

JavaScript **`Date`** objects represent a single moment in time in a platform-independent format. `Date` objects encapsulate an integral number that represents milliseconds since the midnight at the beginning of January 1, 1970, UTC (the _epoch_).

> [!NOTE]
> With the introduction of the [Temporal](Web-JavaScript-Reference-Global_Objects-Temporal--e81a5185fd.md) API, the `Date` object is considered a legacy feature. Consider using `Temporal` for new code and migrate existing code over to it if possible (check the [browser compatibility](Web-JavaScript-Reference-Global_Objects-Temporal--e81a5185fd.md). We will be writing a usage guide soon!

## Description

### The epoch, timestamps, and invalid date

A JavaScript date is fundamentally specified as the time in milliseconds that has elapsed since the [epoch](https://tc39.es/ecma262/multipage/numbers-and-dates.html#sec-time-values-and-time-range), which is defined as the midnight at the beginning of January 1, 1970, UTC (equivalent to the [UNIX epoch](https://developer.mozilla.org/en-US/docs/Glossary/Unix_time)). This timestamp is _timezone-agnostic_ and uniquely defines an instant in history.

> [!NOTE]
> While the time value at the heart of a Date object is UTC, the basic methods to fetch the date and time or its components all work in the local (i.e., host system) time zone and offset.

The maximum timestamp representable by a `Date` object is slightly smaller than the maximum safe integer ([Number.MAX_SAFE_INTEGER](Web-JavaScript-Reference-Global_Objects-Number-MAX_SAFE_INTEGER--265351fe6b.md), which is 9,007,199,254,740,991). A `Date` object can represent a maximum of ±8,640,000,000,000,000 milliseconds, or ±100,000,000 (one hundred million) days, relative to the epoch. This is the range from April 20, 271821 BC to September 13, 275760 AD. Any attempt to represent a time outside this range results in the `Date` object holding a timestamp value of [`NaN`](Web-JavaScript-Reference-Global_Objects-NaN--9a3e878600.md), which is an "Invalid Date".

```js
console.log(new Date(8.64e15).toString()); // "Sat Sep 13 275760 00:00:00 GMT+0000 (Coordinated Universal Time)"
console.log(new Date(8.64e15 + 1).toString()); // "Invalid Date"
```

There are various methods that allow you to interact with the timestamp stored in the date:

- You can interact with the timestamp value directly using the [getTime()](Web-JavaScript-Reference-Global_Objects-Date-getTime--937f9a1567.md) and [setTime()](https://developer.mozilla.org/en-US/docs/Web/JavaScript/Reference/Global_Objects/Date/setTime) methods.
- The [valueOf()](Web-JavaScript-Reference-Global_Objects-Date-valueOf--1369f52dfa.md) and [`[Symbol.toPrimitive]()`](Web-JavaScript-Reference-Global_Objects-Date-Symbol-toPrimitive--8e7efe92e4.md) (when passed `"number"`) methods — which are automatically called in [number coercion](Web-JavaScript-Reference-Global_Objects-Number--8fce2cc365.md) — return the timestamp, causing `Date` objects to behave like their timestamps when used in number contexts.
- All static methods ([Date.now()](Web-JavaScript-Reference-Global_Objects-Date-now--7a37fbe147.md), [Date.parse()](Web-JavaScript-Reference-Global_Objects-Date-parse--a8f300daf6.md), and [Date.UTC()](Web-JavaScript-Reference-Global_Objects-Date-UTC--50c25dff71.md)) return timestamps instead of `Date` objects.
- The [Date()](Web-JavaScript-Reference-Global_Objects-Date-Date--cedebb2cf8.md) constructor can be called with a timestamp as the only argument.

### Date components and time zones

A date is represented internally as a single number, the _timestamp_. When interacting with it, the timestamp needs to be interpreted as a structured date-and-time representation. There are always two ways to interpret a timestamp: as a local time or as a Coordinated Universal Time (UTC), the global standard time defined by the World Time Standard. The local timezone is not stored in the date object, but is determined by the host environment (user's device).

> [!NOTE]
> UTC should not be confused with the [Greenwich Mean Time](https://en.wikipedia.org/wiki/Greenwich_Mean_Time) (GMT), because they are not always equal — this is explained in more detail in the linked Wikipedia page.

For example, the timestamp 0 represents a unique instant in history, but it can be interpreted in two ways:

- As a UTC time, it is midnight at the beginning of January 1, 1970, UTC,
- As a local time in New York (UTC-5), it is 19:00:00 on December 31, 1969.

The [getTimezoneOffset()](Web-JavaScript-Reference-Global_Objects-Date-getTimezoneOffset--9c11768311.md) method returns the difference between UTC and the local time in minutes. Note that the timezone offset does not only depend on the current timezone, but also on the time represented by the `Date` object, because of daylight saving time and historical changes. In essence, the timezone offset is the offset from UTC time, at the time represented by the `Date` object and at the location of the host environment.

There are two groups of `Date` methods: one group gets and sets various date components by interpreting the timestamp as a local time, while the other uses UTC.

<table class="standard-table">
  <thead>
    <tr>
      <th rowspan="2">Component</th>
      <th colspan="2">Local</th>
      <th colspan="2">UTC</th>
    </tr>
    <tr>
      <th>Get</th>
      <th>Set</th>
      <th>Get</th>
      <th>Set</th>
    </tr>
  </thead>
  <tbody>
    <tr>
      <td>Year</td>
      <td>[getFullYear()](https://developer.mozilla.org/en-US/docs/Web/JavaScript/Reference/Global_Objects/Date/getFullYear)</td>
      <td>[setFullYear()](Web-JavaScript-Reference-Global_Objects-Date-setFullYear--60d60b0e95.md)</td>
      <td>[getUTCFullYear()](https://developer.mozilla.org/en-US/docs/Web/JavaScript/Reference/Global_Objects/Date/getUTCFullYear)</td>
      <td>[setUTCFullYear()](Web-JavaScript-Reference-Global_Objects-Date-setUTCFullYear--69f165bd30.md)</td>
    </tr>
    <tr>
      <td>Month</td>
      <td>[getMonth()](https://developer.mozilla.org/en-US/docs/Web/JavaScript/Reference/Global_Objects/Date/getMonth)</td>
      <td>[setMonth()](Web-JavaScript-Reference-Global_Objects-Date-setMonth--20eca83466.md)</td>
      <td>[getUTCMonth()](https://developer.mozilla.org/en-US/docs/Web/JavaScript/Reference/Global_Objects/Date/getUTCMonth)</td>
      <td>[setUTCMonth()](Web-JavaScript-Reference-Global_Objects-Date-setUTCMonth--869b69b6e1.md)</td>
    </tr>
    <tr>
      <td>Date (of month)</td>
      <td>[getDate()](https://developer.mozilla.org/en-US/docs/Web/JavaScript/Reference/Global_Objects/Date/getDate)</td>
      <td>[setDate()](Web-JavaScript-Reference-Global_Objects-Date-setDate--fbdb81404b.md)</td>
      <td>[getUTCDate()](https://developer.mozilla.org/en-US/docs/Web/JavaScript/Reference/Global_Objects/Date/getUTCDate)</td>
      <td>[setUTCDate()](Web-JavaScript-Reference-Global_Objects-Date-setUTCDate--3856de5745.md)</td>
    </tr>
    <tr>
      <td>Hours</td>
      <td>[getHours()](https://developer.mozilla.org/en-US/docs/Web/JavaScript/Reference/Global_Objects/Date/getHours)</td>
      <td>[setHours()](Web-JavaScript-Reference-Global_Objects-Date-setHours--8ab505f132.md)</td>
      <td>[getUTCHours()](https://developer.mozilla.org/en-US/docs/Web/JavaScript/Reference/Global_Objects/Date/getUTCHours)</td>
      <td>[setUTCHours()](Web-JavaScript-Reference-Global_Objects-Date-setUTCHours--44e5bc22b1.md)</td>
    </tr>
    <tr>
      <td>Minutes</td>
      <td>[getMinutes()](https://developer.mozilla.org/en-US/docs/Web/JavaScript/Reference/Global_Objects/Date/getMinutes)</td>
      <td>[setMinutes()](Web-JavaScript-Reference-Global_Objects-Date-setMinutes--8e512dd608.md)</td>
      <td>[getUTCMinutes()](https://developer.mozilla.org/en-US/docs/Web/JavaScript/Reference/Global_Objects/Date/getUTCMinutes)</td>
      <td>[setUTCMinutes()](Web-JavaScript-Reference-Global_Objects-Date-setUTCMinutes--0cadfb16ec.md)</td>
    </tr>
    <tr>
      <td>Seconds</td>
      <td>[getSeconds()](https://developer.mozilla.org/en-US/docs/Web/JavaScript/Reference/Global_Objects/Date/getSeconds)</td>
      <td>[setSeconds()](Web-JavaScript-Reference-Global_Objects-Date-setSeconds--2716dcde48.md)</td>
      <td>[getUTCSeconds()](https://developer.mozilla.org/en-US/docs/Web/JavaScript/Reference/Global_Objects/Date/getUTCSeconds)</td>
      <td>[setUTCSeconds()](Web-JavaScript-Reference-Global_Objects-Date-setUTCSeconds--f77ab2b751.md)</td>
    </tr>
    <tr>
      <td>Milliseconds</td>
      <td>[getMilliseconds()](https://developer.mozilla.org/en-US/docs/Web/JavaScript/Reference/Global_Objects/Date/getMilliseconds)</td>
      <td>[setMilliseconds()](Web-JavaScript-Reference-Global_Objects-Date-setMilliseconds--c4f2ebf23b.md)</td>
      <td>[getUTCMilliseconds()](https://developer.mozilla.org/en-US/docs/Web/JavaScript/Reference/Global_Objects/Date/getUTCMilliseconds)</td>
      <td>[setUTCMilliseconds()](https://developer.mozilla.org/en-US/docs/Web/JavaScript/Reference/Global_Objects/Date/setUTCMilliseconds)</td>
    </tr>
    <tr>
      <td>Day (of week)</td>
      <td>[getDay()](https://developer.mozilla.org/en-US/docs/Web/JavaScript/Reference/Global_Objects/Date/getDay)</td>
      <td>N/A</td>
      <td>[getUTCDay()](https://developer.mozilla.org/en-US/docs/Web/JavaScript/Reference/Global_Objects/Date/getUTCDay)</td>
      <td>N/A</td>
    </tr>
  </tbody>
</table>

The [Date()](Web-JavaScript-Reference-Global_Objects-Date-Date--cedebb2cf8.md) constructor can be called with two or more arguments, in which case they are interpreted as the year, month, day, hour, minute, second, and millisecond, respectively, in local time. [Date.UTC()](Web-JavaScript-Reference-Global_Objects-Date-UTC--50c25dff71.md) works similarly, but it interprets the components as UTC time and also accepts a single argument representing the year.

> [!NOTE]
> Some methods, including the `Date()` constructor, `Date.UTC()`, and the deprecated [getYear()](https://developer.mozilla.org/en-US/docs/Web/JavaScript/Reference/Global_Objects/Date/getYear)/[setYear()](https://developer.mozilla.org/en-US/docs/Web/JavaScript/Reference/Global_Objects/Date/setYear) methods, interpret a two-digit year as a year in the 1900s. For example, `new Date(99, 5, 24)` is interpreted as June 24, 1999, not June 24, 99. See [Interpretation of two-digit years](#interpretation_of_two-digit_years) for more information.

When a segment overflows or underflows its expected range, it usually "carries over to" or "borrows from" the higher segment. For example, if the month is set to 12 (months are zero-based, so December is 11), it becomes the January of the next year. If the day of month is set to 0, it becomes the last day of the previous month. This also applies to dates specified with the [date time string format](#date_time_string_format).

When attempting to set the local time to a time falling within an offset transition (usually daylight saving time), the exact time is derived using the same behavior as `Temporal`'s [`disambiguation: "compatible"`](Web-JavaScript-Reference-Global_Objects-Temporal-ZonedDateTime--d4f5d3050d.md) option. That is, if the local time corresponds to two instants, the earlier one is chosen; if the local time does not exist (there is a gap), we go forward by the gap duration.

```js
// Assume America/New_York local time zone
// 2024-03-10 02:30 is within the spring-forward transition and does not exist
// 01:59 (UTC-5) jumps to 03:00 (UTC-4), so 02:30 moves forward by one hour
console.log(new Date(2024, 2, 10, 2, 30).toString());
// Sun Mar 10 2024 03:30:00 GMT-0400 (Eastern Daylight Time)

// 2024-11-03 01:30 is within the fall-back transition and exists twice
// 01:59 (UTC-4) jumps to 01:00 (UTC-5), so the earlier 01:30 (UTC-4) is chosen
console.log(new Date(2024, 10, 3, 1, 30).toString());
// Sun Nov 03 2024 01:30:00 GMT-0400 (Eastern Daylight Time)
```

### Date time string format

There are many ways to format a date as a string. The JavaScript specification only specifies one format to be universally supported: the [_date time string format_](https://tc39.es/ecma262/multipage/numbers-and-dates.html#sec-date-time-string-format), a simplification of the ISO 8601 calendar date extended format. The format is as follows:

```plain
YYYY-MM-DDTHH:mm:ss.sssZ
```

- `YYYY` is the year, with four digits (`0000` to `9999`), or as an _expanded year_ of `+` or `-` followed by six digits. The sign is required for expanded years. `-000000` is explicitly disallowed as a valid year.
- `MM` is the month, with two digits (`01` to `12`). Defaults to `01`.
- `DD` is the day of the month, with two digits (`01` to `31`). Defaults to `01`.
- `T` is a literal character, which indicates the beginning of the _time_ part of the string. The `T` is required when specifying the time part.
- `HH` is the hour, with two digits (`00` to `23`). As a special case, `24:00:00` is allowed, and is interpreted as midnight at the beginning of the next day. Defaults to `00`.
- `mm` is the minute, with two digits (`00` to `59`). Defaults to `00`.
- `ss` is the second, with two digits (`00` to `59`). Defaults to `00`.
- `sss` is the millisecond, with three digits (`000` to `999`). Defaults to `000`.
- `Z` is the timezone offset, which can either be the literal character `Z` (indicating UTC), or `+` or `-` followed by `HH:mm`, the offset in hours and minutes from UTC.

Various components can be omitted, so the following are all valid:

- Date-only form: `YYYY`, `YYYY-MM`, `YYYY-MM-DD`
- Date-time form: one of the above date-only forms, followed by `T`, followed by `HH:mm`, `HH:mm:ss`, or `HH:mm:ss.sss`. Each combination can be followed by a time zone offset.

For example, `"2011-10-10"` (_date-only_ form), `"2011-10-10T14:48:00"` (_date-time_ form), or `"2011-10-10T14:48:00.000+09:00"` (_date-time_ form with milliseconds and time zone) are all valid date time strings.

When the time zone offset is absent, **date-only forms are interpreted as a UTC time and date-time forms are interpreted as a local time.** The interpretation as a UTC time is due to a historical spec error that was not consistent with ISO 8601 but could not be changed due to web compatibility. See [Broken Parser – A Web Reality Issue](https://maggiepint.com/2017/04/11/fixing-javascript-date-web-compatibility-and-reality/).

[Date.parse()](Web-JavaScript-Reference-Global_Objects-Date-parse--a8f300daf6.md) and the [Date()](Web-JavaScript-Reference-Global_Objects-Date-Date--cedebb2cf8.md) constructor both accept strings in the date time string format as input. Furthermore, implementations are allowed to support other date formats when the input fails to match this format.

The [toISOString()](https://developer.mozilla.org/en-US/docs/Web/JavaScript/Reference/Global_Objects/Date/toISOString) method returns a string representation of the date in the date time string format, with the time zone offset always set to `Z` (UTC).

> [!NOTE]
> You are encouraged to make sure your input conforms to the date time string format above for maximum compatibility, because support for other formats is not guaranteed. However, there are some formats that are supported in all major implementations — like [RFC 2822](https://www.rfc-editor.org/rfc/rfc2822.html) format — in which case their usage can be acceptable. Always conduct [cross-browser tests](../learn_web_development/Learn_web_development-Extensions-Testing--c312b23a91.md) to ensure your code works in all target browsers. A library can help if many different formats are to be accommodated.

Non-standard strings can be parsed in any way as desired by the implementation, including the time zone — most implementations use the local time zone by default. Implementations are not required to return invalid date for out-of-bounds date components, although they usually do. A string may have in-bounds date components (with the bounds defined above), but does not represent a date in reality (for example, "February 30"). Implementations behave inconsistently in this case. The [`Date.parse()`](Web-JavaScript-Reference-Global_Objects-Date-parse--a8f300daf6.md) page offers more examples about these non-standard cases.

### Other ways to format a date

- [toISOString()](https://developer.mozilla.org/en-US/docs/Web/JavaScript/Reference/Global_Objects/Date/toISOString) returns a string in the format `1970-01-01T00:00:00.000Z` (the date time string format introduced above, which is simplified [ISO 8601](https://en.wikipedia.org/wiki/ISO_8601)). [toJSON()](Web-JavaScript-Reference-Global_Objects-Date-toJSON--0328000b61.md) calls `toISOString()` and returns the result.
- [toString()](Web-JavaScript-Reference-Global_Objects-Date-toString--535437f7d6.md) returns a string in the format `Thu Jan 01 1970 00:00:00 GMT+0000 (Coordinated Universal Time)`, while [toDateString()](Web-JavaScript-Reference-Global_Objects-Date-toDateString--0fd121f978.md) and [toTimeString()](Web-JavaScript-Reference-Global_Objects-Date-toTimeString--1e30baac67.md) return the date and time parts of the string, respectively. [`[Symbol.toPrimitive]()`](Web-JavaScript-Reference-Global_Objects-Date-Symbol-toPrimitive--8e7efe92e4.md) (when passed `"string"` or `"default"`) calls `toString()` and returns the result.
- [toUTCString()](Web-JavaScript-Reference-Global_Objects-Date-toUTCString--60a4eb6e3d.md) returns a string in the format `Thu, 01 Jan 1970 00:00:00 GMT` (generalized [RFC 7231](https://www.rfc-editor.org/rfc/rfc7231.html)).
- [toLocaleDateString()](Web-JavaScript-Reference-Global_Objects-Date-toLocaleDateString--9367cd3d80.md), [toLocaleTimeString()](Web-JavaScript-Reference-Global_Objects-Date-toLocaleTimeString--d16248562a.md), and [toLocaleString()](Web-JavaScript-Reference-Global_Objects-Date-toLocaleString--a16ad88566.md) use locale-specific date and time formats, usually provided by the [`Intl`](Web-JavaScript-Reference-Global_Objects-Intl--280c28db7b.md) API.

See the [Formats of `toString` method return values](#formats_of_tostring_method_return_values) section for examples.

## Constructor

- [Date()](Web-JavaScript-Reference-Global_Objects-Date-Date--cedebb2cf8.md)
  - : When called as a constructor, returns a new `Date` object. When called as a function, returns a string representation of the current date and time.

## Static methods

- [Date.now()](Web-JavaScript-Reference-Global_Objects-Date-now--7a37fbe147.md)
  - : Returns the numeric value corresponding to the current time—the number of milliseconds since January 1, 1970 00:00:00 UTC, with leap seconds ignored.
- [Date.parse()](Web-JavaScript-Reference-Global_Objects-Date-parse--a8f300daf6.md)
  - : Parses a string representation of a date and returns the number of milliseconds since January 1, 1970 00:00:00 UTC, with leap seconds ignored.
- [Date.UTC()](Web-JavaScript-Reference-Global_Objects-Date-UTC--50c25dff71.md)
  - : Accepts the same parameters as the longest form of the constructor (i.e., 2 to 7) and returns the number of milliseconds since January 1, 1970 00:00:00 UTC, with leap seconds ignored.

## Instance properties

These properties are defined on `Date.prototype` and shared by all `Date` instances.

- [Date.prototype.constructor](Web-JavaScript-Reference-Global_Objects-Object-constructor--1d621e169f.md)
  - : The constructor function that created the instance object. For `Date` instances, the initial value is the [Date](Web-JavaScript-Reference-Global_Objects-Date-Date--cedebb2cf8.md) constructor.

## Instance methods

- [Date.prototype.getDate()](https://developer.mozilla.org/en-US/docs/Web/JavaScript/Reference/Global_Objects/Date/prototype/getDate)
  - : Returns the day of the month (`1` – `31`) for the specified date according to local time.
- [Date.prototype.getDay()](https://developer.mozilla.org/en-US/docs/Web/JavaScript/Reference/Global_Objects/Date/prototype/getDay)
  - : Returns the day of the week (`0` – `6`) for the specified date according to local time.
- [Date.prototype.getFullYear()](https://developer.mozilla.org/en-US/docs/Web/JavaScript/Reference/Global_Objects/Date/prototype/getFullYear)
  - : Returns the year (4 digits for 4-digit years) of the specified date according to local time.
- [Date.prototype.getHours()](https://developer.mozilla.org/en-US/docs/Web/JavaScript/Reference/Global_Objects/Date/prototype/getHours)
  - : Returns the hour (`0` – `23`) in the specified date according to local time.
- [Date.prototype.getMilliseconds()](https://developer.mozilla.org/en-US/docs/Web/JavaScript/Reference/Global_Objects/Date/prototype/getMilliseconds)
  - : Returns the milliseconds (`0` – `999`) in the specified date according to local time.
- [Date.prototype.getMinutes()](https://developer.mozilla.org/en-US/docs/Web/JavaScript/Reference/Global_Objects/Date/prototype/getMinutes)
  - : Returns the minutes (`0` – `59`) in the specified date according to local time.
- [Date.prototype.getMonth()](https://developer.mozilla.org/en-US/docs/Web/JavaScript/Reference/Global_Objects/Date/prototype/getMonth)
  - : Returns the month (`0` – `11`) in the specified date according to local time.
- [Date.prototype.getSeconds()](https://developer.mozilla.org/en-US/docs/Web/JavaScript/Reference/Global_Objects/Date/prototype/getSeconds)
  - : Returns the seconds (`0` – `59`) in the specified date according to local time.
- [Date.prototype.getTime()](https://developer.mozilla.org/en-US/docs/Web/JavaScript/Reference/Global_Objects/Date/prototype/getTime)
  - : Returns the numeric value of the specified date as the number of milliseconds since January 1, 1970 00:00:00 UTC. (Negative values are returned for prior times.)
- [Date.prototype.getTimezoneOffset()](https://developer.mozilla.org/en-US/docs/Web/JavaScript/Reference/Global_Objects/Date/prototype/getTimezoneOffset)
  - : Returns the time-zone offset in minutes for the current locale.
- [Date.prototype.getUTCDate()](https://developer.mozilla.org/en-US/docs/Web/JavaScript/Reference/Global_Objects/Date/prototype/getUTCDate)
  - : Returns the day (date) of the month (`1` – `31`) in the specified date according to universal time.
- [Date.prototype.getUTCDay()](https://developer.mozilla.org/en-US/docs/Web/JavaScript/Reference/Global_Objects/Date/prototype/getUTCDay)
  - : Returns the day of the week (`0` – `6`) in the specified date according to universal time.
- [Date.prototype.getUTCFullYear()](https://developer.mozilla.org/en-US/docs/Web/JavaScript/Reference/Global_Objects/Date/prototype/getUTCFullYear)
  - : Returns the year (4 digits for 4-digit years) in the specified date according to universal time.
- [Date.prototype.getUTCHours()](https://developer.mozilla.org/en-US/docs/Web/JavaScript/Reference/Global_Objects/Date/prototype/getUTCHours)
  - : Returns the hours (`0` – `23`) in the specified date according to universal time.
- [Date.prototype.getUTCMilliseconds()](https://developer.mozilla.org/en-US/docs/Web/JavaScript/Reference/Global_Objects/Date/prototype/getUTCMilliseconds)
  - : Returns the milliseconds (`0` – `999`) in the specified date according to universal time.
- [Date.prototype.getUTCMinutes()](https://developer.mozilla.org/en-US/docs/Web/JavaScript/Reference/Global_Objects/Date/prototype/getUTCMinutes)
  - : Returns the minutes (`0` – `59`) in the specified date according to universal time.
- [Date.prototype.getUTCMonth()](https://developer.mozilla.org/en-US/docs/Web/JavaScript/Reference/Global_Objects/Date/prototype/getUTCMonth)
  - : Returns the month (`0` – `11`) in the specified date according to universal time.
- [Date.prototype.getUTCSeconds()](https://developer.mozilla.org/en-US/docs/Web/JavaScript/Reference/Global_Objects/Date/prototype/getUTCSeconds)
  - : Returns the seconds (`0` – `59`) in the specified date according to universal time.
- [Date.prototype.getYear()](https://developer.mozilla.org/en-US/docs/Web/JavaScript/Reference/Global_Objects/Date/prototype/getYear) *[deprecated]*
  - : Returns the year (usually 2–3 digits) in the specified date according to local time. Use [getFullYear()](https://developer.mozilla.org/en-US/docs/Web/JavaScript/Reference/Global_Objects/Date/getFullYear) instead.
- [Date.prototype.setDate()](https://developer.mozilla.org/en-US/docs/Web/JavaScript/Reference/Global_Objects/Date/prototype/setDate)
  - : Sets the day of the month for a specified date according to local time.
- [Date.prototype.setFullYear()](https://developer.mozilla.org/en-US/docs/Web/JavaScript/Reference/Global_Objects/Date/prototype/setFullYear)
  - : Sets the full year (e.g., 4 digits for 4-digit years) for a specified date according to local time.
- [Date.prototype.setHours()](https://developer.mozilla.org/en-US/docs/Web/JavaScript/Reference/Global_Objects/Date/prototype/setHours)
  - : Sets the hours for a specified date according to local time.
- [Date.prototype.setMilliseconds()](https://developer.mozilla.org/en-US/docs/Web/JavaScript/Reference/Global_Objects/Date/prototype/setMilliseconds)
  - : Sets the milliseconds for a specified date according to local time.
- [Date.prototype.setMinutes()](https://developer.mozilla.org/en-US/docs/Web/JavaScript/Reference/Global_Objects/Date/prototype/setMinutes)
  - : Sets the minutes for a specified date according to local time.
- [Date.prototype.setMonth()](https://developer.mozilla.org/en-US/docs/Web/JavaScript/Reference/Global_Objects/Date/prototype/setMonth)
  - : Sets the month for a specified date according to local time.
- [Date.prototype.setSeconds()](https://developer.mozilla.org/en-US/docs/Web/JavaScript/Reference/Global_Objects/Date/prototype/setSeconds)
  - : Sets the seconds for a specified date according to local time.
- [Date.prototype.setTime()](https://developer.mozilla.org/en-US/docs/Web/JavaScript/Reference/Global_Objects/Date/prototype/setTime)
  - : Sets the `Date` object to the time represented by the number of milliseconds since January 1, 1970 00:00:00 UTC. Use negative numbers for times prior.
- [Date.prototype.setUTCDate()](https://developer.mozilla.org/en-US/docs/Web/JavaScript/Reference/Global_Objects/Date/prototype/setUTCDate)
  - : Sets the day of the month for a specified date according to universal time.
- [Date.prototype.setUTCFullYear()](https://developer.mozilla.org/en-US/docs/Web/JavaScript/Reference/Global_Objects/Date/prototype/setUTCFullYear)
  - : Sets the full year (e.g., 4 digits for 4-digit years) for a specified date according to universal time.
- [Date.prototype.setUTCHours()](https://developer.mozilla.org/en-US/docs/Web/JavaScript/Reference/Global_Objects/Date/prototype/setUTCHours)
  - : Sets the hour for a specified date according to universal time.
- [Date.prototype.setUTCMilliseconds()](https://developer.mozilla.org/en-US/docs/Web/JavaScript/Reference/Global_Objects/Date/prototype/setUTCMilliseconds)
  - : Sets the milliseconds for a specified date according to universal time.
- [Date.prototype.setUTCMinutes()](https://developer.mozilla.org/en-US/docs/Web/JavaScript/Reference/Global_Objects/Date/prototype/setUTCMinutes)
  - : Sets the minutes for a specified date according to universal time.
- [Date.prototype.setUTCMonth()](https://developer.mozilla.org/en-US/docs/Web/JavaScript/Reference/Global_Objects/Date/prototype/setUTCMonth)
  - : Sets the month for a specified date according to universal time.
- [Date.prototype.setUTCSeconds()](https://developer.mozilla.org/en-US/docs/Web/JavaScript/Reference/Global_Objects/Date/prototype/setUTCSeconds)
  - : Sets the seconds for a specified date according to universal time.
- [Date.prototype.setYear()](https://developer.mozilla.org/en-US/docs/Web/JavaScript/Reference/Global_Objects/Date/prototype/setYear) *[deprecated]*
  - : Sets the year (usually 2–3 digits) for a specified date according to local time. Use [setFullYear()](Web-JavaScript-Reference-Global_Objects-Date-setFullYear--60d60b0e95.md) instead.
- [Date.prototype.toDateString()](https://developer.mozilla.org/en-US/docs/Web/JavaScript/Reference/Global_Objects/Date/prototype/toDateString)
  - : Returns the "date" portion of the `Date` as a human-readable string like `'Thu Apr 12 2018'`.
- [Date.prototype.toISOString()](https://developer.mozilla.org/en-US/docs/Web/JavaScript/Reference/Global_Objects/Date/prototype/toISOString)
  - : Converts a date to a string following the ISO 8601 Extended Format.
- [Date.prototype.toJSON()](https://developer.mozilla.org/en-US/docs/Web/JavaScript/Reference/Global_Objects/Date/prototype/toJSON)
  - : Returns a string representing the `Date` using [toISOString()](https://developer.mozilla.org/en-US/docs/Web/JavaScript/Reference/Global_Objects/Date/toISOString). Intended to be implicitly called by [JSON.stringify()](Web-JavaScript-Reference-Global_Objects-JSON-stringify--ccf30de23e.md).
- [Date.prototype.toLocaleDateString()](https://developer.mozilla.org/en-US/docs/Web/JavaScript/Reference/Global_Objects/Date/prototype/toLocaleDateString)
  - : Returns a string with a locality sensitive representation of the date portion of this date based on system settings.
- [Date.prototype.toLocaleString()](https://developer.mozilla.org/en-US/docs/Web/JavaScript/Reference/Global_Objects/Date/prototype/toLocaleString)
  - : Returns a string with a locality-sensitive representation of this date. Overrides the [Object.prototype.toLocaleString()](https://developer.mozilla.org/en-US/docs/Web/JavaScript/Reference/Global_Objects/Object/prototype/toLocaleString) method.
- [Date.prototype.toLocaleTimeString()](https://developer.mozilla.org/en-US/docs/Web/JavaScript/Reference/Global_Objects/Date/prototype/toLocaleTimeString)
  - : Returns a string with a locality-sensitive representation of the time portion of this date, based on system settings.
- [Date.prototype.toString()](https://developer.mozilla.org/en-US/docs/Web/JavaScript/Reference/Global_Objects/Date/prototype/toString)
  - : Returns a string representing the specified `Date` object. Overrides the [Object.prototype.toString()](https://developer.mozilla.org/en-US/docs/Web/JavaScript/Reference/Global_Objects/Object/prototype/toString) method.
- [Date.prototype.toTemporalInstant()](https://developer.mozilla.org/en-US/docs/Web/JavaScript/Reference/Global_Objects/Date/prototype/toTemporalInstant)
  - : Returns a new [Temporal.Instant](Web-JavaScript-Reference-Global_Objects-Temporal-Instant--95a8ac49f3.md) object with the same [epochMilliseconds](https://developer.mozilla.org/en-US/docs/Web/JavaScript/Reference/Global_Objects/Temporal/Instant/epochMilliseconds) value as this date's [timestamp](#the_epoch_timestamps_and_invalid_date).
- [Date.prototype.toTimeString()](https://developer.mozilla.org/en-US/docs/Web/JavaScript/Reference/Global_Objects/Date/prototype/toTimeString)
  - : Returns the "time" portion of the `Date` as a human-readable string.
- [Date.prototype.toUTCString()](https://developer.mozilla.org/en-US/docs/Web/JavaScript/Reference/Global_Objects/Date/prototype/toUTCString)
  - : Converts a date to a string using the UTC timezone.
- [Date.prototype.valueOf()](https://developer.mozilla.org/en-US/docs/Web/JavaScript/Reference/Global_Objects/Date/prototype/valueOf)
  - : Returns the primitive value of a `Date` object. Overrides the [Object.prototype.valueOf()](https://developer.mozilla.org/en-US/docs/Web/JavaScript/Reference/Global_Objects/Object/prototype/valueOf) method.
- [`Date.prototype[Symbol.toPrimitive]()`](Web-JavaScript-Reference-Global_Objects-Date-Symbol-toPrimitive--8e7efe92e4.md)
  - : Converts this `Date` object to a primitive value.

## Examples

### Several ways to create a Date object

The following examples show several ways to create JavaScript dates:

> [!NOTE]
> Creating a date from a string has a lot of behavior inconsistencies. See [date time string format](#date_time_string_format) for caveats on using different formats.

```js
const today = new Date();
const birthday = new Date("December 17, 1995 03:24:00"); // DISCOURAGED: may not work in all runtimes
const birthday2 = new Date("1995-12-17T03:24:00"); // This is standardized and will work reliably
const birthday3 = new Date(1995, 11, 17); // the month is 0-indexed
const birthday4 = new Date(1995, 11, 17, 3, 24, 0);
const birthday5 = new Date(628021800000); // passing epoch timestamp
```

### Formats of toString method return values

```js
const date = new Date("2020-05-12T23:50:21.817Z");
date.toString(); // Tue May 12 2020 18:50:21 GMT-0500 (Central Daylight Time)
date.toDateString(); // Tue May 12 2020
date.toTimeString(); // 18:50:21 GMT-0500 (Central Daylight Time)
date[Symbol.toPrimitive]("string"); // Tue May 12 2020 18:50:21 GMT-0500 (Central Daylight Time)

date.toISOString(); // 2020-05-12T23:50:21.817Z
date.toJSON(); // 2020-05-12T23:50:21.817Z

date.toUTCString(); // Tue, 12 May 2020 23:50:21 GMT

date.toLocaleString(); // 5/12/2020, 6:50:21 PM
date.toLocaleDateString(); // 5/12/2020
date.toLocaleTimeString(); // 6:50:21 PM
```

### To get Date, Month and Year or Time

```js
const date = new Date("2000-01-17T16:45:30");
const [month, day, year] = [
  date.getMonth(),
  date.getDate(),
  date.getFullYear(),
];
// [0, 17, 2000] as month are 0-indexed
const [hour, minutes, seconds] = [
  date.getHours(),
  date.getMinutes(),
  date.getSeconds(),
];
// [16, 45, 30]
```

### Interpretation of two-digit years

`new Date()` exhibits legacy undesirable, inconsistent behavior with two-digit year values; specifically, when a `new Date()` call is given a two-digit year value, that year value does not get treated as a literal year and used as-is but instead gets interpreted as a relative offset — in some cases as an offset from the year `1900`, but in other cases, as an offset from the year `2000`.

```js
let date = new Date(98, 1); // Sun Feb 01 1998 00:00:00 GMT+0000 (GMT)
date = new Date(22, 1); // Wed Feb 01 1922 00:00:00 GMT+0000 (GMT)
date = new Date("2/1/22"); // Tue Feb 01 2022 00:00:00 GMT+0000 (GMT)

// Legacy method; always interprets two-digit year values as relative to 1900
date.setYear(98);
date.toString(); // Sun Feb 01 1998 00:00:00 GMT+0000 (GMT)
date.setYear(22);
date.toString(); // Wed Feb 01 1922 00:00:00 GMT+0000 (GMT)
```

So, to create and get dates between the years `0` and `99`, instead use the preferred [setFullYear()](Web-JavaScript-Reference-Global_Objects-Date-setFullYear--60d60b0e95.md) and [getFullYear()](https://developer.mozilla.org/en-US/docs/Web/JavaScript/Reference/Global_Objects/Date/getFullYear) methods:.

```js
// Preferred method; never interprets any value as being a relative offset,
// but instead uses the year value as-is
date.setFullYear(98);
date.getFullYear(); // 98 (not 1998)
date.setFullYear(22);
date.getFullYear(); // 22 (not 1922, not 2022)
```

### Calculating elapsed time

The following examples show how to determine the elapsed time between two JavaScript dates in milliseconds.

Due to the differing lengths of days (due to daylight saving changeover), months, and years, expressing elapsed time in units greater than hours, minutes, and seconds requires addressing a number of issues, and should be thoroughly researched before being attempted.

```js
// Using Date objects
const start = Date.now();

// The event to time goes here:
doSomethingForALongTime();
const end = Date.now();
const elapsed = end - start; // elapsed time in milliseconds
```

```js
// Using built-in methods
const start = new Date();

// The event to time goes here:
doSomethingForALongTime();
const end = new Date();
const elapsed = end.getTime() - start.getTime(); // elapsed time in milliseconds
```

```js
// To test a function and get back its return
function printElapsedTime(testFn) {
  const startTime = Date.now();
  const result = testFn();
  const endTime = Date.now();

  console.log(`Elapsed time: ${String(endTime - startTime)} milliseconds`);
  return result;
}

const yourFunctionReturn = printElapsedTime(yourFunction);
```

> [!NOTE]
> In browsers that support the [Performance API](https://developer.mozilla.org/en-US/docs/Web/API/Performance%20API)'s high-resolution time feature, [Performance.now()](../web-api/Web-API-Performance-now--d52a9670c0.md) can provide more reliable and precise measurements of elapsed time than [Date.now()](Web-JavaScript-Reference-Global_Objects-Date-now--7a37fbe147.md).

### Get the number of seconds since the ECMAScript Epoch

```js
const seconds = Math.floor(Date.now() / 1000);
```

In this case, it's important to return only an integer—so a simple division won't do. It's also important to only return actually elapsed seconds. (That's why this code uses [Math.floor()](Web-JavaScript-Reference-Global_Objects-Math-floor--5db194fd60.md), and _not_ [Math.round()](Web-JavaScript-Reference-Global_Objects-Math-round--4b05bd0ea4.md).)

## Specifications

[Specification links — open upstream](https://developer.mozilla.org/en-US/docs/Web/JavaScript/Reference/Global_Objects/Date)

## Browser compatibility

[Browser compatibility table — open upstream](https://developer.mozilla.org/en-US/docs/Web/JavaScript/Reference/Global_Objects/Date)

## See also

- [Date()](Web-JavaScript-Reference-Global_Objects-Date-Date--cedebb2cf8.md)
