---
title: MDN — Temporal.PlainDateTime.prototype.valueOf()
date: '2026-10-24'
tags:
- research
- studio-knowledge
- mdn
type: imported-reference
source_url: https://developer.mozilla.org/en-US/docs/Web/JavaScript/Reference/Global_Objects/Temporal/PlainDateTime/valueOf
source_revision: c6a89971a820ca6b76479a7ffc1b32c09aae2415
source_sha256: ae15c5e7f2785f9f2d69da260752893bbb3fe9da41a95da9037618496ca61641
review_status: automatically-converted; not individually manually studied
implementation_status: examples not executed
license: CC-BY-SA-2.5 prose; code terms depend on original date
platform: Web APIs and studio tooling; not Roblox APIs
source_prose_words: 153
---

# MDN — Temporal.PlainDateTime.prototype.valueOf()

Related: [Topic index](INDEX.md) · [Scope and conversion guide](../READ%20ME.md) · [JavaScript data types and data structures](Web-JavaScript-Guide-Data_structures--9be14f31a3.md) · [Number](Web-JavaScript-Reference-Global_Objects-Number--8fce2cc365.md) · [Temporal.PlainDateTime](Web-JavaScript-Reference-Global_Objects-Temporal-PlainDateTime--6561d8d7ee.md) · [Temporal.PlainDateTime.compare()](Web-JavaScript-Reference-Global_Objects-Temporal-PlainDateTime-co--03fbb92964.md) · [Temporal.PlainDateTime.prototype.toJSON()](Web-JavaScript-Reference-Global_Objects-Temporal-PlainDateTime-to--df48d6939b.md) · [Temporal.PlainDateTime.prototype.toLocaleString()](Web-JavaScript-Reference-Global_Objects-Temporal-PlainDateTime-to--5afa256180.md)

> **Evidence:** licensed primary reference, automatically converted from a pinned source. Not a manual study or a tested SMASH implementation. Web-specific syntax must not be pasted into Luau.

## Attribution and scope

Original authors: **MDN contributors**. [Canonical page](https://developer.mozilla.org/en-US/docs/Web/JavaScript/Reference/Global_Objects/Temporal/PlainDateTime/valueOf) · [Pinned source](https://github.com/mdn/content/blob/c6a89971a820ca6b76479a7ffc1b32c09aae2415/files/en-us/web/javascript/reference/global_objects/temporal/plaindatetime/valueof/index.md) · [Contributor history](https://github.com/mdn/content/commits/c6a89971a820ca6b76479a7ffc1b32c09aae2415/files/en-us/web/javascript/reference/global_objects/temporal/plaindatetime/valueof/index.md).

Prose and this converted prose derivative: [CC BY-SA 2.5](https://creativecommons.org/licenses/by-sa/2.5/). Code examples have date-dependent CC0 or MIT terms; [complete upstream license](../Records/MDN-LICENSE.txt). Changes: local navigation, provenance metadata, template fallbacks and linked rather than copied media. Dynamic compatibility tables and executable samples are not bundled.

- page-type: `javascript-instance-method`
- browser-compat: `javascript.builtins.Temporal.PlainDateTime.valueOf`

## Reference text

The **`valueOf()`** method of [Temporal.PlainDateTime](Web-JavaScript-Reference-Global_Objects-Temporal-PlainDateTime--6561d8d7ee.md) instances throws a [TypeError](Web-JavaScript-Reference-Global_Objects-TypeError--6d994e6ace.md), which prevents `Temporal.PlainDateTime` instances from being [implicitly converted to primitives](Web-JavaScript-Guide-Data_structures--9be14f31a3.md) when used in arithmetic or comparison operations.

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

Because both [primitive conversion](Web-JavaScript-Guide-Data_structures--9be14f31a3.md) and [number conversion](Web-JavaScript-Reference-Global_Objects-Number--8fce2cc365.md) call `valueOf()` before `toString()`, if `valueOf()` is absent, then an expression like `dateTime1 > dateTime2` would implicitly compare them as strings, which may have unexpected results. By throwing a `TypeError`, `Temporal.PlainDateTime` instances prevent such implicit conversions. You need to explicitly convert them to strings using [Temporal.PlainDateTime.prototype.toString()](Web-JavaScript-Reference-Global_Objects-Temporal-PlainDateTime-to--7cab64c888.md), or use the [Temporal.PlainDateTime.compare()](Web-JavaScript-Reference-Global_Objects-Temporal-PlainDateTime-co--03fbb92964.md) static method to compare them.

## Examples

### Arithmetic and comparison operations on Temporal.PlainDateTime

All arithmetic and comparison operations on `Temporal.PlainDateTime` instances should use the dedicated methods or convert them to primitives explicitly.

```js
const dt1 = Temporal.PlainDateTime.from("2022-01-01T00:00:00");
const dt2 = Temporal.PlainDateTime.from("2022-07-01T00:00:00");
dt1 > dt2; // TypeError: can't convert PlainDateTime to primitive type
Temporal.PlainDateTime.compare(dt1, dt2); // -1

dt2 - dt1; // TypeError: can't convert PlainDateTime to primitive type
dt2.since(dt1).toString(); // "P181D"
```

## Specifications

[Specification links — open upstream](https://developer.mozilla.org/en-US/docs/Web/JavaScript/Reference/Global_Objects/Temporal/PlainDateTime/valueOf)

## Browser compatibility

[Browser compatibility table — open upstream](https://developer.mozilla.org/en-US/docs/Web/JavaScript/Reference/Global_Objects/Temporal/PlainDateTime/valueOf)

## See also

- [Temporal.PlainDateTime](Web-JavaScript-Reference-Global_Objects-Temporal-PlainDateTime--6561d8d7ee.md)
- [Temporal.PlainDateTime.prototype.toString()](Web-JavaScript-Reference-Global_Objects-Temporal-PlainDateTime-to--7cab64c888.md)
- [Temporal.PlainDateTime.prototype.toJSON()](Web-JavaScript-Reference-Global_Objects-Temporal-PlainDateTime-to--df48d6939b.md)
- [Temporal.PlainDateTime.prototype.toLocaleString()](Web-JavaScript-Reference-Global_Objects-Temporal-PlainDateTime-to--5afa256180.md)
