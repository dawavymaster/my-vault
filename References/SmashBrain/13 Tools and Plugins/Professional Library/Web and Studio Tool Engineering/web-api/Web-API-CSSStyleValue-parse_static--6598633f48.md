---
title: 'MDN — CSSStyleValue: parse() static method'
date: '2026-10-24'
tags:
- research
- studio-knowledge
- mdn
type: imported-reference
source_url: https://developer.mozilla.org/en-US/docs/Web/API/CSSStyleValue/parse_static
source_revision: c6a89971a820ca6b76479a7ffc1b32c09aae2415
source_sha256: 5b676ed927f47bde3258f51abff5c51f98b01183238af038a7b67ccc86043f16
review_status: automatically-converted; not individually manually studied
implementation_status: examples not executed
license: CC-BY-SA-2.5 prose; code terms depend on original date
platform: Web APIs and studio tooling; not Roblox APIs
source_prose_words: 152
---

# MDN — CSSStyleValue: parse() static method

Related: [Topic index](INDEX.md) · [Scope and conversion guide](../READ%20ME.md) · [CSS Typed Object Model API](Web-API-CSS_Typed_OM_API--1bdf47c04d.md) · [Using the CSS Typed Object Model](Web-API-CSS_Typed_OM_API-Guide--207bca4a54.md) · [Worker](Web-API-Worker--631c914a06.md) · [Worklet](Web-API-Worklet--769d95ef3b.md)

> **Evidence:** licensed primary reference, automatically converted from a pinned source. Not a manual study or a tested SMASH implementation. Web-specific syntax must not be pasted into Luau.

## Attribution and scope

Original authors: **MDN contributors**. [Canonical page](https://developer.mozilla.org/en-US/docs/Web/API/CSSStyleValue/parse_static) · [Pinned source](https://github.com/mdn/content/blob/c6a89971a820ca6b76479a7ffc1b32c09aae2415/files/en-us/web/api/cssstylevalue/parse_static/index.md) · [Contributor history](https://github.com/mdn/content/commits/c6a89971a820ca6b76479a7ffc1b32c09aae2415/files/en-us/web/api/cssstylevalue/parse_static/index.md).

Prose and this converted prose derivative: [CC BY-SA 2.5](https://creativecommons.org/licenses/by-sa/2.5/). Code examples have date-dependent CC0 or MIT terms; [complete upstream license](../Records/MDN-LICENSE.txt). Changes: local navigation, provenance metadata, template fallbacks and linked rather than copied media. Dynamic compatibility tables and executable samples are not bundled.

- page-type: `web-api-static-method`
- browser-compat: `api.CSSStyleValue.parse_static`

## Reference text

The **`parse()`** static method of the [CSSStyleValue](https://developer.mozilla.org/en-US/docs/Web/API/CSSStyleValue) interface sets a specific CSS property to the specified values and returns the first value as a [CSSStyleValue](https://developer.mozilla.org/en-US/docs/Web/API/CSSStyleValue) object.

> [!NOTE]
> This method cannot be called in [Worker](Web-API-Worker--631c914a06.md) or [Worklet](Web-API-Worklet--769d95ef3b.md) contexts.
> The rest of the `CSSStyleValue` interface remains available in workers and worklets.

## Syntax

```js-nolint
CSSStyleValue.parse(property, cssText)
```

### Parameters

- `property`
  - : A CSS property to set.
- `cssText`
  - : A comma-separated string containing one or more values to apply to the provided
    property.

### Return value

A `CSSStyleValue` object containing the first supplied value.

## Examples

### Basic usage

The code below parses a set of declarations for the `transform` property.
The second code block shows the structure of the returned object as it would be rendered in a developer tools console.

```js
const css = CSSStyleValue.parse(
  "transform",
  "translate3d(10px,10px,0) scale(0.5)",
);
```

```plain
CSSTransformValue {0: CSSTranslate, 1: CSSScale, length: 2, is2D: false}
```

## Specifications

[Specification links — open upstream](https://developer.mozilla.org/en-US/docs/Web/API/CSSStyleValue/parse_static)

## Browser compatibility

[Browser compatibility table — open upstream](https://developer.mozilla.org/en-US/docs/Web/API/CSSStyleValue/parse_static)

## See also

- [`CSSStyleValue.parseAll()`](https://developer.mozilla.org/en-US/docs/Web/API/CSSStyleValue/parseAll_static)

- [Using the CSS Typed OM](Web-API-CSS_Typed_OM_API-Guide--207bca4a54.md)
- [CSS Typed Object Model API](Web-API-CSS_Typed_OM_API--1bdf47c04d.md)
