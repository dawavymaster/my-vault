---
title: MDN — CSS
date: '2026-10-24'
tags:
- research
- studio-knowledge
- mdn
type: imported-reference
source_url: https://developer.mozilla.org/en-US/docs/Web/API/CSS
source_revision: c6a89971a820ca6b76479a7ffc1b32c09aae2415
source_sha256: 6e08ce146b6f7b614408e67c9863b5fdd8f7d99fb3d96b4109e77bdb45fc3931
review_status: automatically-converted; not individually manually studied
implementation_status: examples not executed
license: CC-BY-SA-2.5 prose; code terms depend on original date
platform: Web APIs and studio tooling; not Roblox APIs
source_prose_words: 219
---

# MDN — CSS

Related: [Topic index](INDEX.md) · [Scope and conversion guide](../READ%20ME.md) · [CSS: registerProperty() static method](Web-API-CSS-registerProperty_static--39b51f91f3.md) · [CSS: supports() static method](Web-API-CSS-supports_static--8a10e3a39c.md) · [CSSUnitValue](Web-API-CSSUnitValue--933ef64299.md) · [CSS Custom Highlight API](Web-API-CSS_Custom_Highlight_API--65cfd81756.md) · [Custom properties (--*): CSS variables](../web-css/Web-CSS-Reference-Properties--bc5a3da729.md)

> **Evidence:** licensed primary reference, automatically converted from a pinned source. Not a manual study or a tested SMASH implementation. Web-specific syntax must not be pasted into Luau.

## Attribution and scope

Original authors: **MDN contributors**. [Canonical page](https://developer.mozilla.org/en-US/docs/Web/API/CSS) · [Pinned source](https://github.com/mdn/content/blob/c6a89971a820ca6b76479a7ffc1b32c09aae2415/files/en-us/web/api/css/index.md) · [Contributor history](https://github.com/mdn/content/commits/c6a89971a820ca6b76479a7ffc1b32c09aae2415/files/en-us/web/api/css/index.md).

Prose and this converted prose derivative: [CC BY-SA 2.5](https://creativecommons.org/licenses/by-sa/2.5/). Code examples have date-dependent CC0 or MIT terms; [complete upstream license](../Records/MDN-LICENSE.txt). Changes: local navigation, provenance metadata, template fallbacks and linked rather than copied media. Dynamic compatibility tables and executable samples are not bundled.

- page-type: `web-api-interface`
- browser-compat: `api.CSS`

## Reference text

The **`CSS`** interface holds useful CSS-related methods. No objects with this interface are implemented: it contains only static methods and is therefore a utilitarian interface.

## Static properties

- [CSS.highlights](https://developer.mozilla.org/en-US/docs/Web/API/CSS/highlights_static) *[read-only]*
  - : Provides access to the `HighlightRegistry` used to style arbitrary text ranges using the [CSS Custom Highlight API](Web-API-CSS_Custom_Highlight_API--65cfd81756.md).
- [CSS.paintWorklet](https://developer.mozilla.org/en-US/docs/Web/API/CSS/paintWorklet_static) *[read-only]* *[experimental]* *[secure context required]*
  - : Provides access to the Worklet responsible for all the classes related to painting.

## Instance properties

_The CSS interface is a utility interface and no object of this type can be created: only static properties are defined on it._

## Static methods

_No inherited static methods_.

- [CSS.registerProperty()](Web-API-CSS-registerProperty_static--39b51f91f3.md)
  - : Registers [custom properties](../web-css/Web-CSS-Reference-Properties--bc5a3da729.md), allowing for property type checking, default values, and properties that do or do not inherit their value.
- [CSS.supports()](Web-API-CSS-supports_static--8a10e3a39c.md)
  - : Returns a boolean value indicating if the pair _property-value_, or the condition, given in parameter is supported.
- [CSS.escape()](https://developer.mozilla.org/en-US/docs/Web/API/CSS/escape_static)
  - : Can be used to escape a string mostly for use as part of a CSS selector.
- [CSS factory functions](https://developer.mozilla.org/en-US/docs/Web/API/CSS/factory_functions_static)
  - : Can be used to return a new [`CSSUnitValue`](Web-API-CSSUnitValue--933ef64299.md) with a value of the parameter number of the units of the name of the factory function method used.

    ```js
    CSS.em(3); // CSSUnitValue {value: 3, unit: "em"}
    ```

## Instance methods

_The CSS interface is a utility interface and no object of this type can be created: only static methods are defined on it._

## Specifications

[Specification links — open upstream](https://developer.mozilla.org/en-US/docs/Web/API/CSS)

## Browser compatibility

[Browser compatibility table — open upstream](https://developer.mozilla.org/en-US/docs/Web/API/CSS)
