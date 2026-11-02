---
title: 'MDN — Sanitizer: removeElement() method'
date: '2026-10-24'
tags:
- research
- studio-knowledge
- mdn
type: imported-reference
source_url: https://developer.mozilla.org/en-US/docs/Web/API/Sanitizer/removeElement
source_revision: c6a89971a820ca6b76479a7ffc1b32c09aae2415
source_sha256: ea133abdefa638960a1ab910a0e5c42808e51d34cc6a4b2a4d101940f4b66056
review_status: automatically-converted; not individually manually studied
implementation_status: examples not executed
license: CC-BY-SA-2.5 prose; code terms depend on original date
platform: Web APIs and studio tooling; not Roblox APIs
source_prose_words: 357
---

# MDN — Sanitizer: removeElement() method

Related: [Topic index](INDEX.md) · [Scope and conversion guide](../READ%20ME.md) · [HTML Sanitizer API](Web-API-HTML_Sanitizer_API--2edf651734.md) · [Sanitizer](Web-API-Sanitizer--f9a4251cd5.md) · [SanitizerConfig](Web-API-SanitizerConfig--81ae03d6b3.md) · [`<div>` HTML content division element](../web-html/Web-HTML-Reference-Elements-div--54711d13fa.md) · [`<p>` HTML paragraph element](../web-html/Web-HTML-Reference-Elements-p--efd25df974.md) · [`<script>` HTML script element](../web-html/Web-HTML-Reference-Elements-script--95b9671d49.md)

> **Evidence:** licensed primary reference, automatically converted from a pinned source. Not a manual study or a tested SMASH implementation. Web-specific syntax must not be pasted into Luau.

## Attribution and scope

Original authors: **MDN contributors**. [Canonical page](https://developer.mozilla.org/en-US/docs/Web/API/Sanitizer/removeElement) · [Pinned source](https://github.com/mdn/content/blob/c6a89971a820ca6b76479a7ffc1b32c09aae2415/files/en-us/web/api/sanitizer/removeelement/index.md) · [Contributor history](https://github.com/mdn/content/commits/c6a89971a820ca6b76479a7ffc1b32c09aae2415/files/en-us/web/api/sanitizer/removeelement/index.md).

Prose and this converted prose derivative: [CC BY-SA 2.5](https://creativecommons.org/licenses/by-sa/2.5/). Code examples have date-dependent CC0 or MIT terms; [complete upstream license](../Records/MDN-LICENSE.txt). Changes: local navigation, provenance metadata, template fallbacks and linked rather than copied media. Dynamic compatibility tables and executable samples are not bundled.

- page-type: `web-api-instance-method`
- browser-compat: `api.Sanitizer.removeElement`

## Reference text

The **`removeElement()`** method of the [Sanitizer](Web-API-Sanitizer--f9a4251cd5.md) interface sets the specified element be removed from the output when the sanitizer is used.

The method can be used with either an [allow configuration](Web-API-HTML_Sanitizer_API--2edf651734.md) or a [remove configuration](Web-API-HTML_Sanitizer_API--2edf651734.md).
If used with a remove configuration, the specified element is added to the `removeElements` array.
If used with an allow configuration, the element is removed from the `elements` array (if present).

## Syntax

```js-nolint
removeElement(element)
```

### Parameters

- `element`
  - : A string indicating the name of the element to be disallowed, or an object with the following properties:
    - `name`
      - : A string containing the name of the element.
    - `namespace` *[optional]*
      - : A string containing the namespace of the element.
        The default namespace is `"http://www.w3.org/1999/xhtml"`.

### Return value

`true` if the operation changed the configuration to disallow the element, and `false` if the element was already disallowed.

Note that `false` might be returned if the internal configuration:

- defines an [`elements`](Web-API-SanitizerConfig--81ae03d6b3.md) array and the element is already omitted (it does not need to be removed)
- instead defines the [`removeElements`](Web-API-SanitizerConfig--81ae03d6b3.md) array and the specified element is already present (and is hence already filtered)

## Examples

### How to disallow elements

This example shows how `removeElement()` is used to specify an element to be "disallowed".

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

The code first creates a new `Sanitizer` object that initially allows [div](../web-html/Web-HTML-Reference-Elements-div--54711d13fa.md) and [script](../web-html/Web-HTML-Reference-Elements-script--95b9671d49.md) elements, and that replaces [span](../web-html/Web-HTML-Reference-Elements-span--e51ef2d8e2.md) elements with their child elements.

The code then calls `removeElement()` to add [p](../web-html/Web-HTML-Reference-Elements-p--efd25df974.md), `<script>` and `<span>` elements to the [`removeElements`](Web-API-SanitizerConfig--81ae03d6b3.md) list in the configuration.
Note that adding `<script>` and `<span>` removes the elements from their original lists.

```js hidden
if ("Sanitizer" in window) {
```

```js
// Create sanitizer using SanitizerConfig
const sanitizer = new Sanitizer({
  elements: ["div", "script"],
  replaceWithChildrenElements: ["span"],
});

// Disallow the <p> element
sanitizer.removeElement("p");

// Disallow the <script> element
sanitizer.removeElement("script");
// Disallow the <span> element
sanitizer.removeElement("span");

// Log the sanitizer configuration
let sanitizerConfig = sanitizer.get();
log(JSON.stringify(sanitizerConfig, null, 2));
```

```js hidden
} else {
  log("The HTML Sanitizer API is NOT supported in this browser.");
}
```

> [!NOTE]
> This configuration is provided for demonstration only.
> Sanitizer configurations should include either just the allowed elements ([`elements`](Web-API-SanitizerConfig--81ae03d6b3.md)) or just the disallowed elements ([`removeElements`](Web-API-SanitizerConfig--81ae03d6b3.md)), but not both.
> In this case only the `<div>` element is allowed and all other elements will be removed from the input: so the removed elements have no effect.

#### Results

The final configuration is logged below.

[Interactive live sample — open upstream](https://developer.mozilla.org/en-US/docs/Web/API/Sanitizer/removeElement)

## Specifications

[Specification links — open upstream](https://developer.mozilla.org/en-US/docs/Web/API/Sanitizer/removeElement)

## Browser compatibility

[Browser compatibility table — open upstream](https://developer.mozilla.org/en-US/docs/Web/API/Sanitizer/removeElement)
