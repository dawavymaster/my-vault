---
title: MDN — Date.prototype[Symbol.toPrimitive]()
date: '2026-10-24'
tags:
- research
- studio-knowledge
- mdn
type: imported-reference
source_url: https://developer.mozilla.org/en-US/docs/Web/JavaScript/Reference/Global_Objects/Date/Symbol.toPrimitive
source_revision: c6a89971a820ca6b76479a7ffc1b32c09aae2415
source_sha256: aeb761382f6c5d283e0549f0b9c939ea4c0c71c5ac1d6f3e8f7b1d2d601cb403
review_status: automatically-converted; not individually manually studied
implementation_status: examples not executed
license: CC-BY-SA-2.5 prose; code terms depend on original date
platform: Web APIs and studio tooling; not Roblox APIs
source_prose_words: 300
---

# MDN — Date.prototype[Symbol.toPrimitive]()

Related: [Topic index](INDEX.md) · [Scope and conversion guide](../READ%20ME.md) · [JavaScript data types and data structures](Web-JavaScript-Guide-Data_structures--9be14f31a3.md) · [Date](Web-JavaScript-Reference-Global_Objects-Date--efe0dc9010.md) · [Date.prototype.toString()](Web-JavaScript-Reference-Global_Objects-Date-toString--535437f7d6.md) · [Date.prototype.valueOf()](Web-JavaScript-Reference-Global_Objects-Date-valueOf--1369f52dfa.md) · [Number](Web-JavaScript-Reference-Global_Objects-Number--8fce2cc365.md) · [String](Web-JavaScript-Reference-Global_Objects-String--f51671f85b.md)

> **Evidence:** licensed primary reference, automatically converted from a pinned source. Not a manual study or a tested SMASH implementation. Web-specific syntax must not be pasted into Luau.

## Attribution and scope

Original authors: **MDN contributors**. [Canonical page](https://developer.mozilla.org/en-US/docs/Web/JavaScript/Reference/Global_Objects/Date/Symbol.toPrimitive) · [Pinned source](https://github.com/mdn/content/blob/c6a89971a820ca6b76479a7ffc1b32c09aae2415/files/en-us/web/javascript/reference/global_objects/date/symbol.toprimitive/index.md) · [Contributor history](https://github.com/mdn/content/commits/c6a89971a820ca6b76479a7ffc1b32c09aae2415/files/en-us/web/javascript/reference/global_objects/date/symbol.toprimitive/index.md).

Prose and this converted prose derivative: [CC BY-SA 2.5](https://creativecommons.org/licenses/by-sa/2.5/). Code examples have date-dependent CC0 or MIT terms; [complete upstream license](../Records/MDN-LICENSE.txt). Changes: local navigation, provenance metadata, template fallbacks and linked rather than copied media. Dynamic compatibility tables and executable samples are not bundled.

- page-type: `javascript-instance-method`
- browser-compat: `javascript.builtins.Date.@@toPrimitive`

## Reference text

The **`[Symbol.toPrimitive]()`** method of [Date](Web-JavaScript-Reference-Global_Objects-Date--efe0dc9010.md) instances returns a primitive value representing this date. It may either be a string or a number, depending on the hint given.

[MDN InteractiveExample — JavaScript Demo: Date.prototype[Symbol.toPrimitive]](https://developer.mozilla.org/en-US/docs/Web/JavaScript/Reference/Global_Objects/Date/Symbol.toPrimitive)

```js interactive-example
// Depending on timezone, your results will vary
const date = new Date("20 December 2019 14:48");

console.log(date[Symbol.toPrimitive]("string"));
// Expected output: "Fri Dec 20 2019 14:48:00 GMT+0530 (India Standard Time)"

console.log(date[Symbol.toPrimitive]("number"));
// Expected output: 1576833480000
```

## Syntax

```js-nolint
date[Symbol.toPrimitive](hint)
```

### Parameters

- `hint`
  - : A string representing the type of the primitive value to return. The following values are valid:
    - `"string"` or `"default"`: The method should return a string.
    - `"number"`: The method should return a number.

### Return value

If `hint` is `"string"` or `"default"`, this method returns a string by [coercing the `this` value to a string](Web-JavaScript-Reference-Global_Objects-String--f51671f85b.md) (first trying `toString()` then trying `valueOf()`).

If `hint` is `"number"`, this method returns a number by [coercing the `this` value to a number](Web-JavaScript-Reference-Global_Objects-Number--8fce2cc365.md) (first trying `valueOf()` then trying `toString()`).

### Exceptions

- [TypeError](Web-JavaScript-Reference-Global_Objects-TypeError--6d994e6ace.md)
  - : Thrown if the `hint` argument is not one of the three valid values.

## Description

The `[Symbol.toPrimitive]()` method is part of the [type coercion protocol](Web-JavaScript-Guide-Data_structures--9be14f31a3.md). JavaScript always calls the `[Symbol.toPrimitive]()` method in priority to convert an object to a primitive value. You rarely need to invoke the `[Symbol.toPrimitive]()` method yourself; JavaScript automatically invokes it when encountering an object where a primitive value is expected.

The `[Symbol.toPrimitive]()` method of the [Date](Web-JavaScript-Reference-Global_Objects-Date--efe0dc9010.md) object returns a primitive value by either invoking [this.valueOf()](Web-JavaScript-Reference-Global_Objects-Date-valueOf--1369f52dfa.md) and returning a number, or invoking [this.toString()](Web-JavaScript-Reference-Global_Objects-Date-toString--535437f7d6.md) and returning a string. It exists to override the default [primitive coercion](Web-JavaScript-Guide-Data_structures--9be14f31a3.md) process to return a string instead of a number, because primitive coercion, by default, calls [valueOf()](Web-JavaScript-Reference-Global_Objects-Date-valueOf--1369f52dfa.md) before [toString()](Web-JavaScript-Reference-Global_Objects-Date-toString--535437f7d6.md). With the custom `[Symbol.toPrimitive]()`, `new Date(0) + 1` returns `"Thu Jan 01 1970 00:00:00 GMT+0000 (Coordinated Universal Time)1"` (a string) instead of `1` (a number).

## Examples

### Using \[Symbol.toPrimitive]()

```js
const d = new Date(0); // 1970-01-01T00:00:00.000Z

d[Symbol.toPrimitive]("string"); // "Thu Jan 01 1970 00:00:00 GMT+0000 (Coordinated Universal Time)"
d[Symbol.toPrimitive]("number"); // 0
d[Symbol.toPrimitive]("default"); // "Thu Jan 01 1970 00:00:00 GMT+0000 (Coordinated Universal Time)"
```

## Specifications

[Specification links — open upstream](https://developer.mozilla.org/en-US/docs/Web/JavaScript/Reference/Global_Objects/Date/Symbol.toPrimitive)

## Browser compatibility

[Browser compatibility table — open upstream](https://developer.mozilla.org/en-US/docs/Web/JavaScript/Reference/Global_Objects/Date/Symbol.toPrimitive)

## See also

- [Symbol.toPrimitive](Web-JavaScript-Reference-Global_Objects-Symbol-toPrimitive--008e4bead8.md)
