---
title: MDN — Temporal.ZonedDateTime.prototype.getTimeZoneTransition()
date: '2026-10-24'
tags:
- research
- studio-knowledge
- mdn
type: imported-reference
source_url: https://developer.mozilla.org/en-US/docs/Web/JavaScript/Reference/Global_Objects/Temporal/ZonedDateTime/getTimeZoneTransition
source_revision: c6a89971a820ca6b76479a7ffc1b32c09aae2415
source_sha256: ed752c06a0d8fd804ff762f95bc2189b9425e82b107b5ef1b80af82f8207f39f
review_status: automatically-converted; not individually manually studied
implementation_status: examples not executed
license: CC-BY-SA-2.5 prose; code terms depend on original date
platform: Web APIs and studio tooling; not Roblox APIs
source_prose_words: 209
---

# MDN — Temporal.ZonedDateTime.prototype.getTimeZoneTransition()

Related: [Topic index](INDEX.md) · [Scope and conversion guide](../READ%20ME.md) · [Temporal.ZonedDateTime](Web-JavaScript-Reference-Global_Objects-Temporal-ZonedDateTime--d4f5d3050d.md) · [Temporal.ZonedDateTime.prototype.add()](Web-JavaScript-Reference-Global_Objects-Temporal-ZonedDateTime-ad--3ce9a7851d.md) · [Temporal.ZonedDateTime.prototype.subtract()](Web-JavaScript-Reference-Global_Objects-Temporal-ZonedDateTime-su--797fdbf66f.md) · [Temporal.ZonedDateTime.prototype.timeZoneId](Web-JavaScript-Reference-Global_Objects-Temporal-ZonedDateTime-ti--1e78ec5bb7.md) · [Temporal.ZonedDateTime.prototype.with()](Web-JavaScript-Reference-Global_Objects-Temporal-ZonedDateTime-wi--b116c9b5fc.md)

> **Evidence:** licensed primary reference, automatically converted from a pinned source. Not a manual study or a tested SMASH implementation. Web-specific syntax must not be pasted into Luau.

## Attribution and scope

Original authors: **MDN contributors**. [Canonical page](https://developer.mozilla.org/en-US/docs/Web/JavaScript/Reference/Global_Objects/Temporal/ZonedDateTime/getTimeZoneTransition) · [Pinned source](https://github.com/mdn/content/blob/c6a89971a820ca6b76479a7ffc1b32c09aae2415/files/en-us/web/javascript/reference/global_objects/temporal/zoneddatetime/gettimezonetransition/index.md) · [Contributor history](https://github.com/mdn/content/commits/c6a89971a820ca6b76479a7ffc1b32c09aae2415/files/en-us/web/javascript/reference/global_objects/temporal/zoneddatetime/gettimezonetransition/index.md).

Prose and this converted prose derivative: [CC BY-SA 2.5](https://creativecommons.org/licenses/by-sa/2.5/). Code examples have date-dependent CC0 or MIT terms; [complete upstream license](../Records/MDN-LICENSE.txt). Changes: local navigation, provenance metadata, template fallbacks and linked rather than copied media. Dynamic compatibility tables and executable samples are not bundled.

- page-type: `javascript-instance-method`
- browser-compat: `javascript.builtins.Temporal.ZonedDateTime.getTimeZoneTransition`

## Reference text

The **`getTimeZoneTransition()`** method of [Temporal.ZonedDateTime](Web-JavaScript-Reference-Global_Objects-Temporal-ZonedDateTime--d4f5d3050d.md) instances returns a [Temporal.ZonedDateTime](Web-JavaScript-Reference-Global_Objects-Temporal-ZonedDateTime--d4f5d3050d.md) object representing the closest instant after or before this instant at which the time zone's UTC offset changes (the returned instant is the first instant after the change), or `null` if there is no such transition. This is useful for finding out the offset rules of a time zone, such as its daylight saving time pattern.

Note that instants returned about the future may be unreliable, for example due to changes to the time zone definitions.

## Syntax

```js-nolint
getTimeZoneTransition(direction)
getTimeZoneTransition(options)
```

### Parameters

- `direction`
  - : A string representing the [`direction`](#direction_2) option. This is a convenience overload, so `getTimeZoneTransition(direction)` is equivalent to `getTimeZoneTransition({ direction })`, where `direction` is a string.
- `options`
  - : An object containing the following property:
    - `direction`
      - : Whether to search before or after the current instant. Must be one of `"next"` or `"previous"`.

### Return value

A [Temporal.ZonedDateTime](Web-JavaScript-Reference-Global_Objects-Temporal-ZonedDateTime--d4f5d3050d.md) object with instant `t`, such that:

- The time zone offset at `t` is different from the offset one nanosecond before `t`.
- `t < this.epochNanoseconds` if `direction` is `"previous"`, or `t > this.epochNanoseconds` if `direction` is `"next"`.
- For all instants between `this.epochNanoseconds` and `t`, exclusive, the offset is constant.

If there is no such transition, `null` is returned.

## Examples

### Finding the next time zone transition

```js
const dt = Temporal.ZonedDateTime.from("2024-01-01T00-05:00[America/New_York]");
const transition = dt.getTimeZoneTransition("next");
console.log(transition.toString()); // "2024-03-10T03:00:00-04:00[America/New_York]"

const transition2 = transition.getTimeZoneTransition("next");
console.log(transition2.toString()); // "2024-11-03T01:00:00-05:00[America/New_York]"

const transition3 = dt.getTimeZoneTransition("previous");
console.log(transition3.toString()); // "2023-11-05T01:00:00-05:00[America/New_York]"

const dt2 = Temporal.ZonedDateTime.from("2024-01-01T00Z[UTC]");
console.log(dt2.getTimeZoneTransition("next")); // null
```

## Specifications

[Specification links — open upstream](https://developer.mozilla.org/en-US/docs/Web/JavaScript/Reference/Global_Objects/Temporal/ZonedDateTime/getTimeZoneTransition)

## Browser compatibility

[Browser compatibility table — open upstream](https://developer.mozilla.org/en-US/docs/Web/JavaScript/Reference/Global_Objects/Temporal/ZonedDateTime/getTimeZoneTransition)

## See also

- [Temporal.ZonedDateTime](Web-JavaScript-Reference-Global_Objects-Temporal-ZonedDateTime--d4f5d3050d.md)
- [Temporal.ZonedDateTime.prototype.with()](Web-JavaScript-Reference-Global_Objects-Temporal-ZonedDateTime-wi--b116c9b5fc.md)
- [Temporal.ZonedDateTime.prototype.add()](Web-JavaScript-Reference-Global_Objects-Temporal-ZonedDateTime-ad--3ce9a7851d.md)
- [Temporal.ZonedDateTime.prototype.subtract()](Web-JavaScript-Reference-Global_Objects-Temporal-ZonedDateTime-su--797fdbf66f.md)
- [Temporal.ZonedDateTime.prototype.timeZoneId](Web-JavaScript-Reference-Global_Objects-Temporal-ZonedDateTime-ti--1e78ec5bb7.md)
- [Temporal.ZonedDateTime.prototype.offset](https://developer.mozilla.org/en-US/docs/Web/JavaScript/Reference/Global_Objects/Temporal/ZonedDateTime/offset)
