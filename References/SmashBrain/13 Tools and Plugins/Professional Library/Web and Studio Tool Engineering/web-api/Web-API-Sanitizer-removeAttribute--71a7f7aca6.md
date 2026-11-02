---
title: 'MDN — Sanitizer: removeAttribute() method'
date: '2026-10-24'
tags:
- research
- studio-knowledge
- mdn
type: imported-reference
source_url: https://developer.mozilla.org/en-US/docs/Web/API/Sanitizer/removeAttribute
source_revision: c6a89971a820ca6b76479a7ffc1b32c09aae2415
source_sha256: b0f75326aee70598529dd73a28f90390b5f0af398202980cd437858ddde83bcf
review_status: automatically-converted; not individually manually studied
implementation_status: examples not executed
license: CC-BY-SA-2.5 prose; code terms depend on original date
platform: Web APIs and studio tooling; not Roblox APIs
source_prose_words: 303
---

# MDN — Sanitizer: removeAttribute() method

Related: [Topic index](INDEX.md) · [Scope and conversion guide](../READ%20ME.md) · [HTML Sanitizer API](Web-API-HTML_Sanitizer_API--2edf651734.md) · [Sanitizer](Web-API-Sanitizer--f9a4251cd5.md) · [Sanitizer: allowElement() method](Web-API-Sanitizer-allowElement--3e37b9374d.md) · [SanitizerConfig](Web-API-SanitizerConfig--81ae03d6b3.md)

> **Evidence:** licensed primary reference, automatically converted from a pinned source. Not a manual study or a tested SMASH implementation. Web-specific syntax must not be pasted into Luau.

## Attribution and scope

Original authors: **MDN contributors**. [Canonical page](https://developer.mozilla.org/en-US/docs/Web/API/Sanitizer/removeAttribute) · [Pinned source](https://github.com/mdn/content/blob/c6a89971a820ca6b76479a7ffc1b32c09aae2415/files/en-us/web/api/sanitizer/removeattribute/index.md) · [Contributor history](https://github.com/mdn/content/commits/c6a89971a820ca6b76479a7ffc1b32c09aae2415/files/en-us/web/api/sanitizer/removeattribute/index.md).

Prose and this converted prose derivative: [CC BY-SA 2.5](https://creativecommons.org/licenses/by-sa/2.5/). Code examples have date-dependent CC0 or MIT terms; [complete upstream license](../Records/MDN-LICENSE.txt). Changes: local navigation, provenance metadata, template fallbacks and linked rather than copied media. Dynamic compatibility tables and executable samples are not bundled.

- page-type: `web-api-instance-method`
- browser-compat: `api.Sanitizer.removeAttribute`

## Reference text

The **`removeAttribute()`** method of the [Sanitizer](Web-API-Sanitizer--f9a4251cd5.md) interface sets an attribute to be removed from all elements when the sanitizer is used.

The method can be used with either an [allow configuration](Web-API-HTML_Sanitizer_API--2edf651734.md) or a [remove configuration](Web-API-HTML_Sanitizer_API--2edf651734.md).
If used with a remove configuration, the specified attribute is added to the `removeAttributes` array.
If used with an allow configuration, the attribute is removed from the `attributes` array (if present).

Note that to allow/disallow attributes only on specific elements use [Sanitizer.allowElement()](Web-API-Sanitizer-allowElement--3e37b9374d.md).

## Syntax

```js-nolint
removeAttribute(attribute)
```

### Parameters

- `attribute`
  - : A string indicating the name of the attribute to be disallowed globally on elements, or an object with the following properties:
    - `name`
      - : A string containing the name of the attribute.
    - `namespace` *[optional]*
      - : A string containing the namespace of the attribute, which defaults to `null`.

### Return value

`true` if the operation changed the configuration to disallow the attribute, and `false` if the attribute was already disallowed.

Note that `false` might be returned if the internal configuration:

- defines a [`removeAttributes`](Web-API-SanitizerConfig--81ae03d6b3.md) array that already contains the specified attribute (and is hence already filtered)
- instead defines an [`attributes`](Web-API-SanitizerConfig--81ae03d6b3.md) array that already omits the attribute (and is hence already disallowed)

## Examples

### How to disallow specific attributes

This example shows how `removeAttribute()` is used to specify that an attribute is should be removed from elements.

```html hidden
<pre id="log"></pre>
```

```css hidden
#log {
  height: 300px;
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

The code first creates a new `Sanitizer` object that initially specifies no attributes or elements.
We then call `removeAttribute()` with the attributes `title` and `mathcolor`.

```js hidden
if ("Sanitizer" in window) {
```

```js
// Create sanitizer that allows
const sanitizer = new Sanitizer({
  removeAttributes: [],
});

// Remove the title attribute
sanitizer.removeAttribute("title");
// Remove the mathcolor attribute
sanitizer.removeAttribute("mathcolor");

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
Note how both attributes are now added to the [`removeAttributes`](Web-API-SanitizerConfig--81ae03d6b3.md) list (these attributes will be removed if present on elements when the sanitizer is used).

[Interactive live sample — open upstream](https://developer.mozilla.org/en-US/docs/Web/API/Sanitizer/removeAttribute)

## Specifications

[Specification links — open upstream](https://developer.mozilla.org/en-US/docs/Web/API/Sanitizer/removeAttribute)

## Browser compatibility

[Browser compatibility table — open upstream](https://developer.mozilla.org/en-US/docs/Web/API/Sanitizer/removeAttribute)
