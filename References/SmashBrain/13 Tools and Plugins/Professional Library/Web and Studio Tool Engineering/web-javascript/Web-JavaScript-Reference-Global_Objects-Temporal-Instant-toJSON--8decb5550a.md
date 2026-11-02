---
title: MDN — Temporal.Instant.prototype.toJSON()
date: '2026-10-24'
tags:
- research
- studio-knowledge
- mdn
type: imported-reference
source_url: https://developer.mozilla.org/en-US/docs/Web/JavaScript/Reference/Global_Objects/Temporal/Instant/toJSON
source_revision: c6a89971a820ca6b76479a7ffc1b32c09aae2415
source_sha256: 0f30f639569051fba234a7d1fd2d5fb0f20266789e6ce60374aa7a04d6290dd7
review_status: automatically-converted; not individually manually studied
implementation_status: examples not executed
license: CC-BY-SA-2.5 prose; code terms depend on original date
platform: Web APIs and studio tooling; not Roblox APIs
source_prose_words: 163
---

# MDN — Temporal.Instant.prototype.toJSON()

Related: [Topic index](INDEX.md) · [Scope and conversion guide](../READ%20ME.md) · [JSON.parse()](Web-JavaScript-Reference-Global_Objects-JSON-parse--c41aac6af9.md) · [JSON.stringify()](Web-JavaScript-Reference-Global_Objects-JSON-stringify--ccf30de23e.md) · [Temporal.Instant](Web-JavaScript-Reference-Global_Objects-Temporal-Instant--95a8ac49f3.md) · [Temporal.Instant.from()](Web-JavaScript-Reference-Global_Objects-Temporal-Instant-from--aec3d76eff.md) · [Temporal.Instant.prototype.toLocaleString()](Web-JavaScript-Reference-Global_Objects-Temporal-Instant-toLocale--540f8f8078.md) · [Temporal.Instant.prototype.toString()](Web-JavaScript-Reference-Global_Objects-Temporal-Instant-toString--eb0605c2a4.md)

> **Evidence:** licensed primary reference, automatically converted from a pinned source. Not a manual study or a tested SMASH implementation. Web-specific syntax must not be pasted into Luau.

## Attribution and scope

Original authors: **MDN contributors**. [Canonical page](https://developer.mozilla.org/en-US/docs/Web/JavaScript/Reference/Global_Objects/Temporal/Instant/toJSON) · [Pinned source](https://github.com/mdn/content/blob/c6a89971a820ca6b76479a7ffc1b32c09aae2415/files/en-us/web/javascript/reference/global_objects/temporal/instant/tojson/index.md) · [Contributor history](https://github.com/mdn/content/commits/c6a89971a820ca6b76479a7ffc1b32c09aae2415/files/en-us/web/javascript/reference/global_objects/temporal/instant/tojson/index.md).

Prose and this converted prose derivative: [CC BY-SA 2.5](https://creativecommons.org/licenses/by-sa/2.5/). Code examples have date-dependent CC0 or MIT terms; [complete upstream license](../Records/MDN-LICENSE.txt). Changes: local navigation, provenance metadata, template fallbacks and linked rather than copied media. Dynamic compatibility tables and executable samples are not bundled.

- page-type: `javascript-instance-method`
- browser-compat: `javascript.builtins.Temporal.Instant.toJSON`

## Reference text

The **`toJSON()`** method of [Temporal.Instant](Web-JavaScript-Reference-Global_Objects-Temporal-Instant--95a8ac49f3.md) instances returns a string representing this instant in the same [RFC 9557 format](Web-JavaScript-Reference-Global_Objects-Temporal-Instant--95a8ac49f3.md) as calling [toString()](Web-JavaScript-Reference-Global_Objects-Temporal-Instant-toString--eb0605c2a4.md). It is intended to be implicitly called by [JSON.stringify()](Web-JavaScript-Reference-Global_Objects-JSON-stringify--ccf30de23e.md).

## Syntax

```js-nolint
toJSON()
```

### Parameters

None.

### Return value

A string representing the given instant in the [RFC 9557 format](Web-JavaScript-Reference-Global_Objects-Temporal-Instant--95a8ac49f3.md), with as much subsecond precision as necessary to represent the duration accurately, and with the UTC time zone designator `Z`.

## Description

The `toJSON()` method is automatically called by [JSON.stringify()](Web-JavaScript-Reference-Global_Objects-JSON-stringify--ccf30de23e.md) when a `Temporal.Instant` object is stringified. This method is generally intended to, by default, usefully serialize `Temporal.Instant` objects during [JSON](https://developer.mozilla.org/en-US/docs/Glossary/JSON) serialization, which can then be deserialized using the [Temporal.Instant.from()](Web-JavaScript-Reference-Global_Objects-Temporal-Instant-from--aec3d76eff.md) function within the reviver of [JSON.parse()](Web-JavaScript-Reference-Global_Objects-JSON-parse--c41aac6af9.md).

## Examples

### Using toJSON()

```js
const instant = Temporal.Instant.fromEpochMilliseconds(1627821296000);
const instantStr = instant.toJSON(); // '2021-08-01T12:34:56Z'
const i2 = Temporal.Instant.from(instantStr);
```

### JSON serialization and parsing

This example shows how `Temporal.Instant` can be serialized as JSON without extra effort, and how to parse it back.

```js
const instant = Temporal.Instant.fromEpochMilliseconds(1627821296000);
const jsonStr = JSON.stringify({ time: instant }); // '{"time":"2021-08-01T12:34:56Z"}'
const obj = JSON.parse(jsonStr, (key, value) => {
  if (key === "time") {
    return Temporal.Instant.from(value);
  }
  return value;
});
```

## Specifications

[Specification links — open upstream](https://developer.mozilla.org/en-US/docs/Web/JavaScript/Reference/Global_Objects/Temporal/Instant/toJSON)

## Browser compatibility

[Browser compatibility table — open upstream](https://developer.mozilla.org/en-US/docs/Web/JavaScript/Reference/Global_Objects/Temporal/Instant/toJSON)

## See also

- [Temporal.Instant](Web-JavaScript-Reference-Global_Objects-Temporal-Instant--95a8ac49f3.md)
- [Temporal.Instant.from()](Web-JavaScript-Reference-Global_Objects-Temporal-Instant-from--aec3d76eff.md)
- [Temporal.Instant.prototype.toString()](Web-JavaScript-Reference-Global_Objects-Temporal-Instant-toString--eb0605c2a4.md)
- [Temporal.Instant.prototype.toLocaleString()](Web-JavaScript-Reference-Global_Objects-Temporal-Instant-toLocale--540f8f8078.md)
