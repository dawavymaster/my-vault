---
title: MDN — Date.prototype.valueOf()
date: '2026-10-24'
tags:
- research
- studio-knowledge
- mdn
type: imported-reference
source_url: https://developer.mozilla.org/en-US/docs/Web/JavaScript/Reference/Global_Objects/Date/valueOf
source_revision: c6a89971a820ca6b76479a7ffc1b32c09aae2415
source_sha256: 4fe340aa1972cafb030d5b24a6b86e0ff2cf485b414c52ffe5c58d80e5669b80
review_status: automatically-converted; not individually manually studied
implementation_status: examples not executed
license: CC-BY-SA-2.5 prose; code terms depend on original date
platform: Web APIs and studio tooling; not Roblox APIs
source_prose_words: 181
---

# MDN — Date.prototype.valueOf()

Related: [Topic index](INDEX.md) · [Scope and conversion guide](../READ%20ME.md) · [JavaScript data types and data structures](Web-JavaScript-Guide-Data_structures--9be14f31a3.md) · [Date](Web-JavaScript-Reference-Global_Objects-Date--efe0dc9010.md) · [Date.prototypeSymbol.toPrimitive()](Web-JavaScript-Reference-Global_Objects-Date-Symbol-toPrimitive--8e7efe92e4.md) · [Number](Web-JavaScript-Reference-Global_Objects-Number--8fce2cc365.md) · [Object](Web-JavaScript-Reference-Global_Objects-Object--55db2b39ff.md) · [Object.prototype.valueOf()](Web-JavaScript-Reference-Global_Objects-Object-valueOf--c89180c090.md)

> **Evidence:** licensed primary reference, automatically converted from a pinned source. Not a manual study or a tested SMASH implementation. Web-specific syntax must not be pasted into Luau.

## Attribution and scope

Original authors: **MDN contributors**. [Canonical page](https://developer.mozilla.org/en-US/docs/Web/JavaScript/Reference/Global_Objects/Date/valueOf) · [Pinned source](https://github.com/mdn/content/blob/c6a89971a820ca6b76479a7ffc1b32c09aae2415/files/en-us/web/javascript/reference/global_objects/date/valueof/index.md) · [Contributor history](https://github.com/mdn/content/commits/c6a89971a820ca6b76479a7ffc1b32c09aae2415/files/en-us/web/javascript/reference/global_objects/date/valueof/index.md).

Prose and this converted prose derivative: [CC BY-SA 2.5](https://creativecommons.org/licenses/by-sa/2.5/). Code examples have date-dependent CC0 or MIT terms; [complete upstream license](../Records/MDN-LICENSE.txt). Changes: local navigation, provenance metadata, template fallbacks and linked rather than copied media. Dynamic compatibility tables and executable samples are not bundled.

- page-type: `javascript-instance-method`
- browser-compat: `javascript.builtins.Date.valueOf`

## Reference text

The **`valueOf()`** method of [Date](Web-JavaScript-Reference-Global_Objects-Date--efe0dc9010.md) instances returns the number of milliseconds for this date since the [epoch](Web-JavaScript-Reference-Global_Objects-Date--efe0dc9010.md), which is defined as the midnight at the beginning of January 1, 1970, UTC.

[MDN InteractiveExample — JavaScript Demo: Date.prototype.valueOf()](https://developer.mozilla.org/en-US/docs/Web/JavaScript/Reference/Global_Objects/Date/valueOf)

```js interactive-example
const date1 = new Date(Date.UTC(96, 1, 2, 3, 4, 5));

console.log(date1.valueOf());
// Expected output: 823230245000

const date2 = new Date("02 Feb 1996 03:04:05 GMT");

console.log(date2.valueOf());
// Expected output: 823230245000
```

## Syntax

```js-nolint
valueOf()
```

### Parameters

None.

### Return value

A number representing the [timestamp](Web-JavaScript-Reference-Global_Objects-Date--efe0dc9010.md), in milliseconds, of this date. Returns `NaN` if the date is [invalid](Web-JavaScript-Reference-Global_Objects-Date--efe0dc9010.md).

## Description

The `valueOf()` method is part of the [type coercion protocol](Web-JavaScript-Guide-Data_structures--9be14f31a3.md). Because `Date` has a [`[Symbol.toPrimitive]()`](Web-JavaScript-Reference-Global_Objects-Date-Symbol-toPrimitive--8e7efe92e4.md) method, that method always takes priority over `valueOf()` when a `Date` object is implicitly [coerced to a number](Web-JavaScript-Reference-Global_Objects-Number--8fce2cc365.md). However, `Date.prototype[Symbol.toPrimitive]()` still calls `this.valueOf()` internally.

The [Date](Web-JavaScript-Reference-Global_Objects-Date--efe0dc9010.md) object overrides the [valueOf()](Web-JavaScript-Reference-Global_Objects-Object-valueOf--c89180c090.md) method of [Object](Web-JavaScript-Reference-Global_Objects-Object--55db2b39ff.md). `Date.prototype.valueOf()` returns the timestamp of the date, which is functionally equivalent to the [Date.prototype.getTime()](https://developer.mozilla.org/en-US/docs/Web/JavaScript/Reference/Global_Objects/Date/prototype/getTime) method.

## Examples

### Using valueOf()

```js
const d = new Date(0); // 1970-01-01T00:00:00.000Z
console.log(d.valueOf()); // 0
```

## Specifications

[Specification links — open upstream](https://developer.mozilla.org/en-US/docs/Web/JavaScript/Reference/Global_Objects/Date/valueOf)

## Browser compatibility

[Browser compatibility table — open upstream](https://developer.mozilla.org/en-US/docs/Web/JavaScript/Reference/Global_Objects/Date/valueOf)

## See also

- [Object.prototype.valueOf()](https://developer.mozilla.org/en-US/docs/Web/JavaScript/Reference/Global_Objects/Object/prototype/valueOf)
- [Date.prototype.getTime()](https://developer.mozilla.org/en-US/docs/Web/JavaScript/Reference/Global_Objects/Date/prototype/getTime)
