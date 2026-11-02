---
title: MDN — Temporal.PlainTime.prototype.with()
date: '2026-10-24'
tags:
- research
- studio-knowledge
- mdn
type: imported-reference
source_url: https://developer.mozilla.org/en-US/docs/Web/JavaScript/Reference/Global_Objects/Temporal/PlainTime/with
source_revision: c6a89971a820ca6b76479a7ffc1b32c09aae2415
source_sha256: 03f2f3274885d2d2f8ee6f0283354f17ba5382c3eb3a8f30e950147ba601a209
review_status: automatically-converted; not individually manually studied
implementation_status: examples not executed
license: CC-BY-SA-2.5 prose; code terms depend on original date
platform: Web APIs and studio tooling; not Roblox APIs
source_prose_words: 223
---

# MDN — Temporal.PlainTime.prototype.with()

Related: [Topic index](INDEX.md) · [Scope and conversion guide](../READ%20ME.md) · [RangeError](Web-JavaScript-Reference-Global_Objects-RangeError--e552f82174.md) · [Temporal.PlainTime](Web-JavaScript-Reference-Global_Objects-Temporal-PlainTime--0ec99845fd.md) · [Temporal.PlainTime.prototype.add()](Web-JavaScript-Reference-Global_Objects-Temporal-PlainTime-add--3306f81272.md) · [Temporal.PlainTime.from()](Web-JavaScript-Reference-Global_Objects-Temporal-PlainTime-from--792bbb77d4.md) · [TypeError](Web-JavaScript-Reference-Global_Objects-TypeError--6d994e6ace.md)

> **Evidence:** licensed primary reference, automatically converted from a pinned source. Not a manual study or a tested SMASH implementation. Web-specific syntax must not be pasted into Luau.

## Attribution and scope

Original authors: **MDN contributors**. [Canonical page](https://developer.mozilla.org/en-US/docs/Web/JavaScript/Reference/Global_Objects/Temporal/PlainTime/with) · [Pinned source](https://github.com/mdn/content/blob/c6a89971a820ca6b76479a7ffc1b32c09aae2415/files/en-us/web/javascript/reference/global_objects/temporal/plaintime/with/index.md) · [Contributor history](https://github.com/mdn/content/commits/c6a89971a820ca6b76479a7ffc1b32c09aae2415/files/en-us/web/javascript/reference/global_objects/temporal/plaintime/with/index.md).

Prose and this converted prose derivative: [CC BY-SA 2.5](https://creativecommons.org/licenses/by-sa/2.5/). Code examples have date-dependent CC0 or MIT terms; [complete upstream license](../Records/MDN-LICENSE.txt). Changes: local navigation, provenance metadata, template fallbacks and linked rather than copied media. Dynamic compatibility tables and executable samples are not bundled.

- page-type: `javascript-instance-method`
- browser-compat: `javascript.builtins.Temporal.PlainTime.with`

## Reference text

The **`with()`** method of [Temporal.PlainTime](Web-JavaScript-Reference-Global_Objects-Temporal-PlainTime--0ec99845fd.md) instances returns a new `Temporal.PlainTime` object representing this time with some fields replaced by new values. Because all `Temporal` objects are designed to be immutable, this method essentially functions as the setter for the time's fields.

## Syntax

```js-nolint
with(info)
with(info, options)
```

### Parameters

- `info`
  - : An object containing at least one of the properties recognized by [Temporal.PlainTime.from()](Web-JavaScript-Reference-Global_Objects-Temporal-PlainTime-from--792bbb77d4.md): `hour`, `microsecond`, `millisecond`, `minute`, `nanosecond`, `second`. Unspecified properties use the values from the original time.
- `options` *[optional]*
  - : An object containing the following property:
    - `overflow` *[optional]*
      - : A string specifying the behavior when a time component is out of range. Possible values are:
        - `"constrain"` (default)
          - : The time component is clamped to the valid range.
        - `"reject"`
          - : A [RangeError](Web-JavaScript-Reference-Global_Objects-RangeError--e552f82174.md) is thrown if the time component is out of range.

### Return value

A new `Temporal.PlainTime` object, where the fields specified in `info` that are not `undefined` are replaced by the corresponding values, and the rest of the fields are copied from the original time.

### Exceptions

- [TypeError](Web-JavaScript-Reference-Global_Objects-TypeError--6d994e6ace.md)
  - : Thrown in one of the following cases:
    - `info` is not an object with at least one recognized property or a string.
    - `options` is not an object or `undefined`.
- [RangeError](Web-JavaScript-Reference-Global_Objects-RangeError--e552f82174.md)
  - : Thrown if the provided numerical properties are out of range, and `options.overflow` is set to `"reject"`.

## Examples

### Using with()

```js
const time = Temporal.PlainTime.from("12:34:56.123456789");
const newTime = time.with({ hour: 23 });
console.log(newTime.toString()); // '23:34:56.123456789'
```

For more examples, see the documentation for the individual properties that can be set using `with()`.

## Specifications

[Specification links — open upstream](https://developer.mozilla.org/en-US/docs/Web/JavaScript/Reference/Global_Objects/Temporal/PlainTime/with)

## Browser compatibility

[Browser compatibility table — open upstream](https://developer.mozilla.org/en-US/docs/Web/JavaScript/Reference/Global_Objects/Temporal/PlainTime/with)

## See also

- [Temporal.PlainTime](Web-JavaScript-Reference-Global_Objects-Temporal-PlainTime--0ec99845fd.md)
- [Temporal.PlainTime.from()](Web-JavaScript-Reference-Global_Objects-Temporal-PlainTime-from--792bbb77d4.md)
- [Temporal.PlainTime.prototype.add()](Web-JavaScript-Reference-Global_Objects-Temporal-PlainTime-add--3306f81272.md)
- [Temporal.PlainTime.prototype.subtract()](https://developer.mozilla.org/en-US/docs/Web/JavaScript/Reference/Global_Objects/Temporal/PlainTime/subtract)
