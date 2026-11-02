---
title: 'MDN — RangeError: invalid date'
date: '2026-10-24'
tags:
- research
- studio-knowledge
- mdn
type: imported-reference
source_url: https://developer.mozilla.org/en-US/docs/Web/JavaScript/Reference/Errors/Invalid_date
source_revision: c6a89971a820ca6b76479a7ffc1b32c09aae2415
source_sha256: 5512e5d95a11fdb00b7b45538f4ad9f231913b536af67fdb95efcefeee5be940
review_status: automatically-converted; not individually manually studied
implementation_status: examples not executed
license: CC-BY-SA-2.5 prose; code terms depend on original date
platform: Web APIs and studio tooling; not Roblox APIs
source_prose_words: 169
---

# MDN — RangeError: invalid date

Related: [Topic index](INDEX.md) · [Scope and conversion guide](../READ%20ME.md) · [Date](Web-JavaScript-Reference-Global_Objects-Date--efe0dc9010.md) · [Date.parse()](Web-JavaScript-Reference-Global_Objects-Date-parse--a8f300daf6.md) · [Date.prototype.toJSON()](Web-JavaScript-Reference-Global_Objects-Date-toJSON--0328000b61.md) · [JSON.stringify()](Web-JavaScript-Reference-Global_Objects-JSON-stringify--ccf30de23e.md) · [NaN](Web-JavaScript-Reference-Global_Objects-NaN--9a3e878600.md) · [RangeError](Web-JavaScript-Reference-Global_Objects-RangeError--e552f82174.md)

> **Evidence:** licensed primary reference, automatically converted from a pinned source. Not a manual study or a tested SMASH implementation. Web-specific syntax must not be pasted into Luau.

## Attribution and scope

Original authors: **MDN contributors**. [Canonical page](https://developer.mozilla.org/en-US/docs/Web/JavaScript/Reference/Errors/Invalid_date) · [Pinned source](https://github.com/mdn/content/blob/c6a89971a820ca6b76479a7ffc1b32c09aae2415/files/en-us/web/javascript/reference/errors/invalid_date/index.md) · [Contributor history](https://github.com/mdn/content/commits/c6a89971a820ca6b76479a7ffc1b32c09aae2415/files/en-us/web/javascript/reference/errors/invalid_date/index.md).

Prose and this converted prose derivative: [CC BY-SA 2.5](https://creativecommons.org/licenses/by-sa/2.5/). Code examples have date-dependent CC0 or MIT terms; [complete upstream license](../Records/MDN-LICENSE.txt). Changes: local navigation, provenance metadata, template fallbacks and linked rather than copied media. Dynamic compatibility tables and executable samples are not bundled.

- page-type: `javascript-error`

## Reference text

The JavaScript exception "invalid date" occurs when an invalid date is attempted to be converted to an ISO date string.

## Message

```plain
RangeError: Invalid time value (V8-based)
RangeError: invalid date (Firefox)
RangeError: Invalid Date (Safari)
```

## Error type

[RangeError](Web-JavaScript-Reference-Global_Objects-RangeError--e552f82174.md)

## What went wrong?

You are converting an [invalid date](Web-JavaScript-Reference-Global_Objects-Date--efe0dc9010.md) value to an ISO date string by calling the [toISOString()](https://developer.mozilla.org/en-US/docs/Web/JavaScript/Reference/Global_Objects/Date/toISOString) method.

An _invalid date_ is produced when you attempt to parse an invalid date string, or set the timestamp to an out-of-bounds value. Invalid dates usually cause all date methods to return [NaN](Web-JavaScript-Reference-Global_Objects-NaN--9a3e878600.md) or other special values. However, such dates do not have valid ISO string representations, so an error is thrown when you attempt to do so.

> [!NOTE]
> [toJSON()](Web-JavaScript-Reference-Global_Objects-Date-toJSON--0328000b61.md) does not throw this error. It checks whether the date is finite before formatting it, and returns `null` for an invalid date instead of calling `toISOString()`. [JSON.stringify()](Web-JavaScript-Reference-Global_Objects-JSON-stringify--ccf30de23e.md), which calls `toJSON()`, therefore serializes an invalid date as `null` rather than throwing.

## Examples

### Invalid cases

```js example-bad
const invalid = new Date("nothing");
invalid.toISOString(); // RangeError: invalid date
```

However, most other methods return special values:

```js example-bad
invalid.toString(); // "Invalid Date"
invalid.getDate(); // NaN
invalid.toJSON(); // null
JSON.stringify({ date: invalid }); // '{"date":null}'
```

For more details, see the [Date.parse()](Web-JavaScript-Reference-Global_Objects-Date-parse--a8f300daf6.md) documentation.

### Valid cases

```js example-good
new Date("05 October 2011 14:48 UTC").toISOString(); // "2011-10-05T14:48:00.000Z"
new Date(1317826080).toISOString(); // "2011-10-05T14:48:00.000Z"
```

## See also

- [Date](Web-JavaScript-Reference-Global_Objects-Date--efe0dc9010.md)
- [Date.prototype.parse()](https://developer.mozilla.org/en-US/docs/Web/JavaScript/Reference/Global_Objects/Date/prototype/parse)
- [Date.prototype.toISOString()](https://developer.mozilla.org/en-US/docs/Web/JavaScript/Reference/Global_Objects/Date/prototype/toISOString)
