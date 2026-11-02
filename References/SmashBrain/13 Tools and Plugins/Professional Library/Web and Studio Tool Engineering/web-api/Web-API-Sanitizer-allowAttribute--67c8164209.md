---
title: 'MDN — Sanitizer: allowAttribute() method'
date: '2026-10-24'
tags:
- research
- studio-knowledge
- mdn
type: imported-reference
source_url: https://developer.mozilla.org/en-US/docs/Web/API/Sanitizer/allowAttribute
source_revision: c6a89971a820ca6b76479a7ffc1b32c09aae2415
source_sha256: b7306491b0c35296e3bf60487e33ac16f3a980e6ab273f9b039f886204c0de17
review_status: automatically-converted; not individually manually studied
implementation_status: examples not executed
license: CC-BY-SA-2.5 prose; code terms depend on original date
platform: Web APIs and studio tooling; not Roblox APIs
source_prose_words: 323
---

# MDN — Sanitizer: allowAttribute() method

Related: [Topic index](INDEX.md) · [Scope and conversion guide](../READ%20ME.md) · [HTML Sanitizer API](Web-API-HTML_Sanitizer_API--2edf651734.md) · [Sanitizer](Web-API-Sanitizer--f9a4251cd5.md) · [Sanitizer: allowElement() method](Web-API-Sanitizer-allowElement--3e37b9374d.md) · [SanitizerConfig](Web-API-SanitizerConfig--81ae03d6b3.md)

> **Evidence:** licensed primary reference, automatically converted from a pinned source. Not a manual study or a tested SMASH implementation. Web-specific syntax must not be pasted into Luau.

## Attribution and scope

Original authors: **MDN contributors**. [Canonical page](https://developer.mozilla.org/en-US/docs/Web/API/Sanitizer/allowAttribute) · [Pinned source](https://github.com/mdn/content/blob/c6a89971a820ca6b76479a7ffc1b32c09aae2415/files/en-us/web/api/sanitizer/allowattribute/index.md) · [Contributor history](https://github.com/mdn/content/commits/c6a89971a820ca6b76479a7ffc1b32c09aae2415/files/en-us/web/api/sanitizer/allowattribute/index.md).

Prose and this converted prose derivative: [CC BY-SA 2.5](https://creativecommons.org/licenses/by-sa/2.5/). Code examples have date-dependent CC0 or MIT terms; [complete upstream license](../Records/MDN-LICENSE.txt). Changes: local navigation, provenance metadata, template fallbacks and linked rather than copied media. Dynamic compatibility tables and executable samples are not bundled.

- page-type: `web-api-instance-method`
- browser-compat: `api.Sanitizer.allowAttribute`

## Reference text

The **`allowAttribute()`** method of the [Sanitizer](Web-API-Sanitizer--f9a4251cd5.md) interface sets an attribute to be allowed on all elements when the sanitizer is used.

The method can be used with either an [allow configuration](Web-API-HTML_Sanitizer_API--2edf651734.md) or a [remove configuration](Web-API-HTML_Sanitizer_API--2edf651734.md).
If used with an allow configuration, the specified attribute is added to the `attributes` array.
If used with a remove configuration, the attribute is removed from the `removeAttributes` array (if present).

Note that to allow/disallow attributes only on specific elements use [Sanitizer.allowElement()](Web-API-Sanitizer-allowElement--3e37b9374d.md).

## Syntax

```js-nolint
allowAttribute(attribute)
```

### Parameters

- `attribute`
  - : A string indicating the name of the attribute to be allowed globally on elements, or an object with the following properties:
    - `name`
      - : A string containing the name of the attribute.
    - `namespace` *[optional]*
      - : A string containing the namespace of the attribute, which defaults to `null`.

### Return value

`true` if the operation changed the configuration to allow the attribute, and `false` if the configuration already allowed the attribute.

Note that `false` might be returned if the internal configuration:

- defines an [`attributes`](Web-API-SanitizerConfig--81ae03d6b3.md) array and the attribute is already present (it does not need to be added again)
- instead defines the [`removeAttributes`](Web-API-SanitizerConfig--81ae03d6b3.md) array and the specified attribute is not present (and is hence already allowed)
- [`dataAttributes`](Web-API-SanitizerConfig--81ae03d6b3.md) is set `true`, but a `data-*` attribute is passed.

## Examples

### How to allow specific attributes on elements

This example shows how `allowAttribute()` is used to specify that an attribute is allowed on elements.

```html hidden
<pre id="log"></pre>
```

```css hidden
#log {
  height: 420px;
  overflow: scroll;
  padding: 0.5rem;
  border: 1px solid black;
}
```

```js hidden
const logElement = document.querySelector("#log");
function log(text) {
  logElement.textContent = text;
}
```

#### JavaScript

The code first creates a new `Sanitizer` object that initially allows no attributes.
We then call `allowAttribute()` with the attributes `title` and `mathcolor`.

```js hidden
if ("Sanitizer" in window) {
```

```js
// Create an allow sanitizer
const sanitizer = new Sanitizer({
  attributes: [],
});

// Allow the "title" attribute
sanitizer.allowAttribute("title");
// Allow the "mathcolor" attribute
sanitizer.allowAttribute("mathcolor");

// Log the sanitizer configuration
let sanitizerConfig = sanitizer.get();
log(JSON.stringify(sanitizerConfig, null, 2));
```

```js hidden
} else {
  log("The HTML Sanitizer API is NOT supported in this browser.");
}
```

#### Results

The final configuration is logged below.
Note how both attributes are now added to the [`attributes`](Web-API-SanitizerConfig--81ae03d6b3.md) list (other attributes will not be allowed on elements when the sanitizer is used).

[Interactive live sample — open upstream](https://developer.mozilla.org/en-US/docs/Web/API/Sanitizer/allowAttribute)

## Specifications

[Specification links — open upstream](https://developer.mozilla.org/en-US/docs/Web/API/Sanitizer/allowAttribute)

## Browser compatibility

[Browser compatibility table — open upstream](https://developer.mozilla.org/en-US/docs/Web/API/Sanitizer/allowAttribute)
