---
title: MDN — Date.prototype.setFullYear()
date: '2026-10-24'
tags:
- research
- studio-knowledge
- mdn
type: imported-reference
source_url: https://developer.mozilla.org/en-US/docs/Web/JavaScript/Reference/Global_Objects/Date/setFullYear
source_revision: c6a89971a820ca6b76479a7ffc1b32c09aae2415
source_sha256: 77756761f0d41624d24d4c0cdf4535e91e83a1b1441fb97d5246f06fc26116b5
review_status: automatically-converted; not individually manually studied
implementation_status: examples not executed
license: CC-BY-SA-2.5 prose; code terms depend on original date
platform: Web APIs and studio tooling; not Roblox APIs
source_prose_words: 369
---

# MDN — Date.prototype.setFullYear()

Related: [Topic index](INDEX.md) · [Scope and conversion guide](../READ%20ME.md) · [Date](Web-JavaScript-Reference-Global_Objects-Date--efe0dc9010.md) · [Date.prototype.setUTCFullYear()](Web-JavaScript-Reference-Global_Objects-Date-setUTCFullYear--69f165bd30.md) · [Number](Web-JavaScript-Reference-Global_Objects-Number--8fce2cc365.md) · [Temporal.ZonedDateTime](Web-JavaScript-Reference-Global_Objects-Temporal-ZonedDateTime--d4f5d3050d.md)

> **Evidence:** licensed primary reference, automatically converted from a pinned source. Not a manual study or a tested SMASH implementation. Web-specific syntax must not be pasted into Luau.

## Attribution and scope

Original authors: **MDN contributors**. [Canonical page](https://developer.mozilla.org/en-US/docs/Web/JavaScript/Reference/Global_Objects/Date/setFullYear) · [Pinned source](https://github.com/mdn/content/blob/c6a89971a820ca6b76479a7ffc1b32c09aae2415/files/en-us/web/javascript/reference/global_objects/date/setfullyear/index.md) · [Contributor history](https://github.com/mdn/content/commits/c6a89971a820ca6b76479a7ffc1b32c09aae2415/files/en-us/web/javascript/reference/global_objects/date/setfullyear/index.md).

Prose and this converted prose derivative: [CC BY-SA 2.5](https://creativecommons.org/licenses/by-sa/2.5/). Code examples have date-dependent CC0 or MIT terms; [complete upstream license](../Records/MDN-LICENSE.txt). Changes: local navigation, provenance metadata, template fallbacks and linked rather than copied media. Dynamic compatibility tables and executable samples are not bundled.

- page-type: `javascript-instance-method`
- browser-compat: `javascript.builtins.Date.setFullYear`

## Reference text

The **`setFullYear()`** method of [Date](Web-JavaScript-Reference-Global_Objects-Date--efe0dc9010.md) instances changes the year, month, and/or day of month for this date according to local time.

[MDN InteractiveExample — JavaScript Demo: Date.prototype.setFullYear()](https://developer.mozilla.org/en-US/docs/Web/JavaScript/Reference/Global_Objects/Date/setFullYear)

```js interactive-example
const event = new Date("August 19, 1975 23:15:30");

event.setFullYear(1969);

console.log(event.getFullYear());
// Expected output: 1969

event.setFullYear(0);

console.log(event.getFullYear());
// Expected output: 0
```

## Syntax

```js-nolint
setFullYear(yearValue)
setFullYear(yearValue, monthValue)
setFullYear(yearValue, monthValue, dateValue)
```

### Parameters

- `yearValue`
  - : An integer representing the year. For example, 1995.
- `monthValue` *[optional]*
  - : An integer representing the month: 0 for January, 1 for February, and so on.
- `dateValue` *[optional]*
  - : An integer between 1 and 31 representing the day of the month. If you specify `dateValue`, you must also specify `monthValue`.

### Return value

Changes the [Date](Web-JavaScript-Reference-Global_Objects-Date--efe0dc9010.md) object in place, and returns its new [timestamp](Web-JavaScript-Reference-Global_Objects-Date--efe0dc9010.md). If a parameter is `NaN` (or other values that get [coerced](Web-JavaScript-Reference-Global_Objects-Number--8fce2cc365.md) to `NaN`, such as `undefined`), the date is set to [Invalid Date](Web-JavaScript-Reference-Global_Objects-Date--efe0dc9010.md) and `NaN` is returned.

## Description

If you do not specify the `monthValue` and `dateValue` parameters, the same values as what are returned by [getMonth()](https://developer.mozilla.org/en-US/docs/Web/JavaScript/Reference/Global_Objects/Date/getMonth) and [getDate()](https://developer.mozilla.org/en-US/docs/Web/JavaScript/Reference/Global_Objects/Date/getDate) are used.

If a parameter you specify is outside of the expected range, other parameters and the date information in the [Date](Web-JavaScript-Reference-Global_Objects-Date--efe0dc9010.md) object are updated accordingly. For example, if you specify 15 for `monthValue`, the year is incremented by 1 (`yearValue + 1`), and 3 is used for the month.

Because `setFullYear()` operates on the local time, crossing a Daylight Saving Time (DST) boundary may result in a different elapsed time than expected. For example, if setting the date crosses a spring-forward transition (losing an hour), the difference in timestamps between the new and old date is one hour less than the nominal day difference multiplied by 24 hours. Conversely, crossing a fall-back transition (gaining an hour) result in an extra hour. If you need to adjust the date by a fixed amount of time, consider using [setUTCFullYear()](Web-JavaScript-Reference-Global_Objects-Date-setUTCFullYear--69f165bd30.md) or [setTime()](https://developer.mozilla.org/en-US/docs/Web/JavaScript/Reference/Global_Objects/Date/setTime).

If the new local time falls within an offset transition, the exact time is derived using the same behavior as `Temporal`'s [`disambiguation: "compatible"`](Web-JavaScript-Reference-Global_Objects-Temporal-ZonedDateTime--d4f5d3050d.md) option. That is, if the local time corresponds to two instants, the earlier one is chosen; if the local time does not exist (there is a gap), we go forward by the gap duration.

## Examples

### Using setFullYear()

```js
const theBigDay = new Date();
theBigDay.setFullYear(1997);
```

## Specifications

[Specification links — open upstream](https://developer.mozilla.org/en-US/docs/Web/JavaScript/Reference/Global_Objects/Date/setFullYear)

## Browser compatibility

[Browser compatibility table — open upstream](https://developer.mozilla.org/en-US/docs/Web/JavaScript/Reference/Global_Objects/Date/setFullYear)

## See also

- [Date.prototype.getUTCFullYear()](https://developer.mozilla.org/en-US/docs/Web/JavaScript/Reference/Global_Objects/Date/prototype/getUTCFullYear)
- [Date.prototype.setUTCFullYear()](https://developer.mozilla.org/en-US/docs/Web/JavaScript/Reference/Global_Objects/Date/prototype/setUTCFullYear)
- [Date.prototype.setYear()](https://developer.mozilla.org/en-US/docs/Web/JavaScript/Reference/Global_Objects/Date/prototype/setYear)
