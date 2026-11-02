---
title: MDN — Date.prototype.setUTCSeconds()
date: '2026-10-24'
tags:
- research
- studio-knowledge
- mdn
type: imported-reference
source_url: https://developer.mozilla.org/en-US/docs/Web/JavaScript/Reference/Global_Objects/Date/setUTCSeconds
source_revision: c6a89971a820ca6b76479a7ffc1b32c09aae2415
source_sha256: fad854140188da411abede7b8f7626dac41c53814ad5cf0b21b8624e74329f12
review_status: automatically-converted; not individually manually studied
implementation_status: examples not executed
license: CC-BY-SA-2.5 prose; code terms depend on original date
platform: Web APIs and studio tooling; not Roblox APIs
source_prose_words: 179
---

# MDN — Date.prototype.setUTCSeconds()

Related: [Topic index](INDEX.md) · [Scope and conversion guide](../READ%20ME.md) · [Date](Web-JavaScript-Reference-Global_Objects-Date--efe0dc9010.md) · [Number](Web-JavaScript-Reference-Global_Objects-Number--8fce2cc365.md)

> **Evidence:** licensed primary reference, automatically converted from a pinned source. Not a manual study or a tested SMASH implementation. Web-specific syntax must not be pasted into Luau.

## Attribution and scope

Original authors: **MDN contributors**. [Canonical page](https://developer.mozilla.org/en-US/docs/Web/JavaScript/Reference/Global_Objects/Date/setUTCSeconds) · [Pinned source](https://github.com/mdn/content/blob/c6a89971a820ca6b76479a7ffc1b32c09aae2415/files/en-us/web/javascript/reference/global_objects/date/setutcseconds/index.md) · [Contributor history](https://github.com/mdn/content/commits/c6a89971a820ca6b76479a7ffc1b32c09aae2415/files/en-us/web/javascript/reference/global_objects/date/setutcseconds/index.md).

Prose and this converted prose derivative: [CC BY-SA 2.5](https://creativecommons.org/licenses/by-sa/2.5/). Code examples have date-dependent CC0 or MIT terms; [complete upstream license](../Records/MDN-LICENSE.txt). Changes: local navigation, provenance metadata, template fallbacks and linked rather than copied media. Dynamic compatibility tables and executable samples are not bundled.

- page-type: `javascript-instance-method`
- browser-compat: `javascript.builtins.Date.setUTCSeconds`

## Reference text

The **`setUTCSeconds()`** method of [Date](Web-JavaScript-Reference-Global_Objects-Date--efe0dc9010.md) instances changes the seconds and/or milliseconds for this date according to universal time.

[MDN InteractiveExample — JavaScript Demo: Date.prototype.setUTCSeconds()](https://developer.mozilla.org/en-US/docs/Web/JavaScript/Reference/Global_Objects/Date/setUTCSeconds)

```js interactive-example
const date = new Date("December 31, 1975, 23:15:30 GMT+11:00");

console.log(date.getUTCSeconds());
// Expected output: 30

date.setUTCSeconds(39);

console.log(date.getUTCSeconds());
// Expected output: 39
```

## Syntax

```js-nolint
setUTCSeconds(secondsValue)
setUTCSeconds(secondsValue, msValue)
```

### Parameters

- `secondsValue`
  - : An integer between 0 and 59 representing the seconds.
- `msValue` *[optional]*
  - : An integer between 0 and 999 representing the milliseconds.

### Return value

Changes the [Date](Web-JavaScript-Reference-Global_Objects-Date--efe0dc9010.md) object in place, and returns its new [timestamp](Web-JavaScript-Reference-Global_Objects-Date--efe0dc9010.md). If a parameter is `NaN` (or other values that get [coerced](Web-JavaScript-Reference-Global_Objects-Number--8fce2cc365.md) to `NaN`, such as `undefined`), the date is set to [Invalid Date](Web-JavaScript-Reference-Global_Objects-Date--efe0dc9010.md) and `NaN` is returned.

## Description

If you do not specify the `msValue` parameter, the value returned from the
[getUTCMilliseconds()](https://developer.mozilla.org/en-US/docs/Web/JavaScript/Reference/Global_Objects/Date/getUTCMilliseconds) method is
used.

If a parameter you specify is outside of the expected range,
`setUTCSeconds()` attempts to update the date information in the
[Date](Web-JavaScript-Reference-Global_Objects-Date--efe0dc9010.md) object accordingly. For example, if you use 100 for
`secondsValue`, the minutes stored in the [Date](Web-JavaScript-Reference-Global_Objects-Date--efe0dc9010.md) object will be
incremented by 1, and 40 will be used for seconds.

## Examples

### Using setUTCSeconds()

```js
const theBigDay = new Date();
theBigDay.setUTCSeconds(20);
```

## Specifications

[Specification links — open upstream](https://developer.mozilla.org/en-US/docs/Web/JavaScript/Reference/Global_Objects/Date/setUTCSeconds)

## Browser compatibility

[Browser compatibility table — open upstream](https://developer.mozilla.org/en-US/docs/Web/JavaScript/Reference/Global_Objects/Date/setUTCSeconds)

## See also

- [Date.prototype.getUTCSeconds()](https://developer.mozilla.org/en-US/docs/Web/JavaScript/Reference/Global_Objects/Date/prototype/getUTCSeconds)
- [Date.prototype.setSeconds()](https://developer.mozilla.org/en-US/docs/Web/JavaScript/Reference/Global_Objects/Date/prototype/setSeconds)
