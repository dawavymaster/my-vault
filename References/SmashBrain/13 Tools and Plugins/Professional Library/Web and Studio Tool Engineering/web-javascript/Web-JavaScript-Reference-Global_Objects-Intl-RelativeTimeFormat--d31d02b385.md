---
title: MDN — Intl.RelativeTimeFormat
date: '2026-10-24'
tags:
- research
- studio-knowledge
- mdn
type: imported-reference
source_url: https://developer.mozilla.org/en-US/docs/Web/JavaScript/Reference/Global_Objects/Intl/RelativeTimeFormat
source_revision: c6a89971a820ca6b76479a7ffc1b32c09aae2415
source_sha256: f1f09bb8e660318bf33b5724f78f797da6fc204d732a01b7dc6b7a71ecee839f
review_status: automatically-converted; not individually manually studied
implementation_status: examples not executed
license: CC-BY-SA-2.5 prose; code terms depend on original date
platform: Web APIs and studio tooling; not Roblox APIs
source_prose_words: 220
---

# MDN — Intl.RelativeTimeFormat

Related: [Topic index](INDEX.md) · [Scope and conversion guide](../READ%20ME.md) · [Array](Web-JavaScript-Reference-Global_Objects-Array--7d63b9ddc6.md) · [Intl](Web-JavaScript-Reference-Global_Objects-Intl--280c28db7b.md) · [Intl.RelativeTimeFormat() constructor](Web-JavaScript-Reference-Global_Objects-Intl-RelativeTimeFormat-R--6664bdb114.md) · [Intl.RelativeTimeFormat.prototype.format()](Web-JavaScript-Reference-Global_Objects-Intl-RelativeTimeFormat-f--ed5d68b72f.md) · [Intl.RelativeTimeFormat.prototype.formatToParts()](Web-JavaScript-Reference-Global_Objects-Intl-RelativeTimeFormat-f--ba7f034346.md) · [Intl.RelativeTimeFormat.prototype.resolvedOptions()](Web-JavaScript-Reference-Global_Objects-Intl-RelativeTimeFormat-r--782d98cd48.md)

> **Evidence:** licensed primary reference, automatically converted from a pinned source. Not a manual study or a tested SMASH implementation. Web-specific syntax must not be pasted into Luau.

## Attribution and scope

Original authors: **MDN contributors**. [Canonical page](https://developer.mozilla.org/en-US/docs/Web/JavaScript/Reference/Global_Objects/Intl/RelativeTimeFormat) · [Pinned source](https://github.com/mdn/content/blob/c6a89971a820ca6b76479a7ffc1b32c09aae2415/files/en-us/web/javascript/reference/global_objects/intl/relativetimeformat/index.md) · [Contributor history](https://github.com/mdn/content/commits/c6a89971a820ca6b76479a7ffc1b32c09aae2415/files/en-us/web/javascript/reference/global_objects/intl/relativetimeformat/index.md).

Prose and this converted prose derivative: [CC BY-SA 2.5](https://creativecommons.org/licenses/by-sa/2.5/). Code examples have date-dependent CC0 or MIT terms; [complete upstream license](../Records/MDN-LICENSE.txt). Changes: local navigation, provenance metadata, template fallbacks and linked rather than copied media. Dynamic compatibility tables and executable samples are not bundled.

- page-type: `javascript-class`
- browser-compat: `javascript.builtins.Intl.RelativeTimeFormat`

## Reference text

The **`Intl.RelativeTimeFormat`** object enables language-sensitive relative time formatting.

[MDN InteractiveExample — JavaScript Demo: Intl.RelativeTimeFormat](https://developer.mozilla.org/en-US/docs/Web/JavaScript/Reference/Global_Objects/Intl/RelativeTimeFormat)

```js interactive-example
const rtf1 = new Intl.RelativeTimeFormat("en", { style: "short" });

console.log(rtf1.format(3, "quarter"));
// Expected output: "in 3 qtrs."

console.log(rtf1.format(-1, "day"));
// Expected output: "1 day ago"

const rtf2 = new Intl.RelativeTimeFormat("es", { numeric: "auto" });

console.log(rtf2.format(2, "day"));
// Expected output: "pasado mañana"
```

## Constructor

- [Intl.RelativeTimeFormat()](Web-JavaScript-Reference-Global_Objects-Intl-RelativeTimeFormat-R--6664bdb114.md)
  - : Creates a new `Intl.RelativeTimeFormat` object.

## Static methods

- [Intl.RelativeTimeFormat.supportedLocalesOf()](Web-JavaScript-Reference-Global_Objects-Intl-RelativeTimeFormat-s--dd5993126e.md)
  - : Returns an array containing those of the provided locales that are supported without having to fall back to the runtime's default locale.

## Instance properties

These properties are defined on `Intl.RelativeTimeFormat.prototype` and shared by all `Intl.RelativeTimeFormat` instances.

- [Intl.RelativeTimeFormat.prototype.constructor](Web-JavaScript-Reference-Global_Objects-Object-constructor--1d621e169f.md)
  - : The constructor function that created the instance object. For `Intl.RelativeTimeFormat` instances, the initial value is the [Intl.RelativeTimeFormat](Web-JavaScript-Reference-Global_Objects-Intl-RelativeTimeFormat-R--6664bdb114.md) constructor.
- `Intl.RelativeTimeFormat.prototype[Symbol.toStringTag]`
  - : The initial value of the [`[Symbol.toStringTag]`](Web-JavaScript-Reference-Global_Objects-Symbol-toStringTag--37edc488fc.md) property is the string `"Intl.RelativeTimeFormat"`. This property is used in [Object.prototype.toString()](https://developer.mozilla.org/en-US/docs/Web/JavaScript/Reference/Global_Objects/Object/prototype/toString).

## Instance methods

- [Intl.RelativeTimeFormat.prototype.format()](Web-JavaScript-Reference-Global_Objects-Intl-RelativeTimeFormat-f--ed5d68b72f.md)
  - : Formats a `value` and a `unit` according to the locale and formatting options of the given `Intl.RelativeTimeFormat` object.
- [Intl.RelativeTimeFormat.prototype.formatToParts()](Web-JavaScript-Reference-Global_Objects-Intl-RelativeTimeFormat-f--ba7f034346.md)
  - : Returns an [Array](Web-JavaScript-Reference-Global_Objects-Array--7d63b9ddc6.md) of objects representing the relative time format in parts that can be used for custom locale-aware formatting.
- [Intl.RelativeTimeFormat.prototype.resolvedOptions()](Web-JavaScript-Reference-Global_Objects-Intl-RelativeTimeFormat-r--782d98cd48.md)
  - : Returns a new object with properties reflecting the locale and formatting options computed during initialization of the object.

## Examples

### Basic format usage

The following example shows how to use a relative time formatter for the English language.

```js
// Create a relative time formatter in your locale
// with default values explicitly passed in.
const rtf = new Intl.RelativeTimeFormat("en", {
  localeMatcher: "best fit", // other values: "lookup"
  numeric: "always", // other values: "auto"
  style: "long", // other values: "short" or "narrow"
});

// Format relative time using negative value (-1).
rtf.format(-1, "day"); // "1 day ago"

// Format relative time using positive value (1).
rtf.format(1, "day"); // "in 1 day"
```

### Using formatToParts

The following example shows how to create a relative time formatter returning formatted parts.

```js
const rtf = new Intl.RelativeTimeFormat("en", { numeric: "auto" });

// Format relative time using the day unit.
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

[Specification links — open upstream](https://developer.mozilla.org/en-US/docs/Web/JavaScript/Reference/Global_Objects/Intl/RelativeTimeFormat)

## Browser compatibility

[Browser compatibility table — open upstream](https://developer.mozilla.org/en-US/docs/Web/JavaScript/Reference/Global_Objects/Intl/RelativeTimeFormat)

## See also

- [Polyfill of `Intl.RelativeTimeFormat` in FormatJS](https://formatjs.github.io/docs/polyfills/intl-relativetimeformat/)
- [Intl](Web-JavaScript-Reference-Global_Objects-Intl--280c28db7b.md)
- [`Intl.RelativeTimeFormat`](https://v8.dev/features/intl-relativetimeformat) on v8.dev (2018)
