---
title: MDN — Temporal.Instant.prototype.valueOf()
date: '2026-10-24'
tags:
- research
- studio-knowledge
- mdn
type: imported-reference
source_url: https://developer.mozilla.org/en-US/docs/Web/JavaScript/Reference/Global_Objects/Temporal/Instant/valueOf
source_revision: c6a89971a820ca6b76479a7ffc1b32c09aae2415
source_sha256: 50ca527ab13c19a019cf0620993b87cf61d24c80852dcc57934d2e3277eace2c
review_status: automatically-converted; not individually manually studied
implementation_status: examples not executed
license: CC-BY-SA-2.5 prose; code terms depend on original date
platform: Web APIs and studio tooling; not Roblox APIs
source_prose_words: 153
---

# MDN — Temporal.Instant.prototype.valueOf()

Related: [Topic index](INDEX.md) · [Scope and conversion guide](../READ%20ME.md) · [JavaScript data types and data structures](Web-JavaScript-Guide-Data_structures--9be14f31a3.md) · [Number](Web-JavaScript-Reference-Global_Objects-Number--8fce2cc365.md) · [Temporal.Instant](Web-JavaScript-Reference-Global_Objects-Temporal-Instant--95a8ac49f3.md) · [Temporal.Instant.prototype.toJSON()](Web-JavaScript-Reference-Global_Objects-Temporal-Instant-toJSON--8decb5550a.md) · [Temporal.Instant.prototype.toLocaleString()](Web-JavaScript-Reference-Global_Objects-Temporal-Instant-toLocale--540f8f8078.md) · [Temporal.Instant.prototype.toString()](Web-JavaScript-Reference-Global_Objects-Temporal-Instant-toString--eb0605c2a4.md)

> **Evidence:** licensed primary reference, automatically converted from a pinned source. Not a manual study or a tested SMASH implementation. Web-specific syntax must not be pasted into Luau.

## Attribution and scope

Original authors: **MDN contributors**. [Canonical page](https://developer.mozilla.org/en-US/docs/Web/JavaScript/Reference/Global_Objects/Temporal/Instant/valueOf) · [Pinned source](https://github.com/mdn/content/blob/c6a89971a820ca6b76479a7ffc1b32c09aae2415/files/en-us/web/javascript/reference/global_objects/temporal/instant/valueof/index.md) · [Contributor history](https://github.com/mdn/content/commits/c6a89971a820ca6b76479a7ffc1b32c09aae2415/files/en-us/web/javascript/reference/global_objects/temporal/instant/valueof/index.md).

Prose and this converted prose derivative: [CC BY-SA 2.5](https://creativecommons.org/licenses/by-sa/2.5/). Code examples have date-dependent CC0 or MIT terms; [complete upstream license](../Records/MDN-LICENSE.txt). Changes: local navigation, provenance metadata, template fallbacks and linked rather than copied media. Dynamic compatibility tables and executable samples are not bundled.

- page-type: `javascript-instance-method`
- browser-compat: `javascript.builtins.Temporal.Instant.valueOf`

## Reference text

The **`valueOf()`** method of [Temporal.Instant](Web-JavaScript-Reference-Global_Objects-Temporal-Instant--95a8ac49f3.md) instances throws a [TypeError](Web-JavaScript-Reference-Global_Objects-TypeError--6d994e6ace.md), which prevents `Temporal.Instant` instances from being [implicitly converted to primitives](Web-JavaScript-Guide-Data_structures--9be14f31a3.md) when used in arithmetic or comparison operations.

## Syntax

```js-nolint
valueOf()
```

### Parameters

None.

### Return value

None.

### Exceptions

- [TypeError](Web-JavaScript-Reference-Global_Objects-TypeError--6d994e6ace.md)
  - : Always thrown.

## Description

Because both [primitive conversion](Web-JavaScript-Guide-Data_structures--9be14f31a3.md) and [number conversion](Web-JavaScript-Reference-Global_Objects-Number--8fce2cc365.md) call `valueOf()` before `toString()`, if `valueOf()` is absent, then an expression like `instant1 > instant2` would implicitly compare them as strings, which may have unexpected results. By throwing a `TypeError`, `Temporal.Instant` instances prevent such implicit conversions. You need to explicitly convert them to numbers using [Temporal.Instant.prototype.epochNanoseconds](https://developer.mozilla.org/en-US/docs/Web/JavaScript/Reference/Global_Objects/Temporal/Instant/epochNanoseconds), or use the [Temporal.Instant.compare()](https://developer.mozilla.org/en-US/docs/Web/JavaScript/Reference/Global_Objects/Temporal/Instant/compare) static method to compare them.

## Examples

### Arithmetic and comparison operations on Temporal.Instant

All arithmetic and comparison operations on `Temporal.Instant` instances should use the dedicated methods or convert them to primitives explicitly.

```js
const instant1 = Temporal.Instant.fromEpochMilliseconds(0);
const instant2 = Temporal.Instant.fromEpochMilliseconds(1000);
instant1 > instant2; // TypeError: can't convert Instant to primitive type
instant1.epochNanoseconds > instant2.epochNanoseconds; // false
Temporal.Instant.compare(instant1, instant2); // -1

instant2 - instant1; // TypeError: can't convert Instant to primitive type
instant2.since(instant1).toString(); // "PT1S"
```

## Specifications

[Specification links — open upstream](https://developer.mozilla.org/en-US/docs/Web/JavaScript/Reference/Global_Objects/Temporal/Instant/valueOf)

## Browser compatibility

[Browser compatibility table — open upstream](https://developer.mozilla.org/en-US/docs/Web/JavaScript/Reference/Global_Objects/Temporal/Instant/valueOf)

## See also

- [Temporal.Instant](Web-JavaScript-Reference-Global_Objects-Temporal-Instant--95a8ac49f3.md)
- [Temporal.Instant.prototype.toString()](Web-JavaScript-Reference-Global_Objects-Temporal-Instant-toString--eb0605c2a4.md)
- [Temporal.Instant.prototype.toJSON()](Web-JavaScript-Reference-Global_Objects-Temporal-Instant-toJSON--8decb5550a.md)
- [Temporal.Instant.prototype.toLocaleString()](Web-JavaScript-Reference-Global_Objects-Temporal-Instant-toLocale--540f8f8078.md)
