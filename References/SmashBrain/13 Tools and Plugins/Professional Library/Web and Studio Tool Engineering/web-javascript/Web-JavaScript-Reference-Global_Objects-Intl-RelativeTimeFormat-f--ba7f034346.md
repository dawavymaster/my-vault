---
title: MDN — Intl.RelativeTimeFormat.prototype.formatToParts()
date: '2026-10-24'
tags:
- research
- studio-knowledge
- mdn
type: imported-reference
source_url: https://developer.mozilla.org/en-US/docs/Web/JavaScript/Reference/Global_Objects/Intl/RelativeTimeFormat/formatToParts
source_revision: c6a89971a820ca6b76479a7ffc1b32c09aae2415
source_sha256: f2643e02283a413925061c082e2013f4f60773064dadf9d255424199469856bb
review_status: automatically-converted; not individually manually studied
implementation_status: examples not executed
license: CC-BY-SA-2.5 prose; code terms depend on original date
platform: Web APIs and studio tooling; not Roblox APIs
source_prose_words: 223
---

# MDN — Intl.RelativeTimeFormat.prototype.formatToParts()

Related: [Topic index](INDEX.md) · [Scope and conversion guide](../READ%20ME.md) · [Array](Web-JavaScript-Reference-Global_Objects-Array--7d63b9ddc6.md) · [Intl.NumberFormat.prototype.formatToParts()](Web-JavaScript-Reference-Global_Objects-Intl-NumberFormat-formatT--ac5dd6c2ed.md) · [Intl.RelativeTimeFormat](Web-JavaScript-Reference-Global_Objects-Intl-RelativeTimeFormat--d31d02b385.md) · [Intl.RelativeTimeFormat.prototype.format()](Web-JavaScript-Reference-Global_Objects-Intl-RelativeTimeFormat-f--ed5d68b72f.md)

> **Evidence:** licensed primary reference, automatically converted from a pinned source. Not a manual study or a tested SMASH implementation. Web-specific syntax must not be pasted into Luau.

## Attribution and scope

Original authors: **MDN contributors**. [Canonical page](https://developer.mozilla.org/en-US/docs/Web/JavaScript/Reference/Global_Objects/Intl/RelativeTimeFormat/formatToParts) · [Pinned source](https://github.com/mdn/content/blob/c6a89971a820ca6b76479a7ffc1b32c09aae2415/files/en-us/web/javascript/reference/global_objects/intl/relativetimeformat/formattoparts/index.md) · [Contributor history](https://github.com/mdn/content/commits/c6a89971a820ca6b76479a7ffc1b32c09aae2415/files/en-us/web/javascript/reference/global_objects/intl/relativetimeformat/formattoparts/index.md).

Prose and this converted prose derivative: [CC BY-SA 2.5](https://creativecommons.org/licenses/by-sa/2.5/). Code examples have date-dependent CC0 or MIT terms; [complete upstream license](../Records/MDN-LICENSE.txt). Changes: local navigation, provenance metadata, template fallbacks and linked rather than copied media. Dynamic compatibility tables and executable samples are not bundled.

- page-type: `javascript-instance-method`
- browser-compat: `javascript.builtins.Intl.RelativeTimeFormat.formatToParts`

## Reference text

The **`formatToParts()`** method of [Intl.RelativeTimeFormat](Web-JavaScript-Reference-Global_Objects-Intl-RelativeTimeFormat--d31d02b385.md) instances returns an array of objects representing each part of the formatted string that would be returned by [format()](Web-JavaScript-Reference-Global_Objects-Intl-RelativeTimeFormat-f--ed5d68b72f.md). It is useful for building custom strings from the locale-specific tokens.

[MDN InteractiveExample — JavaScript Demo: Intl.RelativeTimeFormat.prototype.formatToParts()](https://developer.mozilla.org/en-US/docs/Web/JavaScript/Reference/Global_Objects/Intl/RelativeTimeFormat/formatToParts)

```js interactive-example
const rtf = new Intl.RelativeTimeFormat("en", { numeric: "auto" });
const parts = rtf.formatToParts(10, "seconds");

console.log(parts[0].value);
// Expected output: "in "

console.log(parts[1].value);
// Expected output: "10"

console.log(parts[2].value);
// Expected output: " seconds"
```

## Syntax

```js-nolint
formatToParts(value, unit)
```

### Parameters

- `value`
  - : Numeric value to use in the internationalized relative time message.
- `unit`
  - : Unit to use in the relative time internationalized message. Possible values are: `"year"`, `"quarter"`, `"month"`, `"week"`, `"day"`, `"hour"`, `"minute"`, `"second"`. Plural forms are also permitted.

### Return value

An [Array](Web-JavaScript-Reference-Global_Objects-Array--7d63b9ddc6.md) of objects containing the formatted relative time in parts. Each object has two or three properties, `type`, `value`, and optionally `unit`, each containing a string. The string concatenation of `value`, in the order provided, will result in the same string as [format()](Web-JavaScript-Reference-Global_Objects-Intl-RelativeTimeFormat-f--ed5d68b72f.md). The parts can be thought of as directly obtained from calling [Intl.NumberFormat.prototype.formatToParts()](Web-JavaScript-Reference-Global_Objects-Intl-NumberFormat-formatT--ac5dd6c2ed.md) with the numeric value, passing only the `numberingSystem` option, and then adding additional `type: "literal"` tokens, such as `"in "`, `" days ago"`, etc. All tokens that are produced by the `NumberFormat` have an additional `unit` property, which is the singular form of the input `unit`; this is for programmatic usage and is not localized. The localized unit is output as a part of a literal token.

When `options.numeric` is `"auto"`, and there's a special string for the value, the returned array is a single literal token.

## Examples

### Using formatToParts()

```js
const rtf = new Intl.RelativeTimeFormat("en", { numeric: "auto" });

// Format relative time using the day unit
rtf.formatToParts(-1, "day");
// [{ type: "literal", value: "yesterday"}]

rtf.formatToParts(100, "day");
// [
//   { type: "literal", value: "in " },
//   { type: "integer", value: "100", unit: "day" },
//   { type: "literal", value: " days" }
// ]
```

## Specifications

[Specification links — open upstream](https://developer.mozilla.org/en-US/docs/Web/JavaScript/Reference/Global_Objects/Intl/RelativeTimeFormat/formatToParts)

## Browser compatibility

[Browser compatibility table — open upstream](https://developer.mozilla.org/en-US/docs/Web/JavaScript/Reference/Global_Objects/Intl/RelativeTimeFormat/formatToParts)

## See also

- [Intl.RelativeTimeFormat](Web-JavaScript-Reference-Global_Objects-Intl-RelativeTimeFormat--d31d02b385.md)
- [Intl.RelativeTimeFormat.prototype.format()](Web-JavaScript-Reference-Global_Objects-Intl-RelativeTimeFormat-f--ed5d68b72f.md)
