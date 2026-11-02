---
title: MDN — Temporal.Now
date: '2026-10-24'
tags:
- research
- studio-knowledge
- mdn
type: imported-reference
source_url: https://developer.mozilla.org/en-US/docs/Web/JavaScript/Reference/Global_Objects/Temporal/Now
source_revision: c6a89971a820ca6b76479a7ffc1b32c09aae2415
source_sha256: 691941c54d2690865ad27167d09adaf4162e641795cbeda2e128f0cc2eec83bc
review_status: automatically-converted; not individually manually studied
implementation_status: examples not executed
license: CC-BY-SA-2.5 prose; code terms depend on original date
platform: Web APIs and studio tooling; not Roblox APIs
source_prose_words: 493
---

# MDN — Temporal.Now

Related: [Topic index](INDEX.md) · [Scope and conversion guide](../READ%20ME.md) · [Fingerprinting](../glossary/Glossary-Fingerprinting--9231530397.md) · [Date.now()](Web-JavaScript-Reference-Global_Objects-Date-now--7a37fbe147.md) · [Math](Web-JavaScript-Reference-Global_Objects-Math--f536c744b9.md) · [Symbol.toStringTag](Web-JavaScript-Reference-Global_Objects-Symbol-toStringTag--37edc488fc.md) · [Temporal](Web-JavaScript-Reference-Global_Objects-Temporal--e81a5185fd.md) · [Temporal.Instant](Web-JavaScript-Reference-Global_Objects-Temporal-Instant--95a8ac49f3.md)

> **Evidence:** licensed primary reference, automatically converted from a pinned source. Not a manual study or a tested SMASH implementation. Web-specific syntax must not be pasted into Luau.

## Attribution and scope

Original authors: **MDN contributors**. [Canonical page](https://developer.mozilla.org/en-US/docs/Web/JavaScript/Reference/Global_Objects/Temporal/Now) · [Pinned source](https://github.com/mdn/content/blob/c6a89971a820ca6b76479a7ffc1b32c09aae2415/files/en-us/web/javascript/reference/global_objects/temporal/now/index.md) · [Contributor history](https://github.com/mdn/content/commits/c6a89971a820ca6b76479a7ffc1b32c09aae2415/files/en-us/web/javascript/reference/global_objects/temporal/now/index.md).

Prose and this converted prose derivative: [CC BY-SA 2.5](https://creativecommons.org/licenses/by-sa/2.5/). Code examples have date-dependent CC0 or MIT terms; [complete upstream license](../Records/MDN-LICENSE.txt). Changes: local navigation, provenance metadata, template fallbacks and linked rather than copied media. Dynamic compatibility tables and executable samples are not bundled.

- page-type: `javascript-namespace`
- browser-compat: `javascript.builtins.Temporal.Now`

## Reference text

The **`Temporal.Now`** namespace object contains static methods for getting the current time in various formats.

## Description

Unlike most global objects, `Temporal.Now` is not a constructor. You cannot use it with the [`new` operator](Web-JavaScript-Reference-Operators-new--d988be5629.md) or invoke the `Temporal.Now` object as a function. All properties and methods of `Temporal.Now` are static (just like the [Math](Web-JavaScript-Reference-Global_Objects-Math--f536c744b9.md) object).

Most fundamentally, the system time is returned by the operating system as a time since the Unix epoch. [Temporal.Now.instant()](https://developer.mozilla.org/en-US/docs/Web/JavaScript/Reference/Global_Objects/Temporal/Now/instant) returns this time as a [Temporal.Instant](Web-JavaScript-Reference-Global_Objects-Temporal-Instant--95a8ac49f3.md) object. Although this object can represent nanoseconds, the resolution of the current time depends on the system clock and browser settings.

An instant can be interpreted in a time zone (which is the system time zone [Temporal.Now.timeZoneId()](Web-JavaScript-Reference-Global_Objects-Temporal-Now-timeZoneId--5396bbce15.md) by default) in the same fashion as [Temporal.Instant.prototype.toZonedDateTimeISO()](https://developer.mozilla.org/en-US/docs/Web/JavaScript/Reference/Global_Objects/Temporal/Instant/toZonedDateTimeISO). To get a [Temporal.ZonedDateTime](Web-JavaScript-Reference-Global_Objects-Temporal-ZonedDateTime--d4f5d3050d.md) object, you can use [Temporal.Now.zonedDateTimeISO()](https://developer.mozilla.org/en-US/docs/Web/JavaScript/Reference/Global_Objects/Temporal/Now/zonedDateTimeISO). You can also get different parts of the date and time, using [Temporal.Now.plainDateISO()](https://developer.mozilla.org/en-US/docs/Web/JavaScript/Reference/Global_Objects/Temporal/Now/plainDateISO), [Temporal.Now.plainTimeISO()](Web-JavaScript-Reference-Global_Objects-Temporal-Now-plainTimeISO--e9307a25ad.md), and [Temporal.Now.plainDateTimeISO()](https://developer.mozilla.org/en-US/docs/Web/JavaScript/Reference/Global_Objects/Temporal/Now/plainDateTimeISO).

For example, if the computer is set to the time zone "America/New_York", `Temporal.Now.zonedDateTimeISO()` returns a zoned date-time like: `2021-08-01T10:40:12.345-04:00[America/New_York]`. In this case, `Temporal.Now.plainTimeISO()` would return the time part of this zoned date-time: `10:40:12.345`. However, if you call `Temporal.Now.plainTimeISO("UTC")`, it returns the time part of the zoned date-time in the UTC time zone: `14:40:12.345`. This is especially useful for cross-system communication where the other end may be expecting the time in a different time zone.

### Reduced time precision

To offer protection against timing attacks and [fingerprinting](../glossary/Glossary-Fingerprinting--9231530397.md), the precision of the current time returned by the `Temporal.Now` methods may be reduced depending on browser settings.

In Chrome, the rounding interval is 0.1 ms, or 0.005 ms in cross-origin-isolated contexts.

In Firefox, these methods obtain the current time in the same way as [Date.now()](Web-JavaScript-Reference-Global_Objects-Date-now--7a37fbe147.md). They inherit the precision of that clock reading without introducing additional inaccuracy. The timestamp is always an integer number of milliseconds, so its resolution is limited to 1 ms in all contexts. Accessing `epochNanoseconds` does not increase its precision.

## Static properties

- `Temporal.Now[Symbol.toStringTag]`
  - : The initial value of the [`[Symbol.toStringTag]`](Web-JavaScript-Reference-Global_Objects-Symbol-toStringTag--37edc488fc.md) property is the string `"Temporal.Now"`. This property is used in [Object.prototype.toString()](https://developer.mozilla.org/en-US/docs/Web/JavaScript/Reference/Global_Objects/Object/prototype/toString).

## Static methods

- [Temporal.Now.instant()](https://developer.mozilla.org/en-US/docs/Web/JavaScript/Reference/Global_Objects/Temporal/Now/instant)
  - : Returns the current time as a [Temporal.Instant](Web-JavaScript-Reference-Global_Objects-Temporal-Instant--95a8ac49f3.md) object.
- [Temporal.Now.plainDateISO()](https://developer.mozilla.org/en-US/docs/Web/JavaScript/Reference/Global_Objects/Temporal/Now/plainDateISO)
  - : Returns the current date as a [Temporal.PlainDate](Web-JavaScript-Reference-Global_Objects-Temporal-PlainDate--1f5897ab8a.md) object, in the ISO 8601 calendar and the specified time zone.
- [Temporal.Now.plainDateTimeISO()](https://developer.mozilla.org/en-US/docs/Web/JavaScript/Reference/Global_Objects/Temporal/Now/plainDateTimeISO)
  - : Returns the current date and time as a [Temporal.PlainDateTime](Web-JavaScript-Reference-Global_Objects-Temporal-PlainDateTime--6561d8d7ee.md) object, in the ISO 8601 calendar and the specified time zone.
- [Temporal.Now.plainTimeISO()](Web-JavaScript-Reference-Global_Objects-Temporal-Now-plainTimeISO--e9307a25ad.md)
  - : Returns the current time as a [Temporal.PlainTime](Web-JavaScript-Reference-Global_Objects-Temporal-PlainTime--0ec99845fd.md) object, in the specified time zone.
- [Temporal.Now.timeZoneId()](Web-JavaScript-Reference-Global_Objects-Temporal-Now-timeZoneId--5396bbce15.md)
  - : Returns a [time zone identifier](Web-JavaScript-Reference-Global_Objects-Temporal-ZonedDateTime--d4f5d3050d.md) representing the system's current time zone.
- [Temporal.Now.zonedDateTimeISO()](https://developer.mozilla.org/en-US/docs/Web/JavaScript/Reference/Global_Objects/Temporal/Now/zonedDateTimeISO)
  - : Returns the current date and time as a [Temporal.ZonedDateTime](Web-JavaScript-Reference-Global_Objects-Temporal-ZonedDateTime--d4f5d3050d.md) object, in the ISO 8601 calendar and the specified time zone.

## Specifications

[Specification links — open upstream](https://developer.mozilla.org/en-US/docs/Web/JavaScript/Reference/Global_Objects/Temporal/Now)

## Browser compatibility

[Browser compatibility table — open upstream](https://developer.mozilla.org/en-US/docs/Web/JavaScript/Reference/Global_Objects/Temporal/Now)

## See also

- [Temporal](Web-JavaScript-Reference-Global_Objects-Temporal--e81a5185fd.md)
- [Temporal.Instant](Web-JavaScript-Reference-Global_Objects-Temporal-Instant--95a8ac49f3.md)
- [Temporal.PlainDate](Web-JavaScript-Reference-Global_Objects-Temporal-PlainDate--1f5897ab8a.md)
- [Temporal.PlainDateTime](Web-JavaScript-Reference-Global_Objects-Temporal-PlainDateTime--6561d8d7ee.md)
- [Temporal.PlainTime](Web-JavaScript-Reference-Global_Objects-Temporal-PlainTime--0ec99845fd.md)
- [Temporal.ZonedDateTime](Web-JavaScript-Reference-Global_Objects-Temporal-ZonedDateTime--d4f5d3050d.md)
