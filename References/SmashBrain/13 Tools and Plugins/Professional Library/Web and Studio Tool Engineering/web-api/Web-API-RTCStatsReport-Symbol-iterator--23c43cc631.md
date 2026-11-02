---
title: 'MDN — RTCStatsReport: [Symbol.iterator]() method'
date: '2026-10-24'
tags:
- research
- studio-knowledge
- mdn
type: imported-reference
source_url: https://developer.mozilla.org/en-US/docs/Web/API/RTCStatsReport/Symbol.iterator
source_revision: c6a89971a820ca6b76479a7ffc1b32c09aae2415
source_sha256: 8c2dfd36ac5b7b29a5ae5978c2a33922d28940fcc14387c198a3642e73447ee0
review_status: automatically-converted; not individually manually studied
implementation_status: examples not executed
license: CC-BY-SA-2.5 prose; code terms depend on original date
platform: Web APIs and studio tooling; not Roblox APIs
source_prose_words: 165
---

# MDN — RTCStatsReport: [Symbol.iterator]() method

Related: [Topic index](INDEX.md) · [Scope and conversion guide](../READ%20ME.md) · [RTCStatsReport](Web-API-RTCStatsReport--2f11e0381d.md) · [RTCStatsReport: entries() method](Web-API-RTCStatsReport-entries--1a0302c7b0.md) · [Iterator](../web-javascript/Web-JavaScript-Reference-Global_Objects-Iterator--5eb2a75099.md) · [Map.prototypeSymbol.iterator()](../web-javascript/Web-JavaScript-Reference-Global_Objects-Map-Symbol-iterator--8a866d24f6.md) · [Iteration protocols](../web-javascript/Web-JavaScript-Reference-Iteration_protocols--02fa3206c8.md) · [Spread syntax (...)](../web-javascript/Web-JavaScript-Reference-Operators-Spread_syntax--70a72d0cb2.md)

> **Evidence:** licensed primary reference, automatically converted from a pinned source. Not a manual study or a tested SMASH implementation. Web-specific syntax must not be pasted into Luau.

## Attribution and scope

Original authors: **MDN contributors**. [Canonical page](https://developer.mozilla.org/en-US/docs/Web/API/RTCStatsReport/Symbol.iterator) · [Pinned source](https://github.com/mdn/content/blob/c6a89971a820ca6b76479a7ffc1b32c09aae2415/files/en-us/web/api/rtcstatsreport/symbol.iterator/index.md) · [Contributor history](https://github.com/mdn/content/commits/c6a89971a820ca6b76479a7ffc1b32c09aae2415/files/en-us/web/api/rtcstatsreport/symbol.iterator/index.md).

Prose and this converted prose derivative: [CC BY-SA 2.5](https://creativecommons.org/licenses/by-sa/2.5/). Code examples have date-dependent CC0 or MIT terms; [complete upstream license](../Records/MDN-LICENSE.txt). Changes: local navigation, provenance metadata, template fallbacks and linked rather than copied media. Dynamic compatibility tables and executable samples are not bundled.

- page-type: `web-api-instance-method`
- browser-compat: `api.RTCStatsReport.@@iterator`

## Reference text

The **`[Symbol.iterator]()`** method of the [RTCStatsReport](Web-API-RTCStatsReport--2f11e0381d.md) interface implements the [iterable protocol](../web-javascript/Web-JavaScript-Reference-Iteration_protocols--02fa3206c8.md) and allows statistics reports to be consumed by most syntaxes expecting iterables, such as the [spread syntax](../web-javascript/Web-JavaScript-Reference-Operators-Spread_syntax--70a72d0cb2.md) and [for...of](https://developer.mozilla.org/en-US/docs/Web/JavaScript/Reference/Global_Objects/Statements/for///of) loops.
It returns an [iterator object](../web-javascript/Web-JavaScript-Reference-Global_Objects-Iterator--5eb2a75099.md) that yields the key-value pairs of the report in insertion order.

The initial value of this property is the same function object as the initial value of the [RTCStatsReport.entries()](Web-API-RTCStatsReport-entries--1a0302c7b0.md) method.

The method is otherwise the same as [`Map.prototype[Symbol.iterator]()`](../web-javascript/Web-JavaScript-Reference-Global_Objects-Map-Symbol-iterator--8a866d24f6.md).

## Syntax

```js-nolint
RTCStatsReport[Symbol.iterator]()
```

### Parameters

None.

### Return value

The same return value as [RTCStatsReport.entries()](Web-API-RTCStatsReport-entries--1a0302c7b0.md).
This is a new [iterable iterator object](../web-javascript/Web-JavaScript-Reference-Global_Objects-Iterator--5eb2a75099.md) that yields the key-value (`id`-"statistics dictionary") pairs of the report.

## Specifications

[Specification links — open upstream](https://developer.mozilla.org/en-US/docs/Web/API/RTCStatsReport/Symbol.iterator)

## Browser compatibility

[Browser compatibility table — open upstream](https://developer.mozilla.org/en-US/docs/Web/API/RTCStatsReport/Symbol.iterator)

## See also

- [RTCStatsReport.entries()](Web-API-RTCStatsReport-entries--1a0302c7b0.md)
- [`Map.prototype[Symbol.iterator]()`](../web-javascript/Web-JavaScript-Reference-Global_Objects-Map-Symbol-iterator--8a866d24f6.md)
