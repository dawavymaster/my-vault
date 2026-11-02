---
title: MDN — Temporal.Duration.prototype.toString()
date: '2026-10-24'
tags:
- research
- studio-knowledge
- mdn
type: imported-reference
source_url: https://developer.mozilla.org/en-US/docs/Web/JavaScript/Reference/Global_Objects/Temporal/Duration/toString
source_revision: c6a89971a820ca6b76479a7ffc1b32c09aae2415
source_sha256: 70bd2249204e93e16cba64df5d9fa09a03c6a5e692673584faef6a6925201e7f
review_status: automatically-converted; not individually manually studied
implementation_status: examples not executed
license: CC-BY-SA-2.5 prose; code terms depend on original date
platform: Web APIs and studio tooling; not Roblox APIs
source_prose_words: 222
---

# MDN — Temporal.Duration.prototype.toString()

Related: [Topic index](INDEX.md) · [Scope and conversion guide](../READ%20ME.md) · [Intl.NumberFormat() constructor](Web-JavaScript-Reference-Global_Objects-Intl-NumberFormat-NumberF--505bd90db0.md) · [RangeError](Web-JavaScript-Reference-Global_Objects-RangeError--e552f82174.md) · [Temporal.Duration](Web-JavaScript-Reference-Global_Objects-Temporal-Duration--95e3caaa8f.md) · [Temporal.Duration.prototype.toJSON()](Web-JavaScript-Reference-Global_Objects-Temporal-Duration-toJSON--0720a63cf9.md) · [Temporal.Duration.prototype.toLocaleString()](Web-JavaScript-Reference-Global_Objects-Temporal-Duration-toLocal--5ad0fc5cd5.md)

> **Evidence:** licensed primary reference, automatically converted from a pinned source. Not a manual study or a tested SMASH implementation. Web-specific syntax must not be pasted into Luau.

## Attribution and scope

Original authors: **MDN contributors**. [Canonical page](https://developer.mozilla.org/en-US/docs/Web/JavaScript/Reference/Global_Objects/Temporal/Duration/toString) · [Pinned source](https://github.com/mdn/content/blob/c6a89971a820ca6b76479a7ffc1b32c09aae2415/files/en-us/web/javascript/reference/global_objects/temporal/duration/tostring/index.md) · [Contributor history](https://github.com/mdn/content/commits/c6a89971a820ca6b76479a7ffc1b32c09aae2415/files/en-us/web/javascript/reference/global_objects/temporal/duration/tostring/index.md).

Prose and this converted prose derivative: [CC BY-SA 2.5](https://creativecommons.org/licenses/by-sa/2.5/). Code examples have date-dependent CC0 or MIT terms; [complete upstream license](../Records/MDN-LICENSE.txt). Changes: local navigation, provenance metadata, template fallbacks and linked rather than copied media. Dynamic compatibility tables and executable samples are not bundled.

- page-type: `javascript-instance-method`
- browser-compat: `javascript.builtins.Temporal.Duration.toString`

## Reference text

The **`toString()`** method of [Temporal.Duration](Web-JavaScript-Reference-Global_Objects-Temporal-Duration--95e3caaa8f.md) instances returns a string representing this duration in the [ISO 8601 format](Web-JavaScript-Reference-Global_Objects-Temporal-Duration--95e3caaa8f.md).

## Syntax

```js-nolint
toString()
toString(options)
```

### Parameters

- `options` *[optional]*
  - : An object containing some or all of the following properties (in the order they are retrieved and validated):
    - `fractionalSecondDigits` *[optional]*
      - : Either an integer from 0 to 9, or the string `"auto"`. The default is `"auto"`. If `"auto"`, then trailing zeros are removed from the fractional seconds. Otherwise, the fractional part of the second component contains this many digits, padded with zeros or rounded as necessary.
    - `roundingMode` *[optional]*
      - : A string specifying how to round off fractional second digits beyond `fractionalSecondDigits`. See [`Intl.NumberFormat()`](Web-JavaScript-Reference-Global_Objects-Intl-NumberFormat-NumberF--505bd90db0.md). Defaults to `"trunc"`.
    - `smallestUnit` *[optional]*
      - : A string specifying the smallest unit to include in the output. Possible values are `"second"`, `"millisecond"`, `"microsecond"`, and `"nanosecond"`, or their plural forms, which are equivalent to `fractionalSecondDigits` values of `0`, `3`, `6`, `9`, respectively. If specified, then `fractionalSecondDigits` is ignored.

### Return value

A string representing the given duration in the [ISO 8601 format](Web-JavaScript-Reference-Global_Objects-Temporal-Duration--95e3caaa8f.md), with subsecond components formatted according to the options. The zero duration is represented as `"PT0S"`.

### Exceptions

- [RangeError](Web-JavaScript-Reference-Global_Objects-RangeError--e552f82174.md)
  - : Thrown if any of the options is invalid.

## Examples

### Using toString()

```js
const duration = Temporal.Duration.from({ hours: 1, minutes: 30, seconds: 15 });
console.log(duration.toString()); // 'PT1H30M15S'

// Stringification implicitly calls toString()
console.log(`${duration}`); // 'PT1H30M15S'
```

### Using options

```js
const worldRecord = Temporal.Duration.from({ seconds: 9, milliseconds: 580 });
console.log(worldRecord.toString()); // 'PT9.58S'
console.log(worldRecord.toString({ fractionalSecondDigits: 1 })); // 'PT9.5S'
console.log(worldRecord.toString({ fractionalSecondDigits: 0 })); // 'PT9S'
console.log(worldRecord.toString({ smallestUnit: "millisecond" })); // 'PT9.580S'
console.log(
  worldRecord.toString({
    fractionalSecondDigits: 1,
    roundingMode: "halfExpand",
  }),
); // 'PT9.6S'
```

## Specifications

[Specification links — open upstream](https://developer.mozilla.org/en-US/docs/Web/JavaScript/Reference/Global_Objects/Temporal/Duration/toString)

## Browser compatibility

[Browser compatibility table — open upstream](https://developer.mozilla.org/en-US/docs/Web/JavaScript/Reference/Global_Objects/Temporal/Duration/toString)

## See also

- [Temporal.Duration](Web-JavaScript-Reference-Global_Objects-Temporal-Duration--95e3caaa8f.md)
- [Temporal.Duration.prototype.toJSON()](Web-JavaScript-Reference-Global_Objects-Temporal-Duration-toJSON--0720a63cf9.md)
- [Temporal.Duration.prototype.toLocaleString()](Web-JavaScript-Reference-Global_Objects-Temporal-Duration-toLocal--5ad0fc5cd5.md)
