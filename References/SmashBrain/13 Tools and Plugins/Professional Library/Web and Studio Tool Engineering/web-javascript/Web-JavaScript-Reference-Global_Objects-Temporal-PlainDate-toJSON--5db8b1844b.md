---
title: MDN — Temporal.PlainDate.prototype.toJSON()
date: '2026-10-24'
tags:
- research
- studio-knowledge
- mdn
type: imported-reference
source_url: https://developer.mozilla.org/en-US/docs/Web/JavaScript/Reference/Global_Objects/Temporal/PlainDate/toJSON
source_revision: c6a89971a820ca6b76479a7ffc1b32c09aae2415
source_sha256: 9bf89b1dcd45fffd344458f31a98bd1ce65446dac06e4ab2453137a7d6ce95b4
review_status: automatically-converted; not individually manually studied
implementation_status: examples not executed
license: CC-BY-SA-2.5 prose; code terms depend on original date
platform: Web APIs and studio tooling; not Roblox APIs
source_prose_words: 153
---

# MDN — Temporal.PlainDate.prototype.toJSON()

Related: [Topic index](INDEX.md) · [Scope and conversion guide](../READ%20ME.md) · [JSON.parse()](Web-JavaScript-Reference-Global_Objects-JSON-parse--c41aac6af9.md) · [JSON.stringify()](Web-JavaScript-Reference-Global_Objects-JSON-stringify--ccf30de23e.md) · [Temporal.PlainDate](Web-JavaScript-Reference-Global_Objects-Temporal-PlainDate--1f5897ab8a.md) · [Temporal.PlainDate.from()](Web-JavaScript-Reference-Global_Objects-Temporal-PlainDate-from--01f18d98be.md) · [Temporal.PlainDate.prototype.toLocaleString()](Web-JavaScript-Reference-Global_Objects-Temporal-PlainDate-toLoca--1860c0bf64.md) · [Temporal.PlainDate.prototype.toString()](Web-JavaScript-Reference-Global_Objects-Temporal-PlainDate-toStri--449accf3df.md)

> **Evidence:** licensed primary reference, automatically converted from a pinned source. Not a manual study or a tested SMASH implementation. Web-specific syntax must not be pasted into Luau.

## Attribution and scope

Original authors: **MDN contributors**. [Canonical page](https://developer.mozilla.org/en-US/docs/Web/JavaScript/Reference/Global_Objects/Temporal/PlainDate/toJSON) · [Pinned source](https://github.com/mdn/content/blob/c6a89971a820ca6b76479a7ffc1b32c09aae2415/files/en-us/web/javascript/reference/global_objects/temporal/plaindate/tojson/index.md) · [Contributor history](https://github.com/mdn/content/commits/c6a89971a820ca6b76479a7ffc1b32c09aae2415/files/en-us/web/javascript/reference/global_objects/temporal/plaindate/tojson/index.md).

Prose and this converted prose derivative: [CC BY-SA 2.5](https://creativecommons.org/licenses/by-sa/2.5/). Code examples have date-dependent CC0 or MIT terms; [complete upstream license](../Records/MDN-LICENSE.txt). Changes: local navigation, provenance metadata, template fallbacks and linked rather than copied media. Dynamic compatibility tables and executable samples are not bundled.

- page-type: `javascript-instance-method`
- browser-compat: `javascript.builtins.Temporal.PlainDate.toJSON`

## Reference text

The **`toJSON()`** method of [Temporal.PlainDate](Web-JavaScript-Reference-Global_Objects-Temporal-PlainDate--1f5897ab8a.md) instances returns a string representing this date in the same [RFC 9557 format](Web-JavaScript-Reference-Global_Objects-Temporal-PlainDate--1f5897ab8a.md) as calling [toString()](Web-JavaScript-Reference-Global_Objects-Temporal-PlainDate-toStri--449accf3df.md). It is intended to be implicitly called by [JSON.stringify()](Web-JavaScript-Reference-Global_Objects-JSON-stringify--ccf30de23e.md).

## Syntax

```js-nolint
toJSON()
```

### Parameters

None.

### Return value

A string representing the given date in the [RFC 9557 format](Web-JavaScript-Reference-Global_Objects-Temporal-PlainDate--1f5897ab8a.md), with the calendar annotation included if it is not `"iso8601"`.

## Description

The `toJSON()` method is automatically called by [JSON.stringify()](Web-JavaScript-Reference-Global_Objects-JSON-stringify--ccf30de23e.md) when a `Temporal.PlainDate` object is stringified. This method is generally intended to, by default, usefully serialize `Temporal.PlainDate` objects during [JSON](https://developer.mozilla.org/en-US/docs/Glossary/JSON) serialization, which can then be deserialized using the [Temporal.PlainDate.from()](Web-JavaScript-Reference-Global_Objects-Temporal-PlainDate-from--01f18d98be.md) function within the reviver of [JSON.parse()](Web-JavaScript-Reference-Global_Objects-JSON-parse--c41aac6af9.md).

## Examples

### Using toJSON()

```js
const date = Temporal.PlainDate.from({ year: 2021, month: 8, day: 1 });
const dateStr = date.toJSON(); // '2021-08-01'
const d2 = Temporal.PlainDate.from(dateStr);
```

### JSON serialization and parsing

This example shows how `Temporal.PlainDate` can be serialized as JSON without extra effort, and how to parse it back.

```js
const date = Temporal.PlainDate.from({ year: 2021, month: 8, day: 1 });
const jsonStr = JSON.stringify({ date }); // '{"date":"2021-08-01"}'
const obj = JSON.parse(jsonStr, (key, value) => {
  if (key === "date") {
    return Temporal.PlainDate.from(value);
  }
  return value;
});
```

## Specifications

[Specification links — open upstream](https://developer.mozilla.org/en-US/docs/Web/JavaScript/Reference/Global_Objects/Temporal/PlainDate/toJSON)

## Browser compatibility

[Browser compatibility table — open upstream](https://developer.mozilla.org/en-US/docs/Web/JavaScript/Reference/Global_Objects/Temporal/PlainDate/toJSON)

## See also

- [Temporal.PlainDate](Web-JavaScript-Reference-Global_Objects-Temporal-PlainDate--1f5897ab8a.md)
- [Temporal.PlainDate.from()](Web-JavaScript-Reference-Global_Objects-Temporal-PlainDate-from--01f18d98be.md)
- [Temporal.PlainDate.prototype.toString()](Web-JavaScript-Reference-Global_Objects-Temporal-PlainDate-toStri--449accf3df.md)
- [Temporal.PlainDate.prototype.toLocaleString()](Web-JavaScript-Reference-Global_Objects-Temporal-PlainDate-toLoca--1860c0bf64.md)
