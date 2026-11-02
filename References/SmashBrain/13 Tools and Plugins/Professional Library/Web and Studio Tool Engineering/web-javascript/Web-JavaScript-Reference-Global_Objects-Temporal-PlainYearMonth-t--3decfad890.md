---
title: MDN — Temporal.PlainYearMonth.prototype.toJSON()
date: '2026-10-24'
tags:
- research
- studio-knowledge
- mdn
type: imported-reference
source_url: https://developer.mozilla.org/en-US/docs/Web/JavaScript/Reference/Global_Objects/Temporal/PlainYearMonth/toJSON
source_revision: c6a89971a820ca6b76479a7ffc1b32c09aae2415
source_sha256: d78e616d8baaadb7fe8db1441c99e6c29fa188f44b6df0048910976f1c3911a4
review_status: automatically-converted; not individually manually studied
implementation_status: examples not executed
license: CC-BY-SA-2.5 prose; code terms depend on original date
platform: Web APIs and studio tooling; not Roblox APIs
source_prose_words: 154
---

# MDN — Temporal.PlainYearMonth.prototype.toJSON()

Related: [Topic index](INDEX.md) · [Scope and conversion guide](../READ%20ME.md) · [JSON.parse()](Web-JavaScript-Reference-Global_Objects-JSON-parse--c41aac6af9.md) · [JSON.stringify()](Web-JavaScript-Reference-Global_Objects-JSON-stringify--ccf30de23e.md) · [Temporal.PlainYearMonth](Web-JavaScript-Reference-Global_Objects-Temporal-PlainYearMonth--23d756d1ee.md) · [Temporal.PlainYearMonth.from()](Web-JavaScript-Reference-Global_Objects-Temporal-PlainYearMonth-f--0ca2d75849.md) · [Temporal.PlainYearMonth.prototype.toLocaleString()](Web-JavaScript-Reference-Global_Objects-Temporal-PlainYearMonth-t--fcb290f1a5.md) · [Temporal.PlainYearMonth.prototype.toString()](Web-JavaScript-Reference-Global_Objects-Temporal-PlainYearMonth-t--18df557672.md)

> **Evidence:** licensed primary reference, automatically converted from a pinned source. Not a manual study or a tested SMASH implementation. Web-specific syntax must not be pasted into Luau.

## Attribution and scope

Original authors: **MDN contributors**. [Canonical page](https://developer.mozilla.org/en-US/docs/Web/JavaScript/Reference/Global_Objects/Temporal/PlainYearMonth/toJSON) · [Pinned source](https://github.com/mdn/content/blob/c6a89971a820ca6b76479a7ffc1b32c09aae2415/files/en-us/web/javascript/reference/global_objects/temporal/plainyearmonth/tojson/index.md) · [Contributor history](https://github.com/mdn/content/commits/c6a89971a820ca6b76479a7ffc1b32c09aae2415/files/en-us/web/javascript/reference/global_objects/temporal/plainyearmonth/tojson/index.md).

Prose and this converted prose derivative: [CC BY-SA 2.5](https://creativecommons.org/licenses/by-sa/2.5/). Code examples have date-dependent CC0 or MIT terms; [complete upstream license](../Records/MDN-LICENSE.txt). Changes: local navigation, provenance metadata, template fallbacks and linked rather than copied media. Dynamic compatibility tables and executable samples are not bundled.

- page-type: `javascript-instance-method`
- browser-compat: `javascript.builtins.Temporal.PlainYearMonth.toJSON`

## Reference text

The **`toJSON()`** method of [Temporal.PlainYearMonth](Web-JavaScript-Reference-Global_Objects-Temporal-PlainYearMonth--23d756d1ee.md) instances returns a string representing this year-month in the same [RFC 9557 format](Web-JavaScript-Reference-Global_Objects-Temporal-PlainYearMonth--23d756d1ee.md) as calling [toString()](Web-JavaScript-Reference-Global_Objects-Temporal-PlainYearMonth-t--18df557672.md). It is intended to be implicitly called by [JSON.stringify()](Web-JavaScript-Reference-Global_Objects-JSON-stringify--ccf30de23e.md).

## Syntax

```js-nolint
toJSON()
```

### Parameters

None.

### Return value

A string representing the given date in the [RFC 9557 format](Web-JavaScript-Reference-Global_Objects-Temporal-PlainYearMonth--23d756d1ee.md), with the calendar annotation included if it is not `"iso8601"`.

## Description

The `toJSON()` method is automatically called by [JSON.stringify()](Web-JavaScript-Reference-Global_Objects-JSON-stringify--ccf30de23e.md) when a `Temporal.PlainYearMonth` object is stringified. This method is generally intended to, by default, usefully serialize `Temporal.PlainYearMonth` objects during [JSON](https://developer.mozilla.org/en-US/docs/Glossary/JSON) serialization, which can then be deserialized using the [Temporal.PlainYearMonth.from()](Web-JavaScript-Reference-Global_Objects-Temporal-PlainYearMonth-f--0ca2d75849.md) function within the reviver of [JSON.parse()](Web-JavaScript-Reference-Global_Objects-JSON-parse--c41aac6af9.md).

## Examples

### Using toJSON()

```js
const ym = Temporal.PlainYearMonth.from({ year: 2021, month: 8 });
const ymStr = ym.toJSON(); // '2021-08'
const ym2 = Temporal.PlainYearMonth.from(ymStr);
```

### JSON serialization and parsing

This example shows how `Temporal.PlainYearMonth` can be serialized as JSON without extra effort, and how to parse it back.

```js
const ym = Temporal.PlainYearMonth.from({ year: 2021, month: 8 });
const ymStr = JSON.stringify({ event: ym }); // '{"event":"2021-08"}'
const obj = JSON.parse(ymStr, (key, value) => {
  if (key === "event") {
    return Temporal.PlainYearMonth.from(value);
  }
  return value;
});
```

## Specifications

[Specification links — open upstream](https://developer.mozilla.org/en-US/docs/Web/JavaScript/Reference/Global_Objects/Temporal/PlainYearMonth/toJSON)

## Browser compatibility

[Browser compatibility table — open upstream](https://developer.mozilla.org/en-US/docs/Web/JavaScript/Reference/Global_Objects/Temporal/PlainYearMonth/toJSON)

## See also

- [Temporal.PlainYearMonth](Web-JavaScript-Reference-Global_Objects-Temporal-PlainYearMonth--23d756d1ee.md)
- [Temporal.PlainYearMonth.from()](Web-JavaScript-Reference-Global_Objects-Temporal-PlainYearMonth-f--0ca2d75849.md)
- [Temporal.PlainYearMonth.prototype.toString()](Web-JavaScript-Reference-Global_Objects-Temporal-PlainYearMonth-t--18df557672.md)
- [Temporal.PlainYearMonth.prototype.toLocaleString()](Web-JavaScript-Reference-Global_Objects-Temporal-PlainYearMonth-t--fcb290f1a5.md)
