---
title: 'MDN — CSSStyleValue: toString() method'
date: '2026-10-24'
tags:
- research
- studio-knowledge
- mdn
type: imported-reference
source_url: https://developer.mozilla.org/en-US/docs/Web/API/CSSStyleValue/toString
source_revision: c6a89971a820ca6b76479a7ffc1b32c09aae2415
source_sha256: d72fbb1dbc1555e3c863188dbad6e9d4ef7b2134552e807e42a643a95c12ed87
review_status: automatically-converted; not individually manually studied
implementation_status: examples not executed
license: CC-BY-SA-2.5 prose; code terms depend on original date
platform: Web APIs and studio tooling; not Roblox APIs
source_prose_words: 169
---

# MDN — CSSStyleValue: toString() method

Related: [Topic index](INDEX.md) · [Scope and conversion guide](../READ%20ME.md) · [CSSStyleValue: parse() static method](Web-API-CSSStyleValue-parse_static--6598633f48.md) · [CSS value serialization](Web-API-CSS_Object_Model-CSS_value_serialization--e303e4a90b.md) · [Using the CSS Typed Object Model](Web-API-CSS_Typed_OM_API-Guide--207bca4a54.md) · [Element: computedStyleMap() method](Web-API-Element-computedStyleMap--6c8e23d983.md)

> **Evidence:** licensed primary reference, automatically converted from a pinned source. Not a manual study or a tested SMASH implementation. Web-specific syntax must not be pasted into Luau.

## Attribution and scope

Original authors: **MDN contributors**. [Canonical page](https://developer.mozilla.org/en-US/docs/Web/API/CSSStyleValue/toString) · [Pinned source](https://github.com/mdn/content/blob/c6a89971a820ca6b76479a7ffc1b32c09aae2415/files/en-us/web/api/cssstylevalue/tostring/index.md) · [Contributor history](https://github.com/mdn/content/commits/c6a89971a820ca6b76479a7ffc1b32c09aae2415/files/en-us/web/api/cssstylevalue/tostring/index.md).

Prose and this converted prose derivative: [CC BY-SA 2.5](https://creativecommons.org/licenses/by-sa/2.5/). Code examples have date-dependent CC0 or MIT terms; [complete upstream license](../Records/MDN-LICENSE.txt). Changes: local navigation, provenance metadata, template fallbacks and linked rather than copied media. Dynamic compatibility tables and executable samples are not bundled.

- page-type: `web-api-instance-method`
- browser-compat: `api.CSSStyleValue.toString`

## Reference text

*[worker availability: see upstream page]*

The **`toString()`** method of the [CSSStyleValue](https://developer.mozilla.org/en-US/docs/Web/API/CSSStyleValue) interface is a [stringifier](https://developer.mozilla.org/en-US/docs/Glossary/stringifier) that returns the value formatted as a string of standard CSS text.

## Syntax

```js-nolint
toString()
```

### Parameters

None.

### Return value

A string.

## Description

The exact serialization of the object to a string depends on how the `CSSStyleValue` object was obtained:

- If the object was created by parsing a CSS string, such as with [CSSStyleValue.parse()](Web-API-CSSStyleValue-parse_static--6598633f48.md), the method returns the original string that was parsed.
- If the object was constructed directly, such as with a [`CSS` factory function](https://developer.mozilla.org/en-US/docs/Web/API/CSS/factory_functions_static) or a subclass constructor, the returned string is generated according to serialization rules specific to that subclass.
- If the object was read from the CSSOM, such as with [Element.computedStyleMap()](Web-API-Element-computedStyleMap--6c8e23d983.md) or [HTMLElement.attributeStyleMap](https://developer.mozilla.org/en-US/docs/Web/API/HTMLElement/attributeStyleMap), the returned string follows the CSSOM serialization rules.

For more information about serialization rules see [When and how values are serialized](Web-API-CSS_Object_Model-CSS_value_serialization--e303e4a90b.md) in _CSS value serialization_.

## Examples

### Basic usage

```js
// Parsed from a string: returns the original string
const length1 = CSSStyleValue.parse("42.0px");
length1.toString(); // "42.0px"

// Constructed directly with a CSS factory function: subclass-specific serialization
const length2 = CSS.px(42.0);
length2.toString(); // "42px"

// Read from the CSSOM: follows CSSOM serialization rules
const element = document.createElement("div");
element.style.width = "42.0px";
const length3 = element.attributeStyleMap.get("width");
length3.toString(); // "42px"
```

## Specifications

[Specification links — open upstream](https://developer.mozilla.org/en-US/docs/Web/API/CSSStyleValue/toString)

## Browser compatibility

[Browser compatibility table — open upstream](https://developer.mozilla.org/en-US/docs/Web/API/CSSStyleValue/toString)

## See also

- [Using the CSS Typed OM](Web-API-CSS_Typed_OM_API-Guide--207bca4a54.md)
- [CSSStyleValue.parse()](Web-API-CSSStyleValue-parse_static--6598633f48.md)
- [CSSStyleValue.parseAll()](https://developer.mozilla.org/en-US/docs/Web/API/CSSStyleValue/parseAll_static)
