---
title: MDN — Date() constructor
date: '2026-10-24'
tags:
- research
- studio-knowledge
- mdn
type: imported-reference
source_url: https://developer.mozilla.org/en-US/docs/Web/JavaScript/Reference/Global_Objects/Date/Date
source_revision: c6a89971a820ca6b76479a7ffc1b32c09aae2415
source_sha256: 365db561d5e919ce23ca91981cfac31bdf2a62df78d400e66cf569f4cefc2ca2
review_status: automatically-converted; not individually manually studied
implementation_status: examples not executed
license: CC-BY-SA-2.5 prose; code terms depend on original date
platform: Web APIs and studio tooling; not Roblox APIs
source_prose_words: 1007
---

# MDN — Date() constructor

Related: [Topic index](INDEX.md) · [Scope and conversion guide](../READ%20ME.md) · [Fingerprinting](../glossary/Glossary-Fingerprinting--9231530397.md) · [JavaScript data types and data structures](Web-JavaScript-Guide-Data_structures--9be14f31a3.md) · [Array](Web-JavaScript-Reference-Global_Objects-Array--7d63b9ddc6.md) · [Array.prototype.toString()](Web-JavaScript-Reference-Global_Objects-Array-toString--c161d1df2b.md) · [Date](Web-JavaScript-Reference-Global_Objects-Date--efe0dc9010.md) · [Date.UTC()](Web-JavaScript-Reference-Global_Objects-Date-UTC--50c25dff71.md)

> **Evidence:** licensed primary reference, automatically converted from a pinned source. Not a manual study or a tested SMASH implementation. Web-specific syntax must not be pasted into Luau.

## Attribution and scope

Original authors: **MDN contributors**. [Canonical page](https://developer.mozilla.org/en-US/docs/Web/JavaScript/Reference/Global_Objects/Date/Date) · [Pinned source](https://github.com/mdn/content/blob/c6a89971a820ca6b76479a7ffc1b32c09aae2415/files/en-us/web/javascript/reference/global_objects/date/date/index.md) · [Contributor history](https://github.com/mdn/content/commits/c6a89971a820ca6b76479a7ffc1b32c09aae2415/files/en-us/web/javascript/reference/global_objects/date/date/index.md).

Prose and this converted prose derivative: [CC BY-SA 2.5](https://creativecommons.org/licenses/by-sa/2.5/). Code examples have date-dependent CC0 or MIT terms; [complete upstream license](../Records/MDN-LICENSE.txt). Changes: local navigation, provenance metadata, template fallbacks and linked rather than copied media. Dynamic compatibility tables and executable samples are not bundled.

- page-type: `javascript-constructor`
- browser-compat: `javascript.builtins.Date.Date`

## Reference text

The **`Date()`** constructor creates [Date](Web-JavaScript-Reference-Global_Objects-Date--efe0dc9010.md) objects. When called as a function, it returns a string representing the current time.

[MDN InteractiveExample — JavaScript Demo: Date() constructor](https://developer.mozilla.org/en-US/docs/Web/JavaScript/Reference/Global_Objects/Date/Date)

```js interactive-example
const date1 = new Date("December 17, 1995 03:24:00");
// Sun Dec 17 1995 03:24:00 GMT...

const date2 = new Date("1995-12-17T03:24:00");
// Sun Dec 17 1995 03:24:00 GMT...

console.log(date1.getTime() === date2.getTime());
// Expected output: true
```

## Syntax

```js-nolint
new Date()
new Date(value)
new Date(dateString)
new Date(dateObject)

new Date(year, monthIndex)
new Date(year, monthIndex, day)
new Date(year, monthIndex, day, hours)
new Date(year, monthIndex, day, hours, minutes)
new Date(year, monthIndex, day, hours, minutes, seconds)
new Date(year, monthIndex, day, hours, minutes, seconds, milliseconds)

Date()
```

> [!NOTE]
> `Date()` can be called with or without [`new`](Web-JavaScript-Reference-Operators-new--d988be5629.md), but with different effects. See [Return value](#return_value).

### Parameters

There are five basic forms for the `Date()` constructor:

#### No parameters

When no parameters are provided, the newly-created `Date` object represents the current date and time as of the time of instantiation. The returned date's [timestamp](Web-JavaScript-Reference-Global_Objects-Date--efe0dc9010.md) is the same as the number returned by [Date.now()](Web-JavaScript-Reference-Global_Objects-Date-now--7a37fbe147.md).

#### Time value or timestamp number

- `value`
  - : An integer value representing the [timestamp](Web-JavaScript-Reference-Global_Objects-Date--efe0dc9010.md) (the number of milliseconds since midnight at the beginning of January 1, 1970, UTC — a.k.a. the [epoch](Web-JavaScript-Reference-Global_Objects-Date--efe0dc9010.md)).

#### Date string

- `dateString`
  - : A string value representing a date, parsed and interpreted using the same algorithm implemented by [Date.parse()](Web-JavaScript-Reference-Global_Objects-Date-parse--a8f300daf6.md). See [date time string format](Web-JavaScript-Reference-Global_Objects-Date--efe0dc9010.md) for caveats on using different formats.

#### Date object

- `dateObject`
  - : An existing `Date` object. This effectively makes a copy of the existing `Date` object with the same date and time. This is equivalent to `new Date(dateObject.valueOf())`, except the `valueOf()` method is not called.

When one parameter is passed to the `Date()` constructor, `Date` instances are specially treated. All other values are [converted to primitives](Web-JavaScript-Guide-Data_structures--9be14f31a3.md). If the result is a string, it will be parsed as a date string. Otherwise, the resulting primitive is further coerced to a number and treated as a timestamp.

#### Individual date and time component values

Given at least a year and month, this form of `Date()` returns a `Date` object whose component values (year, month, day, hour, minute, second, and millisecond) all come from the following parameters. Any missing fields are given the lowest possible value (`1` for `day` and `0` for every other component). The parameter values are all evaluated against the local time zone, rather than UTC. [Date.UTC()](Web-JavaScript-Reference-Global_Objects-Date-UTC--50c25dff71.md) accepts similar parameters but interprets the components as UTC and returns a timestamp.

If any parameter overflows its defined bounds, it "carries over". For example, if a `monthIndex` greater than `11` is passed in, those months will cause the year to increment; if a `minutes` greater than `59` is passed in, `hours` will increment accordingly, etc. Therefore, `new Date(1990, 12, 1)` will return January 1st, 1991; `new Date(2020, 5, 19, 25, 65)` will return 2:05 A.M. June 20th, 2020.

Similarly, if any parameter underflows, it "borrows" from the higher positions. For example, `new Date(2020, 5, 0)` will return May 31st, 2020.

- `year`
  - : Integer value representing the year. Values from `0` to `99` map to the years `1900` to `1999`. All other values are the actual year. See the [example](Web-JavaScript-Reference-Global_Objects-Date--efe0dc9010.md).
- `monthIndex`
  - : Integer value representing the month, beginning with `0` for January to `11` for December.
- `day` *[optional]*
  - : Integer value representing the day of the month. Defaults to `1`.
- `hours` *[optional]*
  - : Integer value between `0` and `23` representing the hour of the day. Defaults to `0`.
- `minutes` *[optional]*
  - : Integer value representing the minute segment of a time. Defaults to `0`.
- `seconds` *[optional]*
  - : Integer value representing the second segment of a time. Defaults to `0`.
- `milliseconds` *[optional]*
  - : Integer value representing the millisecond segment of a time. Defaults to `0`.

### Return value

Calling `new Date()` (the `Date()` constructor) returns a [`Date`](Web-JavaScript-Reference-Global_Objects-Date--efe0dc9010.md) object. If called with an invalid date string, or if the date to be constructed will have a timestamp less than `-8,640,000,000,000,000` or greater than `8,640,000,000,000,000` milliseconds, it returns an [invalid date](Web-JavaScript-Reference-Global_Objects-Date--efe0dc9010.md) (a `Date` object whose [toString()](Web-JavaScript-Reference-Global_Objects-Date-toString--535437f7d6.md) method returns `"Invalid Date"` and [valueOf()](Web-JavaScript-Reference-Global_Objects-Date-valueOf--1369f52dfa.md) method returns `NaN`).

Calling the `Date()` function (without the `new` keyword) returns a string representation of the current date and time, exactly as `new Date().toString()` does. Any arguments given in a `Date()` function call (without the `new` keyword) are ignored; regardless of whether it's called with an invalid date string — or even called with any arbitrary object or other primitive as an argument — it always returns a string representation of the current date and time.

## Description

### Reduced time precision

To offer protection against timing attacks and [fingerprinting](../glossary/Glossary-Fingerprinting--9231530397.md), the precision of `new Date()` may be reduced depending on browser settings.

When a timestamp, date string, date object, or date component values are supplied to the constructor, the browser does not apply timer rounding to the supplied time.

When called without arguments, the constructor obtains the current time in the same way as [Date.now()](Web-JavaScript-Reference-Global_Objects-Date-now--7a37fbe147.md). It inherits the precision of that clock reading without introducing additional inaccuracy.

## Examples

### Several ways to create a Date object

The following examples show several ways to create JavaScript dates:

```js
const today = new Date();
const birthday = new Date("December 17, 1995 03:24:00"); // DISCOURAGED: may not work in all runtimes
const birthday = new Date("1995-12-17T03:24:00"); // This is standardized and will work reliably
const birthday = new Date(1995, 11, 17); // the month is 0-indexed
const birthday = new Date(1995, 11, 17, 3, 24, 0);
const birthday = new Date(628021800000); // passing epoch timestamp
```

### Passing a non-Date, non-string, non-number value

If the `Date()` constructor is called with one parameter which is not a `Date` instance, it will be coerced to a primitive and then checked whether it's a string. For example, `new Date(undefined)` is different from `new Date()`:

```js
console.log(new Date(undefined)); // Invalid Date
```

This is because `undefined` is already a primitive but not a string, so it will be coerced to a number, which is [`NaN`](Web-JavaScript-Reference-Global_Objects-NaN--9a3e878600.md) and therefore not a valid timestamp. On the other hand, `null` will be coerced to `0`.

```js
console.log(new Date(null)); // 1970-01-01T00:00:00.000Z
```

[Arrays](Web-JavaScript-Reference-Global_Objects-Array--7d63b9ddc6.md) would be coerced to a string via [`Array.prototype.toString()`](Web-JavaScript-Reference-Global_Objects-Array-toString--c161d1df2b.md), which joins the elements with commas. However, the resulting string for any array with more than one element is not a valid ISO 8601 date string, so its parsing behavior would be implementation-defined. **Do not pass arrays to the `Date()` constructor.**

```js
console.log(new Date(["2020-06-19", "17:13"]));
// 2020-06-19T17:13:00.000Z in Chrome, since it recognizes "2020-06-19,17:13"
// "Invalid Date" in Firefox
```

## Specifications

[Specification links — open upstream](https://developer.mozilla.org/en-US/docs/Web/JavaScript/Reference/Global_Objects/Date/Date)

## Browser compatibility

[Browser compatibility table — open upstream](https://developer.mozilla.org/en-US/docs/Web/JavaScript/Reference/Global_Objects/Date/Date)

## See also

- [Date](Web-JavaScript-Reference-Global_Objects-Date--efe0dc9010.md)
