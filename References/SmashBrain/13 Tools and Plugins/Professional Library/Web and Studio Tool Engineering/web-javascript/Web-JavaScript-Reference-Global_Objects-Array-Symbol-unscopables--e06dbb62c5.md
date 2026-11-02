---
title: MDN — Array.prototype[Symbol.unscopables]
date: '2026-10-24'
tags:
- research
- studio-knowledge
- mdn
type: imported-reference
source_url: https://developer.mozilla.org/en-US/docs/Web/JavaScript/Reference/Global_Objects/Array/Symbol.unscopables
source_revision: c6a89971a820ca6b76479a7ffc1b32c09aae2415
source_sha256: b66028715a2019e40443ae1bc01785e2cde21281f3be84082164c95f3a2eb991
review_status: automatically-converted; not individually manually studied
implementation_status: examples not executed
license: CC-BY-SA-2.5 prose; code terms depend on original date
platform: Web APIs and studio tooling; not Roblox APIs
source_prose_words: 470
---

# MDN — Array.prototype[Symbol.unscopables]

Related: [Topic index](INDEX.md) · [Scope and conversion guide](../READ%20ME.md) · [Indexed collections](Web-JavaScript-Guide-Indexed_collections--2895461269.md) · [Array](Web-JavaScript-Reference-Global_Objects-Array--7d63b9ddc6.md) · [Array.prototype.at()](Web-JavaScript-Reference-Global_Objects-Array-at--77ddc38a35.md) · [Array.prototype.copyWithin()](Web-JavaScript-Reference-Global_Objects-Array-copyWithin--fd90f3797a.md) · [Array.prototype.entries()](Web-JavaScript-Reference-Global_Objects-Array-entries--716db40e84.md) · [Array.prototype.fill()](Web-JavaScript-Reference-Global_Objects-Array-fill--25e49db66b.md)

> **Evidence:** licensed primary reference, automatically converted from a pinned source. Not a manual study or a tested SMASH implementation. Web-specific syntax must not be pasted into Luau.

## Attribution and scope

Original authors: **MDN contributors**. [Canonical page](https://developer.mozilla.org/en-US/docs/Web/JavaScript/Reference/Global_Objects/Array/Symbol.unscopables) · [Pinned source](https://github.com/mdn/content/blob/c6a89971a820ca6b76479a7ffc1b32c09aae2415/files/en-us/web/javascript/reference/global_objects/array/symbol.unscopables/index.md) · [Contributor history](https://github.com/mdn/content/commits/c6a89971a820ca6b76479a7ffc1b32c09aae2415/files/en-us/web/javascript/reference/global_objects/array/symbol.unscopables/index.md).

Prose and this converted prose derivative: [CC BY-SA 2.5](https://creativecommons.org/licenses/by-sa/2.5/). Code examples have date-dependent CC0 or MIT terms; [complete upstream license](../Records/MDN-LICENSE.txt). Changes: local navigation, provenance metadata, template fallbacks and linked rather than copied media. Dynamic compatibility tables and executable samples are not bundled.

- page-type: `javascript-instance-data-property`
- browser-compat: `javascript.builtins.Array.@@unscopables`

## Reference text

The **`[Symbol.unscopables]`** data property of `Array.prototype` is shared by all [Array](Web-JavaScript-Reference-Global_Objects-Array--7d63b9ddc6.md) instances. It contains property names that were not included in the ECMAScript standard prior to the ES2015 version and that are ignored for [`with`](https://developer.mozilla.org/en-US/docs/Web/JavaScript/Reference/Statements/with) statement-binding purposes.

## Value

A [`null`-prototype object](Web-JavaScript-Reference-Global_Objects-Object--55db2b39ff.md) with property names given below and their values set to `true`.

[MDN js_property_attributes](https://developer.mozilla.org/en-US/docs/Web/JavaScript/Reference/Global_Objects/Array/Symbol.unscopables)

## Description

The default `Array` properties that are ignored for `with` statement-binding purposes are:

- [`at()`](Web-JavaScript-Reference-Global_Objects-Array-at--77ddc38a35.md)
- [`copyWithin()`](Web-JavaScript-Reference-Global_Objects-Array-copyWithin--fd90f3797a.md)
- [`entries()`](Web-JavaScript-Reference-Global_Objects-Array-entries--716db40e84.md)
- [`fill()`](Web-JavaScript-Reference-Global_Objects-Array-fill--25e49db66b.md)
- [`find()`](Web-JavaScript-Reference-Global_Objects-Array-find--bfb3fb04eb.md)
- [`findIndex()`](Web-JavaScript-Reference-Global_Objects-Array-findIndex--d4d14bbd37.md)
- [`findLast()`](Web-JavaScript-Reference-Global_Objects-Array-findLast--34495f0cc5.md)
- [`findLastIndex()`](Web-JavaScript-Reference-Global_Objects-Array-findLastIndex--af9e5ed1c2.md)
- [`flat()`](Web-JavaScript-Reference-Global_Objects-Array-flat--2506c31b00.md)
- [`flatMap()`](Web-JavaScript-Reference-Global_Objects-Array-flatMap--0c461bfe48.md)
- [`includes()`](Web-JavaScript-Reference-Global_Objects-Array-includes--7ef95d791a.md)
- [`keys()`](Web-JavaScript-Reference-Global_Objects-Array-keys--7aa0db1e2a.md)
- [`toReversed()`](Web-JavaScript-Reference-Global_Objects-Array-toReversed--387c1893ca.md)
- [`toSorted()`](Web-JavaScript-Reference-Global_Objects-Array-toSorted--623b51588c.md)
- [`toSpliced()`](Web-JavaScript-Reference-Global_Objects-Array-toSpliced--00db9a2acc.md)
- [`values()`](Web-JavaScript-Reference-Global_Objects-Array-values--2537a9855f.md)

`Array.prototype[Symbol.unscopables]` is an empty object only containing all the above property names with the value `true`. Its [prototype is `null`](Web-JavaScript-Reference-Global_Objects-Object--55db2b39ff.md), so `Object.prototype` properties like [`toString`](Web-JavaScript-Reference-Global_Objects-Object-toString--1ef83c524b.md) won't accidentally be made unscopable, and a `toString()` within the `with` statement will continue to be called on the array.

See [Symbol.unscopables](Web-JavaScript-Reference-Global_Objects-Symbol-unscopables--2aa24191ea.md) for how to set unscopable properties for your own objects.

## Examples

Imagine the `values.push('something')` call below is in code that was written prior to ECMAScript 2015.

```js
var values = [];

with (values) {
  values.push("something");
}
```

When ECMAScript 2015 introduced the [Array.prototype.values()](https://developer.mozilla.org/en-US/docs/Web/JavaScript/Reference/Global_Objects/Array/prototype/values) method, the `with` statement in the above code started to interpret `values` as the `values.values` array method instead of the external `values` variable. The `values.push('something')` call would break because it's now accessing `push` on the `values.values` method. This caused a bug to be reported to Firefox ([Firefox Bug 883914](https://bugzil.la/883914)).

So the `[Symbol.unscopables]` data property for `Array.prototype` causes the `Array` properties introduced in ECMAScript 2015 to be ignored for `with` statement-binding purposes — allowing code that was written prior to ECMAScript 2015 to continue working as expected, rather than breaking.

## Specifications

[Specification links — open upstream](https://developer.mozilla.org/en-US/docs/Web/JavaScript/Reference/Global_Objects/Array/Symbol.unscopables)

## Browser compatibility

[Browser compatibility table — open upstream](https://developer.mozilla.org/en-US/docs/Web/JavaScript/Reference/Global_Objects/Array/Symbol.unscopables)

## See also

- [Polyfill of `Array.prototype[Symbol.unscopables]` in `core-js`](https://github.com/zloirock/core-js#ecmascript-array)
- [Indexed collections](Web-JavaScript-Guide-Indexed_collections--2895461269.md) guide
- [Array](Web-JavaScript-Reference-Global_Objects-Array--7d63b9ddc6.md)
- [with](https://developer.mozilla.org/en-US/docs/Web/JavaScript/Reference/Global_Objects/Statements/with)
- [Symbol.unscopables](Web-JavaScript-Reference-Global_Objects-Symbol-unscopables--2aa24191ea.md)
