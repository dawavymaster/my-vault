---
title: MDN — Intl.ListFormat.prototype.resolvedOptions()
date: '2026-10-24'
tags:
- research
- studio-knowledge
- mdn
type: imported-reference
source_url: https://developer.mozilla.org/en-US/docs/Web/JavaScript/Reference/Global_Objects/Intl/ListFormat/resolvedOptions
source_revision: c6a89971a820ca6b76479a7ffc1b32c09aae2415
source_sha256: a9ef27687b0d051b2b2408186fe91a9431e3bde5a592304618f0a8f03d481be0
review_status: automatically-converted; not individually manually studied
implementation_status: examples not executed
license: CC-BY-SA-2.5 prose; code terms depend on original date
platform: Web APIs and studio tooling; not Roblox APIs
source_prose_words: 150
---

# MDN — Intl.ListFormat.prototype.resolvedOptions()

Related: [Topic index](INDEX.md) · [Scope and conversion guide](../READ%20ME.md) · [Intl](Web-JavaScript-Reference-Global_Objects-Intl--280c28db7b.md) · [Intl.Collator.prototype.resolvedOptions()](Web-JavaScript-Reference-Global_Objects-Intl-Collator-resolvedOpt--f43e6f0ea6.md) · [Intl.DateTimeFormat.prototype.resolvedOptions()](Web-JavaScript-Reference-Global_Objects-Intl-DateTimeFormat-resol--3ee23b3b76.md) · [Intl.ListFormat](Web-JavaScript-Reference-Global_Objects-Intl-ListFormat--8d0316a53c.md) · [Intl.NumberFormat.prototype.resolvedOptions()](Web-JavaScript-Reference-Global_Objects-Intl-NumberFormat-resolve--0b04df3352.md) · [Intl.PluralRules.prototype.resolvedOptions()](Web-JavaScript-Reference-Global_Objects-Intl-PluralRules-resolved--a70489a336.md)

> **Evidence:** licensed primary reference, automatically converted from a pinned source. Not a manual study or a tested SMASH implementation. Web-specific syntax must not be pasted into Luau.

## Attribution and scope

Original authors: **MDN contributors**. [Canonical page](https://developer.mozilla.org/en-US/docs/Web/JavaScript/Reference/Global_Objects/Intl/ListFormat/resolvedOptions) · [Pinned source](https://github.com/mdn/content/blob/c6a89971a820ca6b76479a7ffc1b32c09aae2415/files/en-us/web/javascript/reference/global_objects/intl/listformat/resolvedoptions/index.md) · [Contributor history](https://github.com/mdn/content/commits/c6a89971a820ca6b76479a7ffc1b32c09aae2415/files/en-us/web/javascript/reference/global_objects/intl/listformat/resolvedoptions/index.md).

Prose and this converted prose derivative: [CC BY-SA 2.5](https://creativecommons.org/licenses/by-sa/2.5/). Code examples have date-dependent CC0 or MIT terms; [complete upstream license](../Records/MDN-LICENSE.txt). Changes: local navigation, provenance metadata, template fallbacks and linked rather than copied media. Dynamic compatibility tables and executable samples are not bundled.

- page-type: `javascript-instance-method`
- browser-compat: `javascript.builtins.Intl.ListFormat.resolvedOptions`

## Reference text

The **`resolvedOptions()`** method of [Intl.ListFormat](Web-JavaScript-Reference-Global_Objects-Intl-ListFormat--8d0316a53c.md) instances returns a new object with properties reflecting the options computed during initialization of this `ListFormat` object.

[MDN InteractiveExample — JavaScript Demo: Intl.ListFormat.prototype.resolvedOptions()](https://developer.mozilla.org/en-US/docs/Web/JavaScript/Reference/Global_Objects/Intl/ListFormat/resolvedOptions)

```js interactive-example
const deListFormatter = new Intl.ListFormat("de-DE", { type: "disjunction" });
const options = deListFormatter.resolvedOptions();

console.log(options.locale);
// Expected output: "de-DE"

console.log(options.style);
// Expected output: "long"

console.log(options.type);
// Expected output: "disjunction"
```

## Syntax

```js-nolint
resolvedOptions()
```

### Parameters

None.

### Return value

A new object with properties reflecting the options computed during the initialization of this `ListFormat` object. The object has the following properties, in the order they are listed:

- `locale`
  - : The [BCP 47 language tag](https://developer.mozilla.org/en-US/docs/Glossary/BCP%2047%20language%20tag) for the locale actually used, determined by the [locale negotiation](Web-JavaScript-Reference-Global_Objects-Intl--280c28db7b.md) process. No Unicode extension key will be included in the output.
- `type`
  - : The value provided for this property in the `options` argument, with default filled in as needed. It is either `"conjunction"`, `"disjunction"`, or `"unit"`. The default is `"conjunction"`.
- `style`
  - : The value provided for this property in the `options` argument, with default filled in as needed. It is either `"long"`, `"short"`, or `"narrow"`. The default is `"long"`.

## Examples

### Using resolvedOptions

```js
const deListFormatter = new Intl.ListFormat("de-DE", { style: "short" });

const usedOptions = de.resolvedOptions();
console.log(usedOptions.locale); // "de-DE"
console.log(usedOptions.style); // "short"
console.log(usedOptions.type); // "conjunction" (the default value)
```

## Specifications

[Specification links — open upstream](https://developer.mozilla.org/en-US/docs/Web/JavaScript/Reference/Global_Objects/Intl/ListFormat/resolvedOptions)

## Browser compatibility

[Browser compatibility table — open upstream](https://developer.mozilla.org/en-US/docs/Web/JavaScript/Reference/Global_Objects/Intl/ListFormat/resolvedOptions)

## See also

- [Intl.ListFormat](Web-JavaScript-Reference-Global_Objects-Intl-ListFormat--8d0316a53c.md)
- [Intl.NumberFormat.prototype.resolvedOptions()](Web-JavaScript-Reference-Global_Objects-Intl-NumberFormat-resolve--0b04df3352.md)
- [Intl.Collator.prototype.resolvedOptions()](Web-JavaScript-Reference-Global_Objects-Intl-Collator-resolvedOpt--f43e6f0ea6.md)
- [Intl.DateTimeFormat.prototype.resolvedOptions()](Web-JavaScript-Reference-Global_Objects-Intl-DateTimeFormat-resol--3ee23b3b76.md)
- [Intl.PluralRules.prototype.resolvedOptions()](Web-JavaScript-Reference-Global_Objects-Intl-PluralRules-resolved--a70489a336.md)
