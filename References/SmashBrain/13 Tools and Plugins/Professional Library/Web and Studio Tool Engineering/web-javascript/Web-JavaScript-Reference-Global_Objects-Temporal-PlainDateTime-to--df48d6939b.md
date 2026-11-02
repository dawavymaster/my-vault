---
title: MDN — Temporal.PlainDateTime.prototype.toJSON()
date: '2026-10-24'
tags:
- research
- studio-knowledge
- mdn
type: imported-reference
source_url: https://developer.mozilla.org/en-US/docs/Web/JavaScript/Reference/Global_Objects/Temporal/PlainDateTime/toJSON
source_revision: c6a89971a820ca6b76479a7ffc1b32c09aae2415
source_sha256: 782494b9c98ef14adfc5147537dc43cf5b9e7b5897947211a6c4f8cdfaa5e909
review_status: automatically-converted; not individually manually studied
implementation_status: examples not executed
license: CC-BY-SA-2.5 prose; code terms depend on original date
platform: Web APIs and studio tooling; not Roblox APIs
source_prose_words: 155
---

# MDN — Temporal.PlainDateTime.prototype.toJSON()

Related: [Topic index](INDEX.md) · [Scope and conversion guide](../READ%20ME.md) · [JSON.parse()](Web-JavaScript-Reference-Global_Objects-JSON-parse--c41aac6af9.md) · [JSON.stringify()](Web-JavaScript-Reference-Global_Objects-JSON-stringify--ccf30de23e.md) · [Temporal.PlainDateTime](Web-JavaScript-Reference-Global_Objects-Temporal-PlainDateTime--6561d8d7ee.md) · [Temporal.PlainDateTime.from()](Web-JavaScript-Reference-Global_Objects-Temporal-PlainDateTime-fr--ffd2c59b38.md) · [Temporal.PlainDateTime.prototype.toLocaleString()](Web-JavaScript-Reference-Global_Objects-Temporal-PlainDateTime-to--5afa256180.md) · [Temporal.PlainDateTime.prototype.toString()](Web-JavaScript-Reference-Global_Objects-Temporal-PlainDateTime-to--7cab64c888.md)

> **Evidence:** licensed primary reference, automatically converted from a pinned source. Not a manual study or a tested SMASH implementation. Web-specific syntax must not be pasted into Luau.

## Attribution and scope

Original authors: **MDN contributors**. [Canonical page](https://developer.mozilla.org/en-US/docs/Web/JavaScript/Reference/Global_Objects/Temporal/PlainDateTime/toJSON) · [Pinned source](https://github.com/mdn/content/blob/c6a89971a820ca6b76479a7ffc1b32c09aae2415/files/en-us/web/javascript/reference/global_objects/temporal/plaindatetime/tojson/index.md) · [Contributor history](https://github.com/mdn/content/commits/c6a89971a820ca6b76479a7ffc1b32c09aae2415/files/en-us/web/javascript/reference/global_objects/temporal/plaindatetime/tojson/index.md).

Prose and this converted prose derivative: [CC BY-SA 2.5](https://creativecommons.org/licenses/by-sa/2.5/). Code examples have date-dependent CC0 or MIT terms; [complete upstream license](../Records/MDN-LICENSE.txt). Changes: local navigation, provenance metadata, template fallbacks and linked rather than copied media. Dynamic compatibility tables and executable samples are not bundled.

- page-type: `javascript-instance-method`
- browser-compat: `javascript.builtins.Temporal.PlainDateTime.toJSON`

## Reference text

The **`toJSON()`** method of [Temporal.PlainDateTime](Web-JavaScript-Reference-Global_Objects-Temporal-PlainDateTime--6561d8d7ee.md) instances returns a string representing this date-time in the same [RFC 9557 format](Web-JavaScript-Reference-Global_Objects-Temporal-PlainDateTime--6561d8d7ee.md) as calling [toString()](Web-JavaScript-Reference-Global_Objects-Temporal-PlainDateTime-to--7cab64c888.md). It is intended to be implicitly called by [JSON.stringify()](Web-JavaScript-Reference-Global_Objects-JSON-stringify--ccf30de23e.md).

## Syntax

```js-nolint
toJSON()
```

### Parameters

None.

### Return value

A string representing the given date-time in the [RFC 9557 format](Web-JavaScript-Reference-Global_Objects-Temporal-PlainDateTime--6561d8d7ee.md), with the calendar annotation included if it is not `"iso8601"`.

## Description

The `toJSON()` method is automatically called by [JSON.stringify()](Web-JavaScript-Reference-Global_Objects-JSON-stringify--ccf30de23e.md) when a `Temporal.PlainDateTime` object is stringified. This method is generally intended to, by default, usefully serialize `Temporal.PlainDateTime` objects during [JSON](https://developer.mozilla.org/en-US/docs/Glossary/JSON) serialization, which can then be deserialized using the [Temporal.PlainDateTime.from()](Web-JavaScript-Reference-Global_Objects-Temporal-PlainDateTime-fr--ffd2c59b38.md) function within the reviver of [JSON.parse()](Web-JavaScript-Reference-Global_Objects-JSON-parse--c41aac6af9.md).

## Examples

### Using toJSON()

```js
const dt = Temporal.PlainDateTime.from({ year: 2021, month: 8, day: 1 });
const dtStr = dt.toJSON(); // '2021-08-01T00:00:00'
const dt2 = Temporal.PlainDateTime.from(dtStr);
```

### JSON serialization and parsing

This example shows how `Temporal.PlainDateTime` can be serialized as JSON without extra effort, and how to parse it back.

```js
const dt = Temporal.PlainDateTime.from({ year: 2021, month: 8, day: 1 });
const jsonStr = JSON.stringify({ nextBilling: dt }); // '{"nextBilling":"2021-08-01T00:00:00"}'
const obj = JSON.parse(jsonStr, (key, value) => {
  if (key === "nextBilling") {
    return Temporal.PlainDateTime.from(value);
  }
  return value;
});
```

## Specifications

[Specification links — open upstream](https://developer.mozilla.org/en-US/docs/Web/JavaScript/Reference/Global_Objects/Temporal/PlainDateTime/toJSON)

## Browser compatibility

[Browser compatibility table — open upstream](https://developer.mozilla.org/en-US/docs/Web/JavaScript/Reference/Global_Objects/Temporal/PlainDateTime/toJSON)

## See also

- [Temporal.PlainDateTime](Web-JavaScript-Reference-Global_Objects-Temporal-PlainDateTime--6561d8d7ee.md)
- [Temporal.PlainDateTime.from()](Web-JavaScript-Reference-Global_Objects-Temporal-PlainDateTime-fr--ffd2c59b38.md)
- [Temporal.PlainDateTime.prototype.toString()](Web-JavaScript-Reference-Global_Objects-Temporal-PlainDateTime-to--7cab64c888.md)
- [Temporal.PlainDateTime.prototype.toLocaleString()](Web-JavaScript-Reference-Global_Objects-Temporal-PlainDateTime-to--5afa256180.md)
