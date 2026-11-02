---
title: MDN — Temporal.Instant
date: '2026-10-24'
tags:
- research
- studio-knowledge
- mdn
type: imported-reference
source_url: https://developer.mozilla.org/en-US/docs/Web/JavaScript/Reference/Global_Objects/Temporal/Instant
source_revision: c6a89971a820ca6b76479a7ffc1b32c09aae2415
source_sha256: 989b05ec8ee998257f4d6bed059c3ad40a56479dab53e02b70cbef58b9d18032
review_status: automatically-converted; not individually manually studied
implementation_status: examples not executed
license: CC-BY-SA-2.5 prose; code terms depend on original date
platform: Web APIs and studio tooling; not Roblox APIs
source_prose_words: 991
---

# MDN — Temporal.Instant

Related: [Topic index](INDEX.md) · [Scope and conversion guide](../READ%20ME.md) · [JavaScript data types and data structures](Web-JavaScript-Guide-Data_structures--9be14f31a3.md) · [BigInt](Web-JavaScript-Reference-Global_Objects-BigInt--a34180f713.md) · [Date](Web-JavaScript-Reference-Global_Objects-Date--efe0dc9010.md) · [Intl.DateTimeFormat](Web-JavaScript-Reference-Global_Objects-Intl-DateTimeFormat--5e159bf561.md) · [JSON.stringify()](Web-JavaScript-Reference-Global_Objects-JSON-stringify--ccf30de23e.md) · [Object.prototype.constructor](Web-JavaScript-Reference-Global_Objects-Object-constructor--1d621e169f.md)

> **Evidence:** licensed primary reference, automatically converted from a pinned source. Not a manual study or a tested SMASH implementation. Web-specific syntax must not be pasted into Luau.

## Attribution and scope

Original authors: **MDN contributors**. [Canonical page](https://developer.mozilla.org/en-US/docs/Web/JavaScript/Reference/Global_Objects/Temporal/Instant) · [Pinned source](https://github.com/mdn/content/blob/c6a89971a820ca6b76479a7ffc1b32c09aae2415/files/en-us/web/javascript/reference/global_objects/temporal/instant/index.md) · [Contributor history](https://github.com/mdn/content/commits/c6a89971a820ca6b76479a7ffc1b32c09aae2415/files/en-us/web/javascript/reference/global_objects/temporal/instant/index.md).

Prose and this converted prose derivative: [CC BY-SA 2.5](https://creativecommons.org/licenses/by-sa/2.5/). Code examples have date-dependent CC0 or MIT terms; [complete upstream license](../Records/MDN-LICENSE.txt). Changes: local navigation, provenance metadata, template fallbacks and linked rather than copied media. Dynamic compatibility tables and executable samples are not bundled.

- page-type: `javascript-class`
- browser-compat: `javascript.builtins.Temporal.Instant`

## Reference text

The **`Temporal.Instant`** object represents a unique point in time, with nanosecond precision. It is fundamentally represented as the number of nanoseconds since the Unix epoch (midnight at the beginning of January 1, 1970, UTC), without any time zone or calendar system.

## Description

`Temporal.Instant` is semantically the same as [Date](Web-JavaScript-Reference-Global_Objects-Date--efe0dc9010.md). They both encapsulate a single point in time, but `Temporal.Instant` is more precise because it stores nanoseconds rather than milliseconds. `Temporal.Instant` also avoids pitfalls of `Date` because it does not assume any calendar or time zone information—if you want to read any date or time information such as year or month, you need to convert it to a [Temporal.ZonedDateTime](Web-JavaScript-Reference-Global_Objects-Temporal-ZonedDateTime--d4f5d3050d.md) first, using [toZonedDateTimeISO()](https://developer.mozilla.org/en-US/docs/Web/JavaScript/Reference/Global_Objects/Temporal/Instant/toZonedDateTimeISO).

You can convert from `Date` to `Temporal.Instant` using the [Date.prototype.toTemporalInstant()](https://developer.mozilla.org/en-US/docs/Web/JavaScript/Reference/Global_Objects/Date/prototype/toTemporalInstant) method, which should be preferred over other methods such as [Temporal.Instant.fromEpochMilliseconds()](Web-JavaScript-Reference-Global_Objects-Temporal-Instant-fromEpoc--81afb18f4e.md) because the former involves less user code and may be more optimized. You can also convert from `Temporal.Instant` to `Date` using its epoch milliseconds, such as `new Date(instant.epochMilliseconds)`.

### RFC 9557 format

`Instant` objects can be serialized and parsed using the [RFC 9557](https://datatracker.ietf.org/doc/html/rfc9557) format, an extension to the [ISO 8601 / RFC 3339](https://datatracker.ietf.org/doc/html/rfc3339) format. The string has the following form (spaces are only for readability and should not be present in the actual string):

```plain
YYYY-MM-DD T HH:mm:ss.sssssssss Z/±HH:mm
```

- `YYYY`
  - : Either a four-digit number, or a six-digit number with a `+` or `-` sign.
- `MM`
  - : A two-digit number from `01` to `12`.
- `DD`
  - : A two-digit number from `01` to `31`. The `YYYY`, `MM`, and `DD` components can be separated by `-` or nothing.
- `T`
  - : The date-time separator, which can be `T`, `t`, or a space.
- `HH`
  - : A two-digit number from `00` to `23`.
- `mm` *[optional]*
  - : A two-digit number from `00` to `59`. Defaults to `00`.
- `ss.sssssssss` *[optional]*
  - : A two-digit number from `00` to `59`. May optionally be followed by a `.` or `,` and one to nine digits. Defaults to `00`. The `HH`, `mm`, and `ss` components can be separated by `:` or nothing. You can omit either just `ss` or both `ss` and `mm`, so the time can be one of three forms: `HH`, `HH:mm`, or `HH:mm:ss.sssssssss`.
- `Z/±HH:mm`
  - : Either the UTC designator `Z` or `z`, or an offset from UTC in the form `+` or `-` followed by the same format as the time component. Note that subminute precision (`:ss.sssssssss`) may be unsupported by other systems, and is accepted but never output. If an offset is provided, the time is interpreted in the specified offset.

As an input, you may optionally include the time zone identifier and calendar, in the same format as [`ZonedDateTime`](Web-JavaScript-Reference-Global_Objects-Temporal-ZonedDateTime--d4f5d3050d.md), but they will be ignored. Other annotations in the `[key=value]` format are also ignored, and they must not have the critical flag.

When serializing, you can configure the fractional second digits and offset.

## Constructor

- [Temporal.Instant()](https://developer.mozilla.org/en-US/docs/Web/JavaScript/Reference/Global_Objects/Temporal/Instant/Instant)
  - : Creates a new `Temporal.Instant` object by directly supplying the underlying data.

## Static methods

- [Temporal.Instant.compare()](https://developer.mozilla.org/en-US/docs/Web/JavaScript/Reference/Global_Objects/Temporal/Instant/compare)
  - : Returns a number (-1, 0, or 1) indicating whether the first instant comes before, is the same as, or comes after the second instant. Equivalent to comparing the [epochNanoseconds](https://developer.mozilla.org/en-US/docs/Web/JavaScript/Reference/Global_Objects/Temporal/Instant/epochNanoseconds) of the two instants.
- [Temporal.Instant.from()](Web-JavaScript-Reference-Global_Objects-Temporal-Instant-from--aec3d76eff.md)
  - : Creates a new `Temporal.Instant` object from another `Temporal.Instant` object, or an [RFC 9557](#rfc_9557_format) string.
- [Temporal.Instant.fromEpochMilliseconds()](Web-JavaScript-Reference-Global_Objects-Temporal-Instant-fromEpoc--81afb18f4e.md)
  - : Creates a new `Temporal.Instant` object from the number of milliseconds since the Unix epoch (midnight at the beginning of January 1, 1970, UTC).
- [Temporal.Instant.fromEpochNanoseconds()](https://developer.mozilla.org/en-US/docs/Web/JavaScript/Reference/Global_Objects/Temporal/Instant/fromEpochNanoseconds)
  - : Creates a new `Temporal.Instant` object from the number of nanoseconds since the Unix epoch (midnight at the beginning of January 1, 1970, UTC).

## Instance properties

These properties are defined on `Temporal.Instant.prototype` and shared by all `Temporal.Instant` instances.

- [Temporal.Instant.prototype.constructor](Web-JavaScript-Reference-Global_Objects-Object-constructor--1d621e169f.md)
  - : The constructor function that created the instance object. For `Temporal.Instant` instances, the initial value is the [Temporal.Instant()](https://developer.mozilla.org/en-US/docs/Web/JavaScript/Reference/Global_Objects/Temporal/Instant/Instant) constructor.
- [Temporal.Instant.prototype.epochMilliseconds](https://developer.mozilla.org/en-US/docs/Web/JavaScript/Reference/Global_Objects/Temporal/Instant/epochMilliseconds)
  - : Returns an integer representing the number of milliseconds elapsed since the Unix epoch (midnight at the beginning of January 1, 1970, UTC) to this instant. Equivalent to dividing `epochNanoseconds` by `1e6` and flooring it.
- [Temporal.Instant.prototype.epochNanoseconds](https://developer.mozilla.org/en-US/docs/Web/JavaScript/Reference/Global_Objects/Temporal/Instant/epochNanoseconds)
  - : Returns a [BigInt](Web-JavaScript-Reference-Global_Objects-BigInt--a34180f713.md) representing the number of nanoseconds since the Unix epoch (midnight at the beginning of January 1, 1970, UTC) to this instant.
- `Temporal.Instant.prototype[Symbol.toStringTag]`
  - : The initial value of the [`[Symbol.toStringTag]`](Web-JavaScript-Reference-Global_Objects-Symbol-toStringTag--37edc488fc.md) property is the string `"Temporal.Instant"`. This property is used in [Object.prototype.toString()](https://developer.mozilla.org/en-US/docs/Web/JavaScript/Reference/Global_Objects/Object/prototype/toString).

## Instance methods

- [Temporal.Instant.prototype.add()](Web-JavaScript-Reference-Global_Objects-Temporal-Instant-add--bb81a42eed.md)
  - : Returns a new `Temporal.Instant` object representing this instant moved forward by a given duration (in a form convertible by [Temporal.Duration.from()](Web-JavaScript-Reference-Global_Objects-Temporal-Duration-from--cf48c60738.md)).
- [Temporal.Instant.prototype.equals()](https://developer.mozilla.org/en-US/docs/Web/JavaScript/Reference/Global_Objects/Temporal/Instant/equals)
  - : Returns `true` if this instant is equivalent in value to another instant (in a form convertible by [Temporal.Instant.from()](Web-JavaScript-Reference-Global_Objects-Temporal-Instant-from--aec3d76eff.md)), and `false` otherwise. They are compared by their epoch nanoseconds. Equivalent to `Temporal.Instant.compare(this, other) === 0`.
- [Temporal.Instant.prototype.round()](Web-JavaScript-Reference-Global_Objects-Temporal-Instant-round--f5f3679dba.md)
  - : Returns a new `Temporal.Instant` object representing this instant rounded to the given unit.
- [Temporal.Instant.prototype.since()](Web-JavaScript-Reference-Global_Objects-Temporal-Instant-since--e6936fb0ff.md)
  - : Returns a new [Temporal.Duration](Web-JavaScript-Reference-Global_Objects-Temporal-Duration--95e3caaa8f.md) object representing the duration from another instant (in a form convertible by [Temporal.Instant.from()](Web-JavaScript-Reference-Global_Objects-Temporal-Instant-from--aec3d76eff.md)) to this instant. The duration is positive if the other instant is before this instant, and negative if after.
- [Temporal.Instant.prototype.subtract()](Web-JavaScript-Reference-Global_Objects-Temporal-Instant-subtract--78a89b0c82.md)
  - : Returns a new `Temporal.Instant` object representing this instant moved backward by a given duration (in a form convertible by [Temporal.Duration.from()](Web-JavaScript-Reference-Global_Objects-Temporal-Duration-from--cf48c60738.md)).
- [Temporal.Instant.prototype.toJSON()](Web-JavaScript-Reference-Global_Objects-Temporal-Instant-toJSON--8decb5550a.md)
  - : Returns a string representing this instant in the same [RFC 9557 format](#rfc_9557_format) as calling [toString()](Web-JavaScript-Reference-Global_Objects-Temporal-Instant-toString--eb0605c2a4.md). Intended to be implicitly called by [JSON.stringify()](Web-JavaScript-Reference-Global_Objects-JSON-stringify--ccf30de23e.md).
- [Temporal.Instant.prototype.toLocaleString()](Web-JavaScript-Reference-Global_Objects-Temporal-Instant-toLocale--540f8f8078.md)
  - : Returns a string with a language-sensitive representation of this instant. In implementations with [`Intl.DateTimeFormat` API](Web-JavaScript-Reference-Global_Objects-Intl-DateTimeFormat--5e159bf561.md) support, this method delegates to `Intl.DateTimeFormat`.
- [Temporal.Instant.prototype.toString()](Web-JavaScript-Reference-Global_Objects-Temporal-Instant-toString--eb0605c2a4.md)
  - : Returns a string representing this instant in the [RFC 9557 format](#rfc_9557_format) using the specified time zone.
- [Temporal.Instant.prototype.toZonedDateTimeISO()](https://developer.mozilla.org/en-US/docs/Web/JavaScript/Reference/Global_Objects/Temporal/Instant/toZonedDateTimeISO)
  - : Returns a new [Temporal.ZonedDateTime](Web-JavaScript-Reference-Global_Objects-Temporal-ZonedDateTime--d4f5d3050d.md) object representing this instant in the specified time zone using the ISO 8601 calendar system.
- [Temporal.Instant.prototype.until()](Web-JavaScript-Reference-Global_Objects-Temporal-Instant-until--5d65c5bcca.md)
  - : Returns a new [Temporal.Duration](Web-JavaScript-Reference-Global_Objects-Temporal-Duration--95e3caaa8f.md) object representing the duration from this instant to another instant (in a form convertible by [Temporal.Instant.from()](Web-JavaScript-Reference-Global_Objects-Temporal-Instant-from--aec3d76eff.md)). The duration is positive if the other instant is after this instant, and negative if before.
- [Temporal.Instant.prototype.valueOf()](Web-JavaScript-Reference-Global_Objects-Temporal-Instant-valueOf--d64de5d26a.md)
  - : Throws a [TypeError](Web-JavaScript-Reference-Global_Objects-TypeError--6d994e6ace.md), which prevents `Temporal.Instant` instances from being [implicitly converted to primitives](Web-JavaScript-Guide-Data_structures--9be14f31a3.md) when used in arithmetic or comparison operations.

## Specifications

[Specification links — open upstream](https://developer.mozilla.org/en-US/docs/Web/JavaScript/Reference/Global_Objects/Temporal/Instant)

## Browser compatibility

[Browser compatibility table — open upstream](https://developer.mozilla.org/en-US/docs/Web/JavaScript/Reference/Global_Objects/Temporal/Instant)

## See also

- [Temporal](Web-JavaScript-Reference-Global_Objects-Temporal--e81a5185fd.md)
- [Temporal.Duration](Web-JavaScript-Reference-Global_Objects-Temporal-Duration--95e3caaa8f.md)
- [Temporal.ZonedDateTime](Web-JavaScript-Reference-Global_Objects-Temporal-ZonedDateTime--d4f5d3050d.md)
