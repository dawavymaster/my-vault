---
title: MDN — Temporal.PlainTime.prototype.add()
date: '2026-10-24'
tags:
- research
- studio-knowledge
- mdn
type: imported-reference
source_url: https://developer.mozilla.org/en-US/docs/Web/JavaScript/Reference/Global_Objects/Temporal/PlainTime/add
source_revision: c6a89971a820ca6b76479a7ffc1b32c09aae2415
source_sha256: 0e76ecc4730fa8ffae5bd8c0814f803609eddc9aaff17800f77092d085559df9
review_status: automatically-converted; not individually manually studied
implementation_status: examples not executed
license: CC-BY-SA-2.5 prose; code terms depend on original date
platform: Web APIs and studio tooling; not Roblox APIs
source_prose_words: 153
---

# MDN — Temporal.PlainTime.prototype.add()

Related: [Topic index](INDEX.md) · [Scope and conversion guide](../READ%20ME.md) · [Temporal.Duration](Web-JavaScript-Reference-Global_Objects-Temporal-Duration--95e3caaa8f.md) · [Temporal.Duration.from()](Web-JavaScript-Reference-Global_Objects-Temporal-Duration-from--cf48c60738.md) · [Temporal.PlainTime](Web-JavaScript-Reference-Global_Objects-Temporal-PlainTime--0ec99845fd.md)

> **Evidence:** licensed primary reference, automatically converted from a pinned source. Not a manual study or a tested SMASH implementation. Web-specific syntax must not be pasted into Luau.

## Attribution and scope

Original authors: **MDN contributors**. [Canonical page](https://developer.mozilla.org/en-US/docs/Web/JavaScript/Reference/Global_Objects/Temporal/PlainTime/add) · [Pinned source](https://github.com/mdn/content/blob/c6a89971a820ca6b76479a7ffc1b32c09aae2415/files/en-us/web/javascript/reference/global_objects/temporal/plaintime/add/index.md) · [Contributor history](https://github.com/mdn/content/commits/c6a89971a820ca6b76479a7ffc1b32c09aae2415/files/en-us/web/javascript/reference/global_objects/temporal/plaintime/add/index.md).

Prose and this converted prose derivative: [CC BY-SA 2.5](https://creativecommons.org/licenses/by-sa/2.5/). Code examples have date-dependent CC0 or MIT terms; [complete upstream license](../Records/MDN-LICENSE.txt). Changes: local navigation, provenance metadata, template fallbacks and linked rather than copied media. Dynamic compatibility tables and executable samples are not bundled.

- page-type: `javascript-instance-method`
- browser-compat: `javascript.builtins.Temporal.PlainTime.add`

## Reference text

The **`add()`** method of [Temporal.PlainTime](Web-JavaScript-Reference-Global_Objects-Temporal-PlainTime--0ec99845fd.md) instances returns a new `Temporal.PlainTime` object representing this time moved forward by a given duration (in a form convertible by [Temporal.Duration.from()](Web-JavaScript-Reference-Global_Objects-Temporal-Duration-from--cf48c60738.md)), wrapping around the clock if necessary.

## Syntax

```js-nolint
add(duration)
```

### Parameters

- `duration`
  - : A string, an object, or a [Temporal.Duration](Web-JavaScript-Reference-Global_Objects-Temporal-Duration--95e3caaa8f.md) instance representing a duration to add to this time. It is converted to a `Temporal.Duration` object using the same algorithm as [Temporal.Duration.from()](Web-JavaScript-Reference-Global_Objects-Temporal-Duration-from--cf48c60738.md).

### Return value

A new `Temporal.PlainTime` object representing the time specified by the original `PlainTime`, plus the duration. Any units above `hours` are ignored, and if the time goes past midnight, it wraps around to the next day.

Adding a duration is equivalent to [subtracting](https://developer.mozilla.org/en-US/docs/Web/JavaScript/Reference/Global_Objects/Temporal/PlainTime/subtract) its [negation](https://developer.mozilla.org/en-US/docs/Web/JavaScript/Reference/Global_Objects/Temporal/Duration/negated).

## Examples

### Adding a duration

```js
const start = Temporal.PlainTime.from("12:34:56");
const end = start.add({ hours: 1, minutes: 30 });
console.log(end.toString()); // 14:04:56

const end2 = start.add({ hours: -1, minutes: -30 });
console.log(end2.toString()); // 11:04:56

const distance = Temporal.PlainTime.from("00:00:00").until("01:23:45"); // 1h 23m 45s
const end3 = start.add(distance);
console.log(end3.toString()); // 13:58:41
```

### Time wrapping

If the time goes past midnight, it wraps around to the next day:

```js
const start = Temporal.PlainTime.from("12:34:56");
const end = start.add({ hours: 12 });
console.log(end.toString()); // 00:34:56
```

## Specifications

[Specification links — open upstream](https://developer.mozilla.org/en-US/docs/Web/JavaScript/Reference/Global_Objects/Temporal/PlainTime/add)

## Browser compatibility

[Browser compatibility table — open upstream](https://developer.mozilla.org/en-US/docs/Web/JavaScript/Reference/Global_Objects/Temporal/PlainTime/add)

## See also

- [Temporal.PlainTime](Web-JavaScript-Reference-Global_Objects-Temporal-PlainTime--0ec99845fd.md)
- [Temporal.Duration](Web-JavaScript-Reference-Global_Objects-Temporal-Duration--95e3caaa8f.md)
- [Temporal.PlainTime.prototype.subtract()](https://developer.mozilla.org/en-US/docs/Web/JavaScript/Reference/Global_Objects/Temporal/PlainTime/subtract)
