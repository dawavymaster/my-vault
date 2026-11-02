---
title: MDN — Intl.DurationFormat
date: '2026-10-24'
tags:
- research
- studio-knowledge
- mdn
type: imported-reference
source_url: https://developer.mozilla.org/en-US/docs/Web/JavaScript/Reference/Global_Objects/Intl/DurationFormat
source_revision: c6a89971a820ca6b76479a7ffc1b32c09aae2415
source_sha256: ce5c705589528d1a77a7b59792f6b40de614755f55ee2c8dba92e033b58ed91d
review_status: automatically-converted; not individually manually studied
implementation_status: examples not executed
license: CC-BY-SA-2.5 prose; code terms depend on original date
platform: Web APIs and studio tooling; not Roblox APIs
source_prose_words: 191
---

# MDN — Intl.DurationFormat

Related: [Topic index](INDEX.md) · [Scope and conversion guide](../READ%20ME.md) · [Array](Web-JavaScript-Reference-Global_Objects-Array--7d63b9ddc6.md) · [Intl](Web-JavaScript-Reference-Global_Objects-Intl--280c28db7b.md) · [Intl.DurationFormat() constructor](Web-JavaScript-Reference-Global_Objects-Intl-DurationFormat-Durat--dda3c2b8b0.md) · [Intl.DurationFormat.prototype.format()](Web-JavaScript-Reference-Global_Objects-Intl-DurationFormat-forma--5a244c9d4e.md) · [Intl.DurationFormat.prototype.formatToParts()](Web-JavaScript-Reference-Global_Objects-Intl-DurationFormat-forma--08cca0f88a.md) · [Intl.DurationFormat.prototype.resolvedOptions()](Web-JavaScript-Reference-Global_Objects-Intl-DurationFormat-resol--e6bf2a281c.md)

> **Evidence:** licensed primary reference, automatically converted from a pinned source. Not a manual study or a tested SMASH implementation. Web-specific syntax must not be pasted into Luau.

## Attribution and scope

Original authors: **MDN contributors**. [Canonical page](https://developer.mozilla.org/en-US/docs/Web/JavaScript/Reference/Global_Objects/Intl/DurationFormat) · [Pinned source](https://github.com/mdn/content/blob/c6a89971a820ca6b76479a7ffc1b32c09aae2415/files/en-us/web/javascript/reference/global_objects/intl/durationformat/index.md) · [Contributor history](https://github.com/mdn/content/commits/c6a89971a820ca6b76479a7ffc1b32c09aae2415/files/en-us/web/javascript/reference/global_objects/intl/durationformat/index.md).

Prose and this converted prose derivative: [CC BY-SA 2.5](https://creativecommons.org/licenses/by-sa/2.5/). Code examples have date-dependent CC0 or MIT terms; [complete upstream license](../Records/MDN-LICENSE.txt). Changes: local navigation, provenance metadata, template fallbacks and linked rather than copied media. Dynamic compatibility tables and executable samples are not bundled.

- page-type: `javascript-class`
- browser-compat: `javascript.builtins.Intl.DurationFormat`

## Reference text

The **`Intl.DurationFormat`** object enables language-sensitive duration formatting.

## Constructor

- [Intl.DurationFormat()](Web-JavaScript-Reference-Global_Objects-Intl-DurationFormat-Durat--dda3c2b8b0.md)
  - : Creates a new `Intl.DurationFormat` object.

## Static methods

- [Intl.DurationFormat.supportedLocalesOf()](Web-JavaScript-Reference-Global_Objects-Intl-DurationFormat-suppo--2591826acb.md)
  - : Returns an array containing those of the provided locales that are supported without having to fall back to the runtime's default locale.

## Instance properties

These properties are defined on `Intl.DurationFormat.prototype` and shared by all `Intl.DurationFormat` instances.

- [Intl.DurationFormat.prototype.constructor](Web-JavaScript-Reference-Global_Objects-Object-constructor--1d621e169f.md)
  - : The constructor function that created the instance object. For `Intl.DurationFormat` instances, the initial value is the [Intl.DurationFormat](Web-JavaScript-Reference-Global_Objects-Intl-DurationFormat-Durat--dda3c2b8b0.md) constructor.
- `Intl.DurationFormat.prototype[Symbol.toStringTag]`
  - : The initial value of the [`[Symbol.toStringTag]`](Web-JavaScript-Reference-Global_Objects-Symbol-toStringTag--37edc488fc.md) property is the string `"Intl.DurationFormat"`. This property is used in [Object.prototype.toString()](https://developer.mozilla.org/en-US/docs/Web/JavaScript/Reference/Global_Objects/Object/prototype/toString).

## Instance methods

- [Intl.DurationFormat.prototype.format()](Web-JavaScript-Reference-Global_Objects-Intl-DurationFormat-forma--5a244c9d4e.md)
  - : Getter function that formats a duration according to the locale and formatting options of this `DurationFormat` object.
- [Intl.DurationFormat.prototype.formatToParts()](Web-JavaScript-Reference-Global_Objects-Intl-DurationFormat-forma--08cca0f88a.md)
  - : Returns an [Array](Web-JavaScript-Reference-Global_Objects-Array--7d63b9ddc6.md) of objects representing the formatted duration in parts.
- [Intl.DurationFormat.prototype.resolvedOptions()](Web-JavaScript-Reference-Global_Objects-Intl-DurationFormat-resol--e6bf2a281c.md)
  - : Returns a new object with properties reflecting the locale and formatting options computed during initialization of the object.

## Examples

### Using Intl.DurationFormat

The examples below show how to use the `Intl.DurationFormat` object to format a duration object with various locales and styles.

```js
const duration = {
  hours: 1,
  minutes: 46,
  seconds: 40,
};

// With style set to "long" and locale "fr-FR"
new Intl.DurationFormat("fr-FR", { style: "long" }).format(duration);
// "1 heure, 46 minutes et 40 secondes"

// With style set to "short" and locale "en"
new Intl.DurationFormat("en", { style: "short" }).format(duration);
// "1 hr, 46 min and 40 sec"

// With style set to "narrow" and locale "pt"
new Intl.DurationFormat("pt", { style: "narrow" }).format(duration);
// "1 h 46 min 40 s"
```

## Specifications

[Specification links — open upstream](https://developer.mozilla.org/en-US/docs/Web/JavaScript/Reference/Global_Objects/Intl/DurationFormat)

## Browser compatibility

[Browser compatibility table — open upstream](https://developer.mozilla.org/en-US/docs/Web/JavaScript/Reference/Global_Objects/Intl/DurationFormat)

## See also

- [Polyfill of `Intl.DurationFormat` in FormatJS](https://formatjs.github.io/docs/polyfills/intl-durationformat/)
- [Intl](Web-JavaScript-Reference-Global_Objects-Intl--280c28db7b.md)
- [Temporal.Duration.prototype.toLocaleString()](Web-JavaScript-Reference-Global_Objects-Temporal-Duration-toLocal--5ad0fc5cd5.md)
