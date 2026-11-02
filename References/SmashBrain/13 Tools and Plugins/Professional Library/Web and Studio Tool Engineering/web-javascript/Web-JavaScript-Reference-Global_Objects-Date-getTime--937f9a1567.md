---
title: MDN — Date.prototype.getTime()
date: '2026-10-24'
tags:
- research
- studio-knowledge
- mdn
type: imported-reference
source_url: https://developer.mozilla.org/en-US/docs/Web/JavaScript/Reference/Global_Objects/Date/getTime
source_revision: c6a89971a820ca6b76479a7ffc1b32c09aae2415
source_sha256: 84a73d43804fff0483c67be9c3805ef5b7403f9a6e5a0964d20eecf5d5fc26b4
review_status: automatically-converted; not individually manually studied
implementation_status: examples not executed
license: CC-BY-SA-2.5 prose; code terms depend on original date
platform: Web APIs and studio tooling; not Roblox APIs
source_prose_words: 210
---

# MDN — Date.prototype.getTime()

Related: [Topic index](INDEX.md) · [Scope and conversion guide](../READ%20ME.md) · [Performance: now() method](../web-api/Web-API-Performance-now--d52a9670c0.md) · [Date](Web-JavaScript-Reference-Global_Objects-Date--efe0dc9010.md) · [Date.now()](Web-JavaScript-Reference-Global_Objects-Date-now--7a37fbe147.md) · [Date.prototype.valueOf()](Web-JavaScript-Reference-Global_Objects-Date-valueOf--1369f52dfa.md)

> **Evidence:** licensed primary reference, automatically converted from a pinned source. Not a manual study or a tested SMASH implementation. Web-specific syntax must not be pasted into Luau.

## Attribution and scope

Original authors: **MDN contributors**. [Canonical page](https://developer.mozilla.org/en-US/docs/Web/JavaScript/Reference/Global_Objects/Date/getTime) · [Pinned source](https://github.com/mdn/content/blob/c6a89971a820ca6b76479a7ffc1b32c09aae2415/files/en-us/web/javascript/reference/global_objects/date/gettime/index.md) · [Contributor history](https://github.com/mdn/content/commits/c6a89971a820ca6b76479a7ffc1b32c09aae2415/files/en-us/web/javascript/reference/global_objects/date/gettime/index.md).

Prose and this converted prose derivative: [CC BY-SA 2.5](https://creativecommons.org/licenses/by-sa/2.5/). Code examples have date-dependent CC0 or MIT terms; [complete upstream license](../Records/MDN-LICENSE.txt). Changes: local navigation, provenance metadata, template fallbacks and linked rather than copied media. Dynamic compatibility tables and executable samples are not bundled.

- page-type: `javascript-instance-method`
- browser-compat: `javascript.builtins.Date.getTime`

## Reference text

The **`getTime()`** method of [Date](Web-JavaScript-Reference-Global_Objects-Date--efe0dc9010.md) instances returns the number of milliseconds for this date since the [epoch](Web-JavaScript-Reference-Global_Objects-Date--efe0dc9010.md), which is defined as the midnight at the beginning of January 1, 1970, UTC.

[MDN InteractiveExample — JavaScript Demo: Date.prototype.getTime()](https://developer.mozilla.org/en-US/docs/Web/JavaScript/Reference/Global_Objects/Date/getTime)

```js interactive-example
const moonLanding = new Date("July 20, 69 20:17:40 GMT+00:00");

// Milliseconds since Jan 1, 1970, 00:00:00.000 GMT
console.log(moonLanding.getTime());
// Expected output: -14182940000
```

## Syntax

```js-nolint
getTime()
```

### Parameters

None.

### Return value

A number representing the [timestamp](Web-JavaScript-Reference-Global_Objects-Date--efe0dc9010.md), in milliseconds, of this date. Returns `NaN` if the date is [invalid](Web-JavaScript-Reference-Global_Objects-Date--efe0dc9010.md).

## Description

`Date` objects are fundamentally represented by a [timestamp](Web-JavaScript-Reference-Global_Objects-Date--efe0dc9010.md), and this method allows you to retrieve the timestamp. You can use this method to help assign a date and time to another [Date](Web-JavaScript-Reference-Global_Objects-Date--efe0dc9010.md) object. This method is functionally equivalent to the [valueOf()](Web-JavaScript-Reference-Global_Objects-Date-valueOf--1369f52dfa.md) method.

## Examples

### Using getTime() for copying dates

Constructing a date object with the identical time value.

```js
// Since month is zero based, birthday will be January 10, 1995
const birthday = new Date(1994, 12, 10);
const copy = new Date();
copy.setTime(birthday.getTime());
```

### Measuring execution time

Subtracting two subsequent `getTime()` calls on newly generated [Date](Web-JavaScript-Reference-Global_Objects-Date--efe0dc9010.md) objects, give the time span between these two calls. This can be used to calculate the executing time of some operations. See also [Date.now()](Web-JavaScript-Reference-Global_Objects-Date-now--7a37fbe147.md) to prevent instantiating unnecessary [Date](Web-JavaScript-Reference-Global_Objects-Date--efe0dc9010.md) objects.

```js
let end, start;

start = new Date();
for (let i = 0; i < 1000; i++) {
  Math.sqrt(i);
}
end = new Date();

console.log(`Operation took ${end.getTime() - start.getTime()} msec`);
```

> [!NOTE]
> In browsers that support the [Performance API](https://developer.mozilla.org/en-US/docs/Web/API/Performance%20API)'s high-resolution time feature, [Performance.now()](../web-api/Web-API-Performance-now--d52a9670c0.md) can provide more reliable and precise measurements of elapsed time than [Date.now()](Web-JavaScript-Reference-Global_Objects-Date-now--7a37fbe147.md).

## Specifications

[Specification links — open upstream](https://developer.mozilla.org/en-US/docs/Web/JavaScript/Reference/Global_Objects/Date/getTime)

## Browser compatibility

[Browser compatibility table — open upstream](https://developer.mozilla.org/en-US/docs/Web/JavaScript/Reference/Global_Objects/Date/getTime)

## See also

- [Date.prototype.setTime()](https://developer.mozilla.org/en-US/docs/Web/JavaScript/Reference/Global_Objects/Date/prototype/setTime)
- [Date.prototype.valueOf()](https://developer.mozilla.org/en-US/docs/Web/JavaScript/Reference/Global_Objects/Date/prototype/valueOf)
- [Date.now()](Web-JavaScript-Reference-Global_Objects-Date-now--7a37fbe147.md)
