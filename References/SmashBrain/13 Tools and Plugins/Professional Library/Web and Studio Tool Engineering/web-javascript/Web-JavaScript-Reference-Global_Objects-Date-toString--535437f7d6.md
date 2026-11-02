---
title: MDN — Date.prototype.toString()
date: '2026-10-24'
tags:
- research
- studio-knowledge
- mdn
type: imported-reference
source_url: https://developer.mozilla.org/en-US/docs/Web/JavaScript/Reference/Global_Objects/Date/toString
source_revision: c6a89971a820ca6b76479a7ffc1b32c09aae2415
source_sha256: fd7f7a1487e7ce658ef6d9ebc8a57ba1773c600182499e25dddc8f7fbc7264a0
review_status: automatically-converted; not individually manually studied
implementation_status: examples not executed
license: CC-BY-SA-2.5 prose; code terms depend on original date
platform: Web APIs and studio tooling; not Roblox APIs
source_prose_words: 259
---

# MDN — Date.prototype.toString()

Related: [Topic index](INDEX.md) · [Scope and conversion guide](../READ%20ME.md) · [JavaScript data types and data structures](Web-JavaScript-Guide-Data_structures--9be14f31a3.md) · [Date](Web-JavaScript-Reference-Global_Objects-Date--efe0dc9010.md) · [Date.prototypeSymbol.toPrimitive()](Web-JavaScript-Reference-Global_Objects-Date-Symbol-toPrimitive--8e7efe92e4.md) · [Date.prototype.toDateString()](Web-JavaScript-Reference-Global_Objects-Date-toDateString--0fd121f978.md) · [Date.prototype.toLocaleString()](Web-JavaScript-Reference-Global_Objects-Date-toLocaleString--a16ad88566.md) · [Date.prototype.toTimeString()](Web-JavaScript-Reference-Global_Objects-Date-toTimeString--1e30baac67.md)

> **Evidence:** licensed primary reference, automatically converted from a pinned source. Not a manual study or a tested SMASH implementation. Web-specific syntax must not be pasted into Luau.

## Attribution and scope

Original authors: **MDN contributors**. [Canonical page](https://developer.mozilla.org/en-US/docs/Web/JavaScript/Reference/Global_Objects/Date/toString) · [Pinned source](https://github.com/mdn/content/blob/c6a89971a820ca6b76479a7ffc1b32c09aae2415/files/en-us/web/javascript/reference/global_objects/date/tostring/index.md) · [Contributor history](https://github.com/mdn/content/commits/c6a89971a820ca6b76479a7ffc1b32c09aae2415/files/en-us/web/javascript/reference/global_objects/date/tostring/index.md).

Prose and this converted prose derivative: [CC BY-SA 2.5](https://creativecommons.org/licenses/by-sa/2.5/). Code examples have date-dependent CC0 or MIT terms; [complete upstream license](../Records/MDN-LICENSE.txt). Changes: local navigation, provenance metadata, template fallbacks and linked rather than copied media. Dynamic compatibility tables and executable samples are not bundled.

- page-type: `javascript-instance-method`
- browser-compat: `javascript.builtins.Date.toString`

## Reference text

The **`toString()`** method of [Date](Web-JavaScript-Reference-Global_Objects-Date--efe0dc9010.md) instances returns a string representing this date interpreted in the local timezone.

[MDN InteractiveExample — JavaScript Demo: Date.prototype.toString()](https://developer.mozilla.org/en-US/docs/Web/JavaScript/Reference/Global_Objects/Date/toString)

```js interactive-example
const event = new Date("August 19, 1975 23:15:30");

console.log(event.toString());
// Expected output: "Tue Aug 19 1975 23:15:30 GMT+0200 (CEST)"
// Note: your timezone may vary
```

## Syntax

```js-nolint
toString()
```

### Parameters

None.

### Return value

A string representing the given date (see description for the format). Returns `"Invalid Date"` if the date is [invalid](Web-JavaScript-Reference-Global_Objects-Date--efe0dc9010.md).

## Description

The `toString()` method is part of the [type coercion protocol](Web-JavaScript-Guide-Data_structures--9be14f31a3.md). Because `Date` has a [`[Symbol.toPrimitive]()`](Web-JavaScript-Reference-Global_Objects-Date-Symbol-toPrimitive--8e7efe92e4.md) method, that method always takes priority over `toString()` when a `Date` object is implicitly [coerced to a string](Web-JavaScript-Reference-Global_Objects-String--f51671f85b.md). However, `Date.prototype[Symbol.toPrimitive]()` still calls `this.toString()` internally.

The [Date](Web-JavaScript-Reference-Global_Objects-Date--efe0dc9010.md) object overrides the [toString()](Web-JavaScript-Reference-Global_Objects-Object-toString--1ef83c524b.md) method of [Object](Web-JavaScript-Reference-Global_Objects-Object--55db2b39ff.md). `Date.prototype.toString()` returns a string representation of the Date as interpreted in the local timezone, containing both the date and the time — it joins the string representation specified in [toDateString()](Web-JavaScript-Reference-Global_Objects-Date-toDateString--0fd121f978.md) and [toTimeString()](Web-JavaScript-Reference-Global_Objects-Date-toTimeString--1e30baac67.md) together, adding a space in between. For example: "Thu Jan 01 1970 00:00:00 GMT+0000 (Coordinated Universal Time)".

`Date.prototype.toString()` must be called on [Date](Web-JavaScript-Reference-Global_Objects-Date--efe0dc9010.md) instances. If the `this` value does not inherit from `Date.prototype`, a [TypeError](Web-JavaScript-Reference-Global_Objects-TypeError--6d994e6ace.md) is thrown.

- If you only want to get the _date_ part, use [toDateString()](Web-JavaScript-Reference-Global_Objects-Date-toDateString--0fd121f978.md).
- If you only want to get the _time_ part, use [toTimeString()](Web-JavaScript-Reference-Global_Objects-Date-toTimeString--1e30baac67.md).
- If you want to make the date interpreted as UTC instead of local timezone, use [toUTCString()](Web-JavaScript-Reference-Global_Objects-Date-toUTCString--60a4eb6e3d.md).
- If you want to format the date in a more user-friendly format (e.g., localization), use [toLocaleString()](Web-JavaScript-Reference-Global_Objects-Date-toLocaleString--a16ad88566.md).

## Examples

### Using toString()

```js
const d = new Date(0);
console.log(d.toString()); // "Thu Jan 01 1970 00:00:00 GMT+0000 (Coordinated Universal Time)"
```

## Specifications

[Specification links — open upstream](https://developer.mozilla.org/en-US/docs/Web/JavaScript/Reference/Global_Objects/Date/toString)

## Browser compatibility

[Browser compatibility table — open upstream](https://developer.mozilla.org/en-US/docs/Web/JavaScript/Reference/Global_Objects/Date/toString)

## See also

- [Object.prototype.toString()](https://developer.mozilla.org/en-US/docs/Web/JavaScript/Reference/Global_Objects/Object/prototype/toString)
- [Date.prototype.toDateString()](https://developer.mozilla.org/en-US/docs/Web/JavaScript/Reference/Global_Objects/Date/prototype/toDateString)
- [Date.prototype.toLocaleString()](https://developer.mozilla.org/en-US/docs/Web/JavaScript/Reference/Global_Objects/Date/prototype/toLocaleString)
- [Date.prototype.toTimeString()](https://developer.mozilla.org/en-US/docs/Web/JavaScript/Reference/Global_Objects/Date/prototype/toTimeString)
