---
title: MDN — CSSUnitValue
date: '2026-10-24'
tags:
- research
- studio-knowledge
- mdn
type: imported-reference
source_url: https://developer.mozilla.org/en-US/docs/Web/API/CSSUnitValue
source_revision: c6a89971a820ca6b76479a7ffc1b32c09aae2415
source_sha256: 61225eb21577266a902591adf3cd27bdf30fc5cb2189535a8e2aa288f700c22c
review_status: automatically-converted; not individually manually studied
implementation_status: examples not executed
license: CC-BY-SA-2.5 prose; code terms depend on original date
platform: Web APIs and studio tooling; not Roblox APIs
source_prose_words: 157
---

# MDN — CSSUnitValue

Related: [Topic index](INDEX.md) · [Scope and conversion guide](../READ%20ME.md) · [CSSNumericValue](Web-API-CSSNumericValue--0ed5d82d1b.md) · [CSS Typed Object Model API](Web-API-CSS_Typed_OM_API--1bdf47c04d.md) · [CSS values and units](../web-css/Web-CSS-Guides-Values_and_units--907911575e.md) · [Numeric data types](../web-css/Web-CSS-Guides-Values_and_units-Numeric_data_types--e7e48be0b5.md)

> **Evidence:** licensed primary reference, automatically converted from a pinned source. Not a manual study or a tested SMASH implementation. Web-specific syntax must not be pasted into Luau.

## Attribution and scope

Original authors: **MDN contributors**. [Canonical page](https://developer.mozilla.org/en-US/docs/Web/API/CSSUnitValue) · [Pinned source](https://github.com/mdn/content/blob/c6a89971a820ca6b76479a7ffc1b32c09aae2415/files/en-us/web/api/cssunitvalue/index.md) · [Contributor history](https://github.com/mdn/content/commits/c6a89971a820ca6b76479a7ffc1b32c09aae2415/files/en-us/web/api/cssunitvalue/index.md).

Prose and this converted prose derivative: [CC BY-SA 2.5](https://creativecommons.org/licenses/by-sa/2.5/). Code examples have date-dependent CC0 or MIT terms; [complete upstream license](../Records/MDN-LICENSE.txt). Changes: local navigation, provenance metadata, template fallbacks and linked rather than copied media. Dynamic compatibility tables and executable samples are not bundled.

- page-type: `web-api-interface`
- browser-compat: `api.CSSUnitValue`

## Reference text

*[worker availability: see upstream page]*

The **`CSSUnitValue`** interface of the [CSS Typed Object Model API](Web-API-CSS_Typed_OM_API--1bdf47c04d.md) represents values that contain a single [unit type](../web-css/Web-CSS-Guides-Values_and_units--907911575e.md).

For example, the value `42px` (a [&lt;dimension&gt;](https://developer.mozilla.org/en-US/docs/Web/CSS/dimension)) would be represented by a `CSSNumericValue`.

[Inheritance diagram — open upstream](https://developer.mozilla.org/en-US/docs/Web/API/CSSUnitValue)

## Constructor

- [CSSUnitValue()](https://developer.mozilla.org/en-US/docs/Web/API/CSSUnitValue/CSSUnitValue)
  - : Creates a new `CSSUnitValue` object.

## Instance properties

- [CSSUnitValue.value](https://developer.mozilla.org/en-US/docs/Web/API/CSSUnitValue/value)
  - : A number representing the number of units.
    For a `CSSNumericValue` representing `42px`, this would be `42`.
- [CSSUnitValue.unit](https://developer.mozilla.org/en-US/docs/Web/API/CSSUnitValue/unit) *[read-only]*
  - : Returns a string indicating the type of unit. For a `CSSNumericValue` representing `42px`, this would be `"px"`.

## Static methods

_Also inherits methods from its parent interface, [CSSNumericValue](Web-API-CSSNumericValue--0ed5d82d1b.md)._

## Instance methods

_Also inherits methods from its parent interface, [CSSNumericValue](Web-API-CSSNumericValue--0ed5d82d1b.md)._

## Examples

### Basic usage

The following shows a method of creating a [CSSPositionValue](https://developer.mozilla.org/en-US/docs/Web/API/CSSPositionValue) from individual `CSSUnitValue` constructors.

```js
let pos = new CSSPositionValue(
  new CSSUnitValue(5, "px"),
  new CSSUnitValue(10, "px"),
);
```

## Specifications

[Specification links — open upstream](https://developer.mozilla.org/en-US/docs/Web/API/CSSUnitValue)

## Browser compatibility

[Browser compatibility table — open upstream](https://developer.mozilla.org/en-US/docs/Web/API/CSSUnitValue)

## See also

- [CSS numeric data types](../web-css/Web-CSS-Guides-Values_and_units-Numeric_data_types--e7e48be0b5.md)
- [CSS values and units](../web-css/Web-CSS-Guides-Values_and_units--907911575e.md), a listing of all possible units and data types
