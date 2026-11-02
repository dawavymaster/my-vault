---
title: MDN — Date.prototype.toTimeString()
date: '2026-10-24'
tags:
- research
- studio-knowledge
- mdn
type: imported-reference
source_url: https://developer.mozilla.org/en-US/docs/Web/JavaScript/Reference/Global_Objects/Date/toTimeString
source_revision: c6a89971a820ca6b76479a7ffc1b32c09aae2415
source_sha256: bea23fda9605d3bddb514c5ff6f07890687795613c61a371b1da112c4addc690
review_status: automatically-converted; not individually manually studied
implementation_status: examples not executed
license: CC-BY-SA-2.5 prose; code terms depend on original date
platform: Web APIs and studio tooling; not Roblox APIs
source_prose_words: 226
---

# MDN — Date.prototype.toTimeString()

Related: [Topic index](INDEX.md) · [Scope and conversion guide](../READ%20ME.md) · [Date](Web-JavaScript-Reference-Global_Objects-Date--efe0dc9010.md) · [Date.prototype.toDateString()](Web-JavaScript-Reference-Global_Objects-Date-toDateString--0fd121f978.md) · [Date.prototype.toLocaleTimeString()](Web-JavaScript-Reference-Global_Objects-Date-toLocaleTimeString--d16248562a.md) · [Date.prototype.toString()](Web-JavaScript-Reference-Global_Objects-Date-toString--535437f7d6.md) · [Date.prototype.toUTCString()](Web-JavaScript-Reference-Global_Objects-Date-toUTCString--60a4eb6e3d.md)

> **Evidence:** licensed primary reference, automatically converted from a pinned source. Not a manual study or a tested SMASH implementation. Web-specific syntax must not be pasted into Luau.

## Attribution and scope

Original authors: **MDN contributors**. [Canonical page](https://developer.mozilla.org/en-US/docs/Web/JavaScript/Reference/Global_Objects/Date/toTimeString) · [Pinned source](https://github.com/mdn/content/blob/c6a89971a820ca6b76479a7ffc1b32c09aae2415/files/en-us/web/javascript/reference/global_objects/date/totimestring/index.md) · [Contributor history](https://github.com/mdn/content/commits/c6a89971a820ca6b76479a7ffc1b32c09aae2415/files/en-us/web/javascript/reference/global_objects/date/totimestring/index.md).

Prose and this converted prose derivative: [CC BY-SA 2.5](https://creativecommons.org/licenses/by-sa/2.5/). Code examples have date-dependent CC0 or MIT terms; [complete upstream license](../Records/MDN-LICENSE.txt). Changes: local navigation, provenance metadata, template fallbacks and linked rather than copied media. Dynamic compatibility tables and executable samples are not bundled.

- page-type: `javascript-instance-method`
- browser-compat: `javascript.builtins.Date.toTimeString`

## Reference text

The **`toTimeString()`** method of [Date](Web-JavaScript-Reference-Global_Objects-Date--efe0dc9010.md) instances returns a string representing the time portion of this date interpreted in the local timezone.

[MDN InteractiveExample — JavaScript Demo: Date.prototype.toTimeString()](https://developer.mozilla.org/en-US/docs/Web/JavaScript/Reference/Global_Objects/Date/toTimeString)

```js interactive-example
const event = new Date("August 19, 1975 23:15:30");

console.log(event.toTimeString());
// Expected output: "23:15:30 GMT+0200 (CEST)"
// Note: your timezone may vary
```

## Syntax

```js-nolint
toTimeString()
```

### Parameters

None.

### Return value

A string representing the time portion of the given date (see description for the format). Returns `"Invalid Date"` if the date is [invalid](Web-JavaScript-Reference-Global_Objects-Date--efe0dc9010.md).

## Description

[Date](Web-JavaScript-Reference-Global_Objects-Date--efe0dc9010.md) instances refer to a specific point in time. `toTimeString()` interprets the date in the local timezone and formats the _time_ part in English. It always uses the format of `HH:mm:ss GMT±xxxx (TZ)`, where:

| Format String | Description                                                                                            |
| ------------- | ------------------------------------------------------------------------------------------------------ |
| `HH`          | Hour, as two digits with leading zero if required                                                      |
| `mm`          | Minute, as two digits with leading zero if required                                                    |
| `ss`          | Seconds, as two digits with leading zero if required                                                   |
| `±xxxx`       | The local timezone's offset — two digits for hours and two digits for minutes (e.g., `-0500`, `+0800`) |
| `TZ`          | The timezone's name (e.g., `PDT`, `PST`)                                                               |

For example: "04:42:04 GMT+0000 (Coordinated Universal Time)".

- If you only want to get the _date_ part, use [toDateString()](Web-JavaScript-Reference-Global_Objects-Date-toDateString--0fd121f978.md).
- If you want to get both the date and time, use [toString()](Web-JavaScript-Reference-Global_Objects-Date-toString--535437f7d6.md).
- If you want to make the date interpreted as UTC instead of local timezone, use [toUTCString()](Web-JavaScript-Reference-Global_Objects-Date-toUTCString--60a4eb6e3d.md).
- If you want to format the date in a more user-friendly format (e.g., localization), use [toLocaleTimeString()](Web-JavaScript-Reference-Global_Objects-Date-toLocaleTimeString--d16248562a.md).

## Examples

### Using toTimeString()

```js
const d = new Date(0);

console.log(d.toString()); // "Thu Jan 01 1970 00:00:00 GMT+0000 (Coordinated Universal Time)"
console.log(d.toTimeString()); // "00:00:00 GMT+0000 (Coordinated Universal Time)"
```

## Specifications

[Specification links — open upstream](https://developer.mozilla.org/en-US/docs/Web/JavaScript/Reference/Global_Objects/Date/toTimeString)

## Browser compatibility

[Browser compatibility table — open upstream](https://developer.mozilla.org/en-US/docs/Web/JavaScript/Reference/Global_Objects/Date/toTimeString)

## See also

- [Date.prototype.toLocaleTimeString()](https://developer.mozilla.org/en-US/docs/Web/JavaScript/Reference/Global_Objects/Date/prototype/toLocaleTimeString)
- [Date.prototype.toDateString()](https://developer.mozilla.org/en-US/docs/Web/JavaScript/Reference/Global_Objects/Date/prototype/toDateString)
- [Date.prototype.toString()](https://developer.mozilla.org/en-US/docs/Web/JavaScript/Reference/Global_Objects/Date/prototype/toString)
