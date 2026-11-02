---
title: MDN — Date.UTC()
date: '2026-10-24'
tags:
- research
- studio-knowledge
- mdn
type: imported-reference
source_url: https://developer.mozilla.org/en-US/docs/Web/JavaScript/Reference/Global_Objects/Date/UTC
source_revision: c6a89971a820ca6b76479a7ffc1b32c09aae2415
source_sha256: 254e5723e7eeb37528f00c9cc1b8497e2b67aac5ea36fb057b2c6f66d6c634c0
review_status: automatically-converted; not individually manually studied
implementation_status: examples not executed
license: CC-BY-SA-2.5 prose; code terms depend on original date
platform: Web APIs and studio tooling; not Roblox APIs
source_prose_words: 426
---

# MDN — Date.UTC()

Related: [Topic index](INDEX.md) · [Scope and conversion guide](../READ%20ME.md) · [Date](Web-JavaScript-Reference-Global_Objects-Date--efe0dc9010.md) · [Date() constructor](Web-JavaScript-Reference-Global_Objects-Date-Date--cedebb2cf8.md) · [Date.parse()](Web-JavaScript-Reference-Global_Objects-Date-parse--a8f300daf6.md)

> **Evidence:** licensed primary reference, automatically converted from a pinned source. Not a manual study or a tested SMASH implementation. Web-specific syntax must not be pasted into Luau.

## Attribution and scope

Original authors: **MDN contributors**. [Canonical page](https://developer.mozilla.org/en-US/docs/Web/JavaScript/Reference/Global_Objects/Date/UTC) · [Pinned source](https://github.com/mdn/content/blob/c6a89971a820ca6b76479a7ffc1b32c09aae2415/files/en-us/web/javascript/reference/global_objects/date/utc/index.md) · [Contributor history](https://github.com/mdn/content/commits/c6a89971a820ca6b76479a7ffc1b32c09aae2415/files/en-us/web/javascript/reference/global_objects/date/utc/index.md).

Prose and this converted prose derivative: [CC BY-SA 2.5](https://creativecommons.org/licenses/by-sa/2.5/). Code examples have date-dependent CC0 or MIT terms; [complete upstream license](../Records/MDN-LICENSE.txt). Changes: local navigation, provenance metadata, template fallbacks and linked rather than copied media. Dynamic compatibility tables and executable samples are not bundled.

- page-type: `javascript-static-method`
- browser-compat: `javascript.builtins.Date.UTC`

## Reference text

The **`Date.UTC()`** static method accepts parameters representing the date and time components similar to the [Date](Web-JavaScript-Reference-Global_Objects-Date--efe0dc9010.md) constructor, but treats them as UTC. It returns the number of milliseconds since January 1, 1970, 00:00:00 UTC.

[MDN InteractiveExample — JavaScript Demo: Date.UTC()](https://developer.mozilla.org/en-US/docs/Web/JavaScript/Reference/Global_Objects/Date/UTC)

```js interactive-example
const utcDate1 = new Date(Date.UTC(96, 1, 2, 3, 4, 5));
const utcDate2 = new Date(Date.UTC(0, 0, 0, 0, 0, 0));

console.log(utcDate1.toUTCString());
// Expected output: "Fri, 02 Feb 1996 03:04:05 GMT"

console.log(utcDate2.toUTCString());
// Expected output: "Sun, 31 Dec 1899 00:00:00 GMT"
```

## Syntax

```js-nolint
Date.UTC(year)
Date.UTC(year, monthIndex)
Date.UTC(year, monthIndex, day)
Date.UTC(year, monthIndex, day, hours)
Date.UTC(year, monthIndex, day, hours, minutes)
Date.UTC(year, monthIndex, day, hours, minutes, seconds)
Date.UTC(year, monthIndex, day, hours, minutes, seconds, milliseconds)
```

### Parameters

- `year`
  - : Integer value representing the year. Values from `0` to `99` map to the years `1900` to `1999`. All other values are the actual year. See the [example](Web-JavaScript-Reference-Global_Objects-Date--efe0dc9010.md).
- `monthIndex` *[optional]*
  - : Integer value representing the month, beginning with `0` for January to `11` for December. Defaults to `0`.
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

A number representing the [timestamp](Web-JavaScript-Reference-Global_Objects-Date--efe0dc9010.md) of the given date. Returns `NaN` if the date is [invalid](Web-JavaScript-Reference-Global_Objects-Date--efe0dc9010.md).

## Description

Years between `0` and `99` are converted to a year in the 20th century `(1900 + year)`. For example, `95` is converted to the year `1995`.

The `UTC()` method differs from the [Date()](Web-JavaScript-Reference-Global_Objects-Date-Date--cedebb2cf8.md) constructor in three ways:

1. `Date.UTC()` uses universal time instead of the local time.
2. `Date.UTC()` returns a time value as a number instead of creating a [Date](Web-JavaScript-Reference-Global_Objects-Date--efe0dc9010.md) object.
3. When passed a single number, `Date.UTC()` interprets it as a year instead of a timestamp.

If a parameter is outside of the expected range, the `UTC()` method updates the other parameters to accommodate the value. For example, if `15` is used for `monthIndex`, the year will be incremented by 1 `(year + 1)` and `3` will be used for the month.

Because `UTC()` is a static method of `Date`, you always use it as `Date.UTC()`, rather than as a method of a `Date` object you created.

## Examples

### Using Date.UTC()

The following statement creates a [Date](Web-JavaScript-Reference-Global_Objects-Date--efe0dc9010.md) object with the arguments treated as UTC instead of local:

```js
const utcDate = new Date(Date.UTC(2018, 11, 1, 0, 0, 0));
```

### Behavior of Date.UTC() with one argument

`Date.UTC()` when passed one argument used to have inconsistent behavior, because implementations only kept the behavior consistent with the [Date()](Web-JavaScript-Reference-Global_Objects-Date-Date--cedebb2cf8.md) constructor, which does not interpret a single argument as the year number. Implementations are now required to treat omitted `monthIndex` as `0`, instead of coercing it to `NaN`.

```js
Date.UTC(2017); // 1483228800000
```

## Specifications

[Specification links — open upstream](https://developer.mozilla.org/en-US/docs/Web/JavaScript/Reference/Global_Objects/Date/UTC)

## Browser compatibility

[Browser compatibility table — open upstream](https://developer.mozilla.org/en-US/docs/Web/JavaScript/Reference/Global_Objects/Date/UTC)

## See also

- [Date.parse()](Web-JavaScript-Reference-Global_Objects-Date-parse--a8f300daf6.md)
- [Date](Web-JavaScript-Reference-Global_Objects-Date--efe0dc9010.md)
