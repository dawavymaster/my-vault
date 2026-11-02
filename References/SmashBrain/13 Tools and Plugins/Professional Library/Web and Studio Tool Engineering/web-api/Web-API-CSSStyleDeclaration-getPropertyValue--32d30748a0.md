---
title: 'MDN — CSSStyleDeclaration: getPropertyValue() method'
date: '2026-10-24'
tags:
- research
- studio-knowledge
- mdn
type: imported-reference
source_url: https://developer.mozilla.org/en-US/docs/Web/API/CSSStyleDeclaration/getPropertyValue
source_revision: c6a89971a820ca6b76479a7ffc1b32c09aae2415
source_sha256: 85fbcb1ecf768f5c842fc39c28c7b8526d92e8a94c9b14f66720fdd9abedd3ef
review_status: automatically-converted; not individually manually studied
implementation_status: examples not executed
license: CC-BY-SA-2.5 prose; code terms depend on original date
platform: Web APIs and studio tooling; not Roblox APIs
source_prose_words: 290
---

# MDN — CSSStyleDeclaration: getPropertyValue() method

Related: [Topic index](INDEX.md) · [Scope and conversion guide](../READ%20ME.md)

> **Evidence:** licensed primary reference, automatically converted from a pinned source. Not a manual study or a tested SMASH implementation. Web-specific syntax must not be pasted into Luau.

## Attribution and scope

Original authors: **MDN contributors**. [Canonical page](https://developer.mozilla.org/en-US/docs/Web/API/CSSStyleDeclaration/getPropertyValue) · [Pinned source](https://github.com/mdn/content/blob/c6a89971a820ca6b76479a7ffc1b32c09aae2415/files/en-us/web/api/cssstyledeclaration/getpropertyvalue/index.md) · [Contributor history](https://github.com/mdn/content/commits/c6a89971a820ca6b76479a7ffc1b32c09aae2415/files/en-us/web/api/cssstyledeclaration/getpropertyvalue/index.md).

Prose and this converted prose derivative: [CC BY-SA 2.5](https://creativecommons.org/licenses/by-sa/2.5/). Code examples have date-dependent CC0 or MIT terms; [complete upstream license](../Records/MDN-LICENSE.txt). Changes: local navigation, provenance metadata, template fallbacks and linked rather than copied media. Dynamic compatibility tables and executable samples are not bundled.

- page-type: `web-api-instance-method`
- browser-compat: `api.CSSStyleDeclaration.getPropertyValue`

## Reference text

The **CSSStyleDeclaration.getPropertyValue()** method interface returns a string containing the value of a specified CSS property.

## Syntax

```js-nolint
getPropertyValue(property)
```

### Parameters

- `property`
  - : A string representing the property name (in hyphen case) to be checked.

### Return value

A string containing the value of the property. If not set, returns the empty string.

The property value is dynamically computed, not what was originally specified in the declaration. The serialization happens in the following way:

- If `property` is a shorthand property, then get all longhand properties it corresponds to. Note that shorthand properties specified in the original stylesheet were already expanded during parse time. If at least one of those longhand properties is undeclared, or their `!important` statuses differ, then the result is the empty string. Otherwise, a property value that expands to the same list of longhand property values is returned, and this shorthand value will omit as many components as possible, and reordered to match the canonical order in the formal definition if possible. If either of the above syntactic translations would be less backwards-compatible, do not perform them.
- Otherwise, the property is serialized according to its data type. Each data type has one canonical representation; for example, `<color>` values always use `rgb(R, G, B)` or `rgba(R, G, B, A)`.

In essence, the property value is _canonicalized_, ensuring that two property values with the same rendering effect compare equal even when they are declared differently.

## Examples

The following JavaScript code queries the value of the `margin` property in
a CSS selector rule:

```js
const declaration = document.styleSheets[0].cssRules[0].style;
const value = declaration.getPropertyValue("margin"); // "1px 2px"
```

The returned string might differ from the value specified in the style specification of the element. For instance this styling:

```css
p#blueish {
  color: hsl(250 90 50);
}
```

```js
const declaration = document.styleSheets[0].cssRules[0].style;
const value = declaration.getPropertyValue("color");
```

Will set a value `rgb(51, 13, 242);`. This is important when comparing styles by string.

## Specifications

[Specification links — open upstream](https://developer.mozilla.org/en-US/docs/Web/API/CSSStyleDeclaration/getPropertyValue)

## Browser compatibility

[Browser compatibility table — open upstream](https://developer.mozilla.org/en-US/docs/Web/API/CSSStyleDeclaration/getPropertyValue)
