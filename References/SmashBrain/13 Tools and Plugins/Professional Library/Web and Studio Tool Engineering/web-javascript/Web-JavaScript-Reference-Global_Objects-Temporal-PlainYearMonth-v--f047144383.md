---
title: MDN — Temporal.PlainYearMonth.prototype.valueOf()
date: '2026-10-24'
tags:
- research
- studio-knowledge
- mdn
type: imported-reference
source_url: https://developer.mozilla.org/en-US/docs/Web/JavaScript/Reference/Global_Objects/Temporal/PlainYearMonth/valueOf
source_revision: c6a89971a820ca6b76479a7ffc1b32c09aae2415
source_sha256: 06f11ae5ffff4d94370e93a9e482ba73e908f7eca5e18e3f3a0697e06837a71f
review_status: automatically-converted; not individually manually studied
implementation_status: examples not executed
license: CC-BY-SA-2.5 prose; code terms depend on original date
platform: Web APIs and studio tooling; not Roblox APIs
source_prose_words: 153
---

# MDN — Temporal.PlainYearMonth.prototype.valueOf()

Related: [Topic index](INDEX.md) · [Scope and conversion guide](../READ%20ME.md) · [JavaScript data types and data structures](Web-JavaScript-Guide-Data_structures--9be14f31a3.md) · [Number](Web-JavaScript-Reference-Global_Objects-Number--8fce2cc365.md) · [Temporal.PlainYearMonth](Web-JavaScript-Reference-Global_Objects-Temporal-PlainYearMonth--23d756d1ee.md) · [Temporal.PlainYearMonth.compare()](Web-JavaScript-Reference-Global_Objects-Temporal-PlainYearMonth-c--b5791cf170.md) · [Temporal.PlainYearMonth.prototype.toJSON()](Web-JavaScript-Reference-Global_Objects-Temporal-PlainYearMonth-t--3decfad890.md) · [Temporal.PlainYearMonth.prototype.toLocaleString()](Web-JavaScript-Reference-Global_Objects-Temporal-PlainYearMonth-t--fcb290f1a5.md)

> **Evidence:** licensed primary reference, automatically converted from a pinned source. Not a manual study or a tested SMASH implementation. Web-specific syntax must not be pasted into Luau.

## Attribution and scope

Original authors: **MDN contributors**. [Canonical page](https://developer.mozilla.org/en-US/docs/Web/JavaScript/Reference/Global_Objects/Temporal/PlainYearMonth/valueOf) · [Pinned source](https://github.com/mdn/content/blob/c6a89971a820ca6b76479a7ffc1b32c09aae2415/files/en-us/web/javascript/reference/global_objects/temporal/plainyearmonth/valueof/index.md) · [Contributor history](https://github.com/mdn/content/commits/c6a89971a820ca6b76479a7ffc1b32c09aae2415/files/en-us/web/javascript/reference/global_objects/temporal/plainyearmonth/valueof/index.md).

Prose and this converted prose derivative: [CC BY-SA 2.5](https://creativecommons.org/licenses/by-sa/2.5/). Code examples have date-dependent CC0 or MIT terms; [complete upstream license](../Records/MDN-LICENSE.txt). Changes: local navigation, provenance metadata, template fallbacks and linked rather than copied media. Dynamic compatibility tables and executable samples are not bundled.

- page-type: `javascript-instance-method`
- browser-compat: `javascript.builtins.Temporal.PlainYearMonth.valueOf`

## Reference text

The **`valueOf()`** method of [Temporal.PlainYearMonth](Web-JavaScript-Reference-Global_Objects-Temporal-PlainYearMonth--23d756d1ee.md) instances throws a [TypeError](Web-JavaScript-Reference-Global_Objects-TypeError--6d994e6ace.md), which prevents `Temporal.PlainYearMonth` instances from being [implicitly converted to primitives](Web-JavaScript-Guide-Data_structures--9be14f31a3.md) when used in arithmetic or comparison operations.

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

Because both [primitive conversion](Web-JavaScript-Guide-Data_structures--9be14f31a3.md) and [number conversion](Web-JavaScript-Reference-Global_Objects-Number--8fce2cc365.md) call `valueOf()` before `toString()`, if `valueOf()` is absent, then an expression like `yearMonth1 > yearMonth2` would implicitly compare them as strings, which may have unexpected results. By throwing a `TypeError`, `Temporal.PlainYearMonth` instances prevent such implicit conversions. You need to explicitly convert them to strings using [Temporal.PlainYearMonth.prototype.toString()](Web-JavaScript-Reference-Global_Objects-Temporal-PlainYearMonth-t--18df557672.md), or use the [Temporal.PlainYearMonth.compare()](Web-JavaScript-Reference-Global_Objects-Temporal-PlainYearMonth-c--b5791cf170.md) static method to compare them.

## Examples

### Arithmetic and comparison operations on Temporal.PlainYearMonth

All arithmetic and comparison operations on `Temporal.PlainYearMonth` instances should use the dedicated methods or convert them to primitives explicitly.

```js
const ym1 = Temporal.PlainYearMonth.from("2021-01");
const ym2 = Temporal.PlainYearMonth.from("2021-07");
ym1 > ym2; // TypeError: can't convert PlainYearMonth to primitive type
Temporal.PlainYearMonth.compare(ym1, ym2); // -1

ym2 - ym1; // TypeError: can't convert PlainYearMonth to primitive type
ym2.since(ym1).toString(); // "P6M"
```

## Specifications

[Specification links — open upstream](https://developer.mozilla.org/en-US/docs/Web/JavaScript/Reference/Global_Objects/Temporal/PlainYearMonth/valueOf)

## Browser compatibility

[Browser compatibility table — open upstream](https://developer.mozilla.org/en-US/docs/Web/JavaScript/Reference/Global_Objects/Temporal/PlainYearMonth/valueOf)

## See also

- [Temporal.PlainYearMonth](Web-JavaScript-Reference-Global_Objects-Temporal-PlainYearMonth--23d756d1ee.md)
- [Temporal.PlainYearMonth.prototype.toString()](Web-JavaScript-Reference-Global_Objects-Temporal-PlainYearMonth-t--18df557672.md)
- [Temporal.PlainYearMonth.prototype.toJSON()](Web-JavaScript-Reference-Global_Objects-Temporal-PlainYearMonth-t--3decfad890.md)
- [Temporal.PlainYearMonth.prototype.toLocaleString()](Web-JavaScript-Reference-Global_Objects-Temporal-PlainYearMonth-t--fcb290f1a5.md)
