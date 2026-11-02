---
title: MDN — Date.prototype.setDate()
date: '2026-10-24'
tags:
- research
- studio-knowledge
- mdn
type: imported-reference
source_url: https://developer.mozilla.org/en-US/docs/Web/JavaScript/Reference/Global_Objects/Date/setDate
source_revision: c6a89971a820ca6b76479a7ffc1b32c09aae2415
source_sha256: fee4e6d4cbbdb27bec739136f7630f819f0b5b4a53e9003d1000a23c806b9444
review_status: automatically-converted; not individually manually studied
implementation_status: examples not executed
license: CC-BY-SA-2.5 prose; code terms depend on original date
platform: Web APIs and studio tooling; not Roblox APIs
source_prose_words: 316
---

# MDN — Date.prototype.setDate()

Related: [Topic index](INDEX.md) · [Scope and conversion guide](../READ%20ME.md) · [Date](Web-JavaScript-Reference-Global_Objects-Date--efe0dc9010.md) · [Date() constructor](Web-JavaScript-Reference-Global_Objects-Date-Date--cedebb2cf8.md) · [Date.prototype.setUTCDate()](Web-JavaScript-Reference-Global_Objects-Date-setUTCDate--3856de5745.md) · [Number](Web-JavaScript-Reference-Global_Objects-Number--8fce2cc365.md) · [Temporal.ZonedDateTime](Web-JavaScript-Reference-Global_Objects-Temporal-ZonedDateTime--d4f5d3050d.md)

> **Evidence:** licensed primary reference, automatically converted from a pinned source. Not a manual study or a tested SMASH implementation. Web-specific syntax must not be pasted into Luau.

## Attribution and scope

Original authors: **MDN contributors**. [Canonical page](https://developer.mozilla.org/en-US/docs/Web/JavaScript/Reference/Global_Objects/Date/setDate) · [Pinned source](https://github.com/mdn/content/blob/c6a89971a820ca6b76479a7ffc1b32c09aae2415/files/en-us/web/javascript/reference/global_objects/date/setdate/index.md) · [Contributor history](https://github.com/mdn/content/commits/c6a89971a820ca6b76479a7ffc1b32c09aae2415/files/en-us/web/javascript/reference/global_objects/date/setdate/index.md).

Prose and this converted prose derivative: [CC BY-SA 2.5](https://creativecommons.org/licenses/by-sa/2.5/). Code examples have date-dependent CC0 or MIT terms; [complete upstream license](../Records/MDN-LICENSE.txt). Changes: local navigation, provenance metadata, template fallbacks and linked rather than copied media. Dynamic compatibility tables and executable samples are not bundled.

- page-type: `javascript-instance-method`
- browser-compat: `javascript.builtins.Date.setDate`

## Reference text

The **`setDate()`** method of [Date](Web-JavaScript-Reference-Global_Objects-Date--efe0dc9010.md) instances changes the day of the month for this date according to local time.

[MDN InteractiveExample — JavaScript Demo: Date.prototype.setDate()](https://developer.mozilla.org/en-US/docs/Web/JavaScript/Reference/Global_Objects/Date/setDate)

```js interactive-example
const event = new Date("August 19, 1975 23:15:30");

event.setDate(24);

console.log(event.getDate());
// Expected output: 24

event.setDate(32);
// Only 31 days in August!

console.log(event.getDate());
// Expected output: 1
```

## Syntax

```js-nolint
setDate(dateValue)
```

### Parameters

- `dateValue`
  - : An integer representing the day of the month.

### Return value

Changes the [Date](Web-JavaScript-Reference-Global_Objects-Date--efe0dc9010.md) object in place, and returns its new [timestamp](Web-JavaScript-Reference-Global_Objects-Date--efe0dc9010.md). If `dateValue` is `NaN` (or other values that get [coerced](Web-JavaScript-Reference-Global_Objects-Number--8fce2cc365.md) to `NaN`, such as `undefined`), the date is set to [Invalid Date](Web-JavaScript-Reference-Global_Objects-Date--efe0dc9010.md) and `NaN` is returned.

## Description

If you specify a number outside the expected range, the date information in the [Date](Web-JavaScript-Reference-Global_Objects-Date--efe0dc9010.md) object is updated accordingly. For example, if the `Date` object holds June 1st, a `dateValue` of 40 changes the date to July 10th, while a `dateValue` of 0 changes the date to the last day of the previous month, May 31st.

Because `setDate()` operates on the local time, crossing a Daylight Saving Time (DST) boundary may result in a different elapsed time than expected. For example, if setting the date crosses a spring-forward transition (losing an hour), the difference in timestamps between the new and old date is one hour less than the nominal day difference multiplied by 24 hours. Conversely, crossing a fall-back transition (gaining an hour) result in an extra hour. If you need to adjust the date by a fixed amount of time, consider using [setUTCDate()](Web-JavaScript-Reference-Global_Objects-Date-setUTCDate--3856de5745.md) or [setTime()](https://developer.mozilla.org/en-US/docs/Web/JavaScript/Reference/Global_Objects/Date/setTime).

If the new local time falls within an offset transition, the exact time is derived using the same behavior as `Temporal`'s [`disambiguation: "compatible"`](Web-JavaScript-Reference-Global_Objects-Temporal-ZonedDateTime--d4f5d3050d.md) option. That is, if the local time corresponds to two instants, the earlier one is chosen; if the local time does not exist (there is a gap), we go forward by the gap duration.

## Examples

### Using setDate()

```js
const theBigDay = new Date(1962, 6, 7, 12); // noon of 1962-07-07 (7th of July 1962, month is 0-indexed)
const theBigDay2 = new Date(theBigDay).setDate(24); // 1962-07-24 (24th of July 1962)
const theBigDay3 = new Date(theBigDay).setDate(32); // 1962-08-01 (1st of August 1962)
const theBigDay4 = new Date(theBigDay).setDate(22); // 1962-07-22 (22nd of July 1962)
const theBigDay5 = new Date(theBigDay).setDate(0); // 1962-06-30 (30th of June 1962)
const theBigDay6 = new Date(theBigDay).setDate(98); // 1962-10-06 (6th of October 1962)
const theBigDay7 = new Date(theBigDay).setDate(-50); // 1962-05-11 (11th of May 1962)
```

## Specifications

[Specification links — open upstream](https://developer.mozilla.org/en-US/docs/Web/JavaScript/Reference/Global_Objects/Date/setDate)

## Browser compatibility

[Browser compatibility table — open upstream](https://developer.mozilla.org/en-US/docs/Web/JavaScript/Reference/Global_Objects/Date/setDate)

## See also

- [Date()](Web-JavaScript-Reference-Global_Objects-Date-Date--cedebb2cf8.md)
- [Date.prototype.getDate()](https://developer.mozilla.org/en-US/docs/Web/JavaScript/Reference/Global_Objects/Date/prototype/getDate)
- [Date.prototype.setUTCDate()](https://developer.mozilla.org/en-US/docs/Web/JavaScript/Reference/Global_Objects/Date/prototype/setUTCDate)
