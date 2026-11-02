---
title: MDN — Date.prototype.setUTCMonth()
date: '2026-10-24'
tags:
- research
- studio-knowledge
- mdn
type: imported-reference
source_url: https://developer.mozilla.org/en-US/docs/Web/JavaScript/Reference/Global_Objects/Date/setUTCMonth
source_revision: c6a89971a820ca6b76479a7ffc1b32c09aae2415
source_sha256: 0408acfa8468911110481f26700a825b4e144c2856115094eb618e033cf442fb
review_status: automatically-converted; not individually manually studied
implementation_status: examples not executed
license: CC-BY-SA-2.5 prose; code terms depend on original date
platform: Web APIs and studio tooling; not Roblox APIs
source_prose_words: 186
---

# MDN — Date.prototype.setUTCMonth()

Related: [Topic index](INDEX.md) · [Scope and conversion guide](../READ%20ME.md) · [Date](Web-JavaScript-Reference-Global_Objects-Date--efe0dc9010.md) · [Number](Web-JavaScript-Reference-Global_Objects-Number--8fce2cc365.md)

> **Evidence:** licensed primary reference, automatically converted from a pinned source. Not a manual study or a tested SMASH implementation. Web-specific syntax must not be pasted into Luau.

## Attribution and scope

Original authors: **MDN contributors**. [Canonical page](https://developer.mozilla.org/en-US/docs/Web/JavaScript/Reference/Global_Objects/Date/setUTCMonth) · [Pinned source](https://github.com/mdn/content/blob/c6a89971a820ca6b76479a7ffc1b32c09aae2415/files/en-us/web/javascript/reference/global_objects/date/setutcmonth/index.md) · [Contributor history](https://github.com/mdn/content/commits/c6a89971a820ca6b76479a7ffc1b32c09aae2415/files/en-us/web/javascript/reference/global_objects/date/setutcmonth/index.md).

Prose and this converted prose derivative: [CC BY-SA 2.5](https://creativecommons.org/licenses/by-sa/2.5/). Code examples have date-dependent CC0 or MIT terms; [complete upstream license](../Records/MDN-LICENSE.txt). Changes: local navigation, provenance metadata, template fallbacks and linked rather than copied media. Dynamic compatibility tables and executable samples are not bundled.

- page-type: `javascript-instance-method`
- browser-compat: `javascript.builtins.Date.setUTCMonth`

## Reference text

The **`setUTCMonth()`** method of [Date](Web-JavaScript-Reference-Global_Objects-Date--efe0dc9010.md) instances changes the month and/or day of the month for this date according to universal time.

[MDN InteractiveExample — JavaScript Demo: Date.prototype.setUTCMonth()](https://developer.mozilla.org/en-US/docs/Web/JavaScript/Reference/Global_Objects/Date/setUTCMonth)

```js interactive-example
const event = new Date("December 31, 1975 23:15:30 GMT-3:00");

console.log(event.toUTCString());
// Expected output: "Thu, 01 Jan 1976 02:15:30 GMT"

console.log(event.getUTCMonth());
// Expected output: 0

event.setUTCMonth(11);

console.log(event.toUTCString());
// Expected output: "Wed, 01 Dec 1976 02:15:30 GMT"
```

## Syntax

```js-nolint
setUTCMonth(monthValue)
setUTCMonth(monthValue, dateValue)
```

### Parameters

- `monthValue`
  - : An integer representing the month: 0 for January, 1 for February, and so on.
- `dateValue` *[optional]*
  - : An integer from 1 to 31 representing the day of the month.

### Return value

Changes the [Date](Web-JavaScript-Reference-Global_Objects-Date--efe0dc9010.md) object in place, and returns its new [timestamp](Web-JavaScript-Reference-Global_Objects-Date--efe0dc9010.md). If a parameter is `NaN` (or other values that get [coerced](Web-JavaScript-Reference-Global_Objects-Number--8fce2cc365.md) to `NaN`, such as `undefined`), the date is set to [Invalid Date](Web-JavaScript-Reference-Global_Objects-Date--efe0dc9010.md) and `NaN` is returned.

## Description

If you do not specify the `dateValue` parameter, the value returned from the
[getUTCDate()](https://developer.mozilla.org/en-US/docs/Web/JavaScript/Reference/Global_Objects/Date/getUTCDate) method is used.

If a parameter you specify is outside of the expected range, `setUTCMonth()`
attempts to update the date information in the [Date](Web-JavaScript-Reference-Global_Objects-Date--efe0dc9010.md) object accordingly.
For example, if you use 15 for `monthValue`, the year will be incremented by
1, and 3 will be used for month.

## Examples

### Using setUTCMonth()

```js
const theBigDay = new Date();
theBigDay.setUTCMonth(11);
```

## Specifications

[Specification links — open upstream](https://developer.mozilla.org/en-US/docs/Web/JavaScript/Reference/Global_Objects/Date/setUTCMonth)

## Browser compatibility

[Browser compatibility table — open upstream](https://developer.mozilla.org/en-US/docs/Web/JavaScript/Reference/Global_Objects/Date/setUTCMonth)

## See also

- [Date.prototype.getUTCMonth()](https://developer.mozilla.org/en-US/docs/Web/JavaScript/Reference/Global_Objects/Date/prototype/getUTCMonth)
- [Date.prototype.setMonth()](https://developer.mozilla.org/en-US/docs/Web/JavaScript/Reference/Global_Objects/Date/prototype/setMonth)
