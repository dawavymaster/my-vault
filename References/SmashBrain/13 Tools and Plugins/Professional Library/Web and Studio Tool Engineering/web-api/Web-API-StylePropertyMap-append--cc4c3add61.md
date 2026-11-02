---
title: 'MDN — StylePropertyMap: append() method'
date: '2026-10-24'
tags:
- research
- studio-knowledge
- mdn
type: imported-reference
source_url: https://developer.mozilla.org/en-US/docs/Web/API/StylePropertyMap/append
source_revision: c6a89971a820ca6b76479a7ffc1b32c09aae2415
source_sha256: 946778adc24ea2255306f26b6cd1e5fbf0270d99067445eaca3114877522488b
review_status: automatically-converted; not individually manually studied
implementation_status: examples not executed
license: CC-BY-SA-2.5 prose; code terms depend on original date
platform: Web APIs and studio tooling; not Roblox APIs
source_prose_words: 163
---

# MDN — StylePropertyMap: append() method

Related: [Topic index](INDEX.md) · [Scope and conversion guide](../READ%20ME.md) · [CSSUnparsedValue](Web-API-CSSUnparsedValue--f2fb6a9488.md) · [`animation` CSS property](../web-css/Web-CSS-Reference-Properties-animation--7e44d06d6b.md) · [`background-image` CSS property](../web-css/Web-CSS-Reference-Properties-background-image--c0ca0e4545.md) · [`var()` CSS function](../web-css/Web-CSS-Reference-Values-var--5d74ca948d.md) · [TypeError](../web-javascript/Web-JavaScript-Reference-Global_Objects-TypeError--6d994e6ace.md) · [undefined](../web-javascript/Web-JavaScript-Reference-Global_Objects-undefined--f64f22dd9c.md)

> **Evidence:** licensed primary reference, automatically converted from a pinned source. Not a manual study or a tested SMASH implementation. Web-specific syntax must not be pasted into Luau.

## Attribution and scope

Original authors: **MDN contributors**. [Canonical page](https://developer.mozilla.org/en-US/docs/Web/API/StylePropertyMap/append) · [Pinned source](https://github.com/mdn/content/blob/c6a89971a820ca6b76479a7ffc1b32c09aae2415/files/en-us/web/api/stylepropertymap/append/index.md) · [Contributor history](https://github.com/mdn/content/commits/c6a89971a820ca6b76479a7ffc1b32c09aae2415/files/en-us/web/api/stylepropertymap/append/index.md).

Prose and this converted prose derivative: [CC BY-SA 2.5](https://creativecommons.org/licenses/by-sa/2.5/). Code examples have date-dependent CC0 or MIT terms; [complete upstream license](../Records/MDN-LICENSE.txt). Changes: local navigation, provenance metadata, template fallbacks and linked rather than copied media. Dynamic compatibility tables and executable samples are not bundled.

- page-type: `web-api-instance-method`
- browser-compat: `api.StylePropertyMap.append`

## Reference text

The **`append()`** method of the [StylePropertyMap](https://developer.mozilla.org/en-US/docs/Web/API/StylePropertyMap) interface adds one or more values to the end of a list-valued CSS property's value list.

A list-valued CSS property is one whose value is a comma-separated list of terms, such as [background-image](../web-css/Web-CSS-Reference-Properties-background-image--c0ca0e4545.md) or [animation](../web-css/Web-CSS-Reference-Properties-animation--7e44d06d6b.md).

## Syntax

```js-nolint
append(property)
append(property, value1)
append(property, value1, value2)
append(property, value1, value2, /* …, */ valueN)
```

### Parameters

- `property`
  - : An identifier indicating the stylistic feature (e.g., font, width, background color) to add.
- `value1`, …, `valueN`
  - : One or more values to add to the end of `property`'s value list, in the order given.

### Return value

None ([undefined](../web-javascript/Web-JavaScript-Reference-Global_Objects-undefined--f64f22dd9c.md)).

### Exceptions

- [TypeError](../web-javascript/Web-JavaScript-Reference-Global_Objects-TypeError--6d994e6ace.md)
  - : Thrown if:
    - `property` is not a valid CSS list-valued property.
    - Any of `value1`, …, `valueN` is already associated with a different property (for example, a value read from one property's entry in a `StylePropertyMap`, then passed to `append()` for another property).
    - Any of `value1`, …, `valueN` is a [CSSUnparsedValue](Web-API-CSSUnparsedValue--f2fb6a9488.md) or [CSSVariableReferenceValue](https://developer.mozilla.org/en-US/docs/Web/API/CSSVariableReferenceValue) object.
    - `property`'s current value contains a [var](../web-css/Web-CSS-Reference-Values-var--5d74ca948d.md) reference.

## Examples

### Basic usage

This example shows an extra background image value being added to the [background-image](../web-css/Web-CSS-Reference-Properties-background-image--c0ca0e4545.md) property of the element, using [HTMLElement.attributeStyleMap](https://developer.mozilla.org/en-US/docs/Web/API/HTMLElement/attributeStyleMap).

```js
// get the button element
const buttonEl = document.querySelector("button");

// append another value to the background-image property set on the attribute
buttonEl.attributeStyleMap.append(
  "background-image",
  "linear-gradient(180deg, blue, black)",
);
```

## Specifications

[Specification links — open upstream](https://developer.mozilla.org/en-US/docs/Web/API/StylePropertyMap/append)

## Browser compatibility

[Browser compatibility table — open upstream](https://developer.mozilla.org/en-US/docs/Web/API/StylePropertyMap/append)
