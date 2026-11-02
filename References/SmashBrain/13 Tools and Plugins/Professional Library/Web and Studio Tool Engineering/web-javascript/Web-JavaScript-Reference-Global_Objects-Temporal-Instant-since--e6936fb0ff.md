---
title: MDN — Temporal.Instant.prototype.since()
date: '2026-10-24'
tags:
- research
- studio-knowledge
- mdn
type: imported-reference
source_url: https://developer.mozilla.org/en-US/docs/Web/JavaScript/Reference/Global_Objects/Temporal/Instant/since
source_revision: c6a89971a820ca6b76479a7ffc1b32c09aae2415
source_sha256: 0ced87d7cd995176cdb0c851c3dc015ef41e27313b24f59cc01290e061183c5e
review_status: automatically-converted; not individually manually studied
implementation_status: examples not executed
license: CC-BY-SA-2.5 prose; code terms depend on original date
platform: Web APIs and studio tooling; not Roblox APIs
source_prose_words: 265
---

# MDN — Temporal.Instant.prototype.since()

Related: [Topic index](INDEX.md) · [Scope and conversion guide](../READ%20ME.md) · [RangeError](Web-JavaScript-Reference-Global_Objects-RangeError--e552f82174.md) · [Temporal.Duration](Web-JavaScript-Reference-Global_Objects-Temporal-Duration--95e3caaa8f.md) · [Temporal.Duration.prototype.round()](Web-JavaScript-Reference-Global_Objects-Temporal-Duration-round--f442df937d.md) · [Temporal.Instant](Web-JavaScript-Reference-Global_Objects-Temporal-Instant--95a8ac49f3.md) · [Temporal.Instant.prototype.add()](Web-JavaScript-Reference-Global_Objects-Temporal-Instant-add--bb81a42eed.md) · [Temporal.Instant.from()](Web-JavaScript-Reference-Global_Objects-Temporal-Instant-from--aec3d76eff.md)

> **Evidence:** licensed primary reference, automatically converted from a pinned source. Not a manual study or a tested SMASH implementation. Web-specific syntax must not be pasted into Luau.

## Attribution and scope

Original authors: **MDN contributors**. [Canonical page](https://developer.mozilla.org/en-US/docs/Web/JavaScript/Reference/Global_Objects/Temporal/Instant/since) · [Pinned source](https://github.com/mdn/content/blob/c6a89971a820ca6b76479a7ffc1b32c09aae2415/files/en-us/web/javascript/reference/global_objects/temporal/instant/since/index.md) · [Contributor history](https://github.com/mdn/content/commits/c6a89971a820ca6b76479a7ffc1b32c09aae2415/files/en-us/web/javascript/reference/global_objects/temporal/instant/since/index.md).

Prose and this converted prose derivative: [CC BY-SA 2.5](https://creativecommons.org/licenses/by-sa/2.5/). Code examples have date-dependent CC0 or MIT terms; [complete upstream license](../Records/MDN-LICENSE.txt). Changes: local navigation, provenance metadata, template fallbacks and linked rather than copied media. Dynamic compatibility tables and executable samples are not bundled.

- page-type: `javascript-instance-method`
- browser-compat: `javascript.builtins.Temporal.Instant.since`

## Reference text

The **`since()`** method of [Temporal.Instant](Web-JavaScript-Reference-Global_Objects-Temporal-Instant--95a8ac49f3.md) instances returns a new [Temporal.Duration](Web-JavaScript-Reference-Global_Objects-Temporal-Duration--95e3caaa8f.md) object representing the duration from another instant (in a form convertible by [Temporal.Instant.from()](Web-JavaScript-Reference-Global_Objects-Temporal-Instant-from--aec3d76eff.md)) to this instant. The duration is positive if the other instant is before this instant, and negative if after.

This method does `this - other`. To do `other - this`, use the [until()](Web-JavaScript-Reference-Global_Objects-Temporal-Instant-until--5d65c5bcca.md) method.

## Syntax

```js-nolint
since(other)
since(other, options)
```

### Parameters

- `other`
  - : A string or a [Temporal.Instant](Web-JavaScript-Reference-Global_Objects-Temporal-Instant--95a8ac49f3.md) instance representing an instant to subtract from this instant. It is converted to a `Temporal.Instant` object using the same algorithm as [Temporal.Instant.from()](Web-JavaScript-Reference-Global_Objects-Temporal-Instant-from--aec3d76eff.md).
- `options` *[optional]*
  - : An object containing the options for [Temporal.Duration.prototype.round()](Web-JavaScript-Reference-Global_Objects-Temporal-Duration-round--f442df937d.md), which includes `largestUnit`, `roundingIncrement`, `roundingMode`, and `smallestUnit`. `largestUnit` and `smallestUnit` only accept the units: `"hours"`, `"minutes"`, `"seconds"`, `"milliseconds"`, `"microseconds"`, `"nanoseconds"`, or their singular forms. For `largestUnit`, the default value `"auto"` means `"seconds"` or `smallestUnit`, whichever is greater. For `smallestUnit`, the default value is `"nanoseconds"`.

### Return value

A new [Temporal.Duration](Web-JavaScript-Reference-Global_Objects-Temporal-Duration--95e3caaa8f.md) object representing the duration _since_ `other` to this instant. The duration is positive if `other` is before this instant, and negative if after.

### Exceptions

- [RangeError](Web-JavaScript-Reference-Global_Objects-RangeError--e552f82174.md)
  - : Thrown if any of the options is invalid.

## Examples

### Using since()

```js
const lastUpdated = Temporal.Instant.fromEpochMilliseconds(1735235418000);
const now = Temporal.Now.instant();
const duration = now.since(lastUpdated, { smallestUnit: "minute" });
console.log(`Last updated ${duration.toLocaleString("en-US")} ago`);
```

### Balancing the resulting duration

Because an instant does not carry calendar information, the resulting duration avoids [calendar durations](Web-JavaScript-Reference-Global_Objects-Temporal-Duration--95e3caaa8f.md), which are ambiguous without a calendar and time reference. Therefore, the result is [unbalanced](Web-JavaScript-Reference-Global_Objects-Temporal-Duration--95e3caaa8f.md) because `hours` may be greater than `24`. To balance the duration, [round](Web-JavaScript-Reference-Global_Objects-Temporal-Duration-round--f442df937d.md) the resulting duration again with the desired `largestUnit`, passing a `relativeTo` that carries the calendar information.

```js
const lastUpdated = Temporal.Instant.fromEpochMilliseconds(1735235418000);
const now = Temporal.Now.instant();
const duration = now.since(lastUpdated, { smallestUnit: "minutes" });
const roundedDuration = duration.round({
  largestUnit: "years",
  // Use the ISO calendar; you can convert to another calendar using
  // withCalendar()
  relativeTo: now.toZonedDateTimeISO("UTC"),
});
console.log(`Last updated ${roundedDuration.toLocaleString("en-US")} ago`);
```

## Specifications

[Specification links — open upstream](https://developer.mozilla.org/en-US/docs/Web/JavaScript/Reference/Global_Objects/Temporal/Instant/since)

## Browser compatibility

[Browser compatibility table — open upstream](https://developer.mozilla.org/en-US/docs/Web/JavaScript/Reference/Global_Objects/Temporal/Instant/since)

## See also

- [Temporal.Instant](Web-JavaScript-Reference-Global_Objects-Temporal-Instant--95a8ac49f3.md)
- [Temporal.Duration](Web-JavaScript-Reference-Global_Objects-Temporal-Duration--95e3caaa8f.md)
- [Temporal.Instant.prototype.add()](Web-JavaScript-Reference-Global_Objects-Temporal-Instant-add--bb81a42eed.md)
- [Temporal.Instant.prototype.subtract()](Web-JavaScript-Reference-Global_Objects-Temporal-Instant-subtract--78a89b0c82.md)
- [Temporal.Instant.prototype.until()](Web-JavaScript-Reference-Global_Objects-Temporal-Instant-until--5d65c5bcca.md)
