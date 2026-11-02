---
title: 'MDN — Sanitizer: allowElement() method'
date: '2026-10-24'
tags:
- research
- studio-knowledge
- mdn
type: imported-reference
source_url: https://developer.mozilla.org/en-US/docs/Web/API/Sanitizer/allowElement
source_revision: c6a89971a820ca6b76479a7ffc1b32c09aae2415
source_sha256: d03c8ebef05d839a2dcd2f25bf6dad6d08ed13bb261a35ccac6a5309112ecc5d
review_status: automatically-converted; not individually manually studied
implementation_status: examples not executed
license: CC-BY-SA-2.5 prose; code terms depend on original date
platform: Web APIs and studio tooling; not Roblox APIs
source_prose_words: 953
---

# MDN — Sanitizer: allowElement() method

Related: [Topic index](INDEX.md) · [Scope and conversion guide](../READ%20ME.md) · [HTML Sanitizer API](Web-API-HTML_Sanitizer_API--2edf651734.md) · [Sanitizer](Web-API-Sanitizer--f9a4251cd5.md) · [SanitizerConfig](Web-API-SanitizerConfig--81ae03d6b3.md) · [`<b>` HTML bring attention to element](../web-html/Web-HTML-Reference-Elements-b--2011e44237.md) · [`<div>` HTML content division element](../web-html/Web-HTML-Reference-Elements-div--54711d13fa.md) · [`<p>` HTML paragraph element](../web-html/Web-HTML-Reference-Elements-p--efd25df974.md)

> **Evidence:** licensed primary reference, automatically converted from a pinned source. Not a manual study or a tested SMASH implementation. Web-specific syntax must not be pasted into Luau.

## Attribution and scope

Original authors: **MDN contributors**. [Canonical page](https://developer.mozilla.org/en-US/docs/Web/API/Sanitizer/allowElement) · [Pinned source](https://github.com/mdn/content/blob/c6a89971a820ca6b76479a7ffc1b32c09aae2415/files/en-us/web/api/sanitizer/allowelement/index.md) · [Contributor history](https://github.com/mdn/content/commits/c6a89971a820ca6b76479a7ffc1b32c09aae2415/files/en-us/web/api/sanitizer/allowelement/index.md).

Prose and this converted prose derivative: [CC BY-SA 2.5](https://creativecommons.org/licenses/by-sa/2.5/). Code examples have date-dependent CC0 or MIT terms; [complete upstream license](../Records/MDN-LICENSE.txt). Changes: local navigation, provenance metadata, template fallbacks and linked rather than copied media. Dynamic compatibility tables and executable samples are not bundled.

- page-type: `web-api-instance-method`
- browser-compat: `api.Sanitizer.allowElement`

## Reference text

The **`allowElement()`** method of the [Sanitizer](Web-API-Sanitizer--f9a4251cd5.md) interface sets that the specified element is allowed in the output when the sanitizer is used.

It can also be used to specify per-element attribute allow or remove arrays on `Sanitizer` instances with an [allow configuration](Web-API-HTML_Sanitizer_API--2edf651734.md).

## Syntax

```js-nolint
allowElement(element)
```

### Parameters

- `element`
  - : A string indicating the name of the allowed element, or an object with the following properties:
    - `name`
      - : A string containing the name of the element.
    - `namespace` *[optional]*
      - : A string containing the namespace of the element.
        The default namespace is `"http://www.w3.org/1999/xhtml"`.
    - `attributes` *[optional]*
      - : An array indicating the attributes to allow on this (allowed) element when sanitizing HTML.

        Each attribute can be specified by name (a string), or as an object with the following properties:
        - `name`
          - : A string containing the name of the attribute.
        - `namespace` *[optional]*
          - : A string containing the namespace of the attribute, which defaults to `null`.

    - `removeAttributes` *[optional]*
      - : An array indicating the attributes to remove on this (allowed) element when sanitizing HTML.

        Each attribute can be specified by name (a string), or as an object with the following properties:
        - `name`
          - : A string containing the name of the attribute.
        - `namespace` *[optional]*
          - : A string containing the namespace of the attribute, which defaults to `null`.

### Return value

`true` if the operation changed the configuration to allow the element, and `false` if the configuration was not changed (usually because the element was already allowed, but potentially because the change could not be made).

Note that `false` might be returned if the internal configuration:

- defines the [`elements`](Web-API-SanitizerConfig--81ae03d6b3.md) array and the element is already present (it does not need to be added again).
- defines the [`removeElements`](Web-API-SanitizerConfig--81ae03d6b3.md) array and the specified element is not present (and is hence already not filtered).
- defines the [`removeElements`](Web-API-SanitizerConfig--81ae03d6b3.md) array and attempts to allow an element with per-element attributes.
  This operation is not supported because in a [valid configuration](Web-API-SanitizerConfig--81ae03d6b3.md) you can't have both `removeElements` and `elements` arrays, and per-element attributes are added in the `elements` array.
  The call won't change the configuration and will generate a console warning.

## Description

The `allowElement()` method sets that the specified element is allowed in the output when the sanitizer is used.

The method can be used with either an [allow configuration](Web-API-HTML_Sanitizer_API--2edf651734.md) or a [remove configuration](Web-API-HTML_Sanitizer_API--2edf651734.md).
If used with an allow configuration, the specified element is added to the `elements` array.
If used with a remove configuration, the element is removed from the `removeElements` array (if present).
If present, it would also be removed from the [`replaceWithChildrenElements`](Web-API-SanitizerConfig--81ae03d6b3.md) array.

For example, the following code creates an allow `Sanitizer` that allows [span](../web-html/Web-HTML-Reference-Elements-span--e51ef2d8e2.md) elements and then calls `allowElement()` to additionally allow [b](../web-html/Web-HTML-Reference-Elements-b--2011e44237.md) elements.

```js
const sanitizer = new Sanitizer({ elements: ["span"] });
sanitizer.allowElement("b");
```

When using a `Sanitizer` with an allow configuration you can also use the method to specify attributes to be allowed or disallowed on elements of that type.
For example, the following code first creates an allow sanitizer configuration by specifying the `elements` array (creating a `Sanitizer` with an empty object or no configuration object would also result in an "allow configuration").
It then calls `allowElement()` to allow `div` elements, to allow the `class` attribute on `<div>` elements, and to remove the `lang` attribute on `<div>` elements.

```js
const sanitizer = new Sanitizer({ elements: ["span"] });
sanitizer.allowElement({
  name: "div",
  attributes: ["class"],
  removeAttributes: ["lang"],
});
```

If you need both per-element add-attribute and remove-attribute arrays as shown above, they must be added in a single call to this method.
If you were to do this in two calls the second call would replace the element definition added in the first call.

When using a `Sanitizer` with a [remove configuration](Web-API-HTML_Sanitizer_API--2edf651734.md), similar code to add per-element attribute allow or remove arrays will generate a console warning and return `false`.
This is because internally the sanitizer doesn't have the `elements` array required to specify per-element attributes and won't change the configuration.

```js example-bad
// Define Sanitizer with a remove configuration
// by specifying removeElements in the configuration
const sanitizer = new Sanitizer({ removeElements: [] });
// Returns false and raises a console warning
sanitizer.allowElement({
  name: "div",
  attributes: ["class"],
  removeAttributes: ["lang"],
});
```

## Examples

### How to allow elements

This example shows how `allowElement()` is used to add an element to the sanitizer's [`elements` configuration](Web-API-SanitizerConfig--81ae03d6b3.md) (the list of allowed elements).

```html hidden
<pre id="log"></pre>
```

```css hidden
#log {
  height: 400px;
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

The code first creates a new `Sanitizer` object that initially allows [div](../web-html/Web-HTML-Reference-Elements-div--54711d13fa.md) and [script](../web-html/Web-HTML-Reference-Elements-script--95b9671d49.md) elements.
It then calls `allowElement()` to add a [p](../web-html/Web-HTML-Reference-Elements-p--efd25df974.md) element specified as a string parameter, and then again to add a [span](../web-html/Web-HTML-Reference-Elements-span--e51ef2d8e2.md) element specified as an object.
We then get and log the configuration.

```js hidden
if ("Sanitizer" in window) {
```

```js
// Create sanitizer using SanitizerConfig
const sanitizer = new Sanitizer({
  elements: ["div", "script"],
});

// Allow <p> specifying a string
sanitizer.allowElement("p");

// Allow <span> specifying an object
sanitizer.allowElement({ name: "span" });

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
This includes the original elements (`<div>` and `<script>`) and the two added with `allowElement()` (`<p>` and `<span>`).

[Interactive live sample — open upstream](https://developer.mozilla.org/en-US/docs/Web/API/Sanitizer/allowElement)

### Allowing elements that are already allowed or removed

This example shows the effect of using `allowElement()` to add elements that are already allowed, or that are in the configuration as "to be removed".

```html hidden
<pre id="log"></pre>
```

```css hidden
#log {
  height: 400px;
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

The code first creates a new `Sanitizer` object that initially allows [div](../web-html/Web-HTML-Reference-Elements-div--54711d13fa.md) elements (removing attributes other than `id`) and also replaced [span](../web-html/Web-HTML-Reference-Elements-span--e51ef2d8e2.md) elements with any child elements.

It then calls `allowElement()`, firstly to add a [div](../web-html/Web-HTML-Reference-Elements-div--54711d13fa.md) element that removes `style` attributes.
Since the `<div>` element is already allowed, it is removed from the [`elements` configuration](Web-API-SanitizerConfig--81ae03d6b3.md) and the `<div>` element definition is appended.

A [span](../web-html/Web-HTML-Reference-Elements-span--e51ef2d8e2.md) element is then added to the allow list, which removes it from the [`replaceWithChildrenElements` configuration list](Web-API-SanitizerConfig--81ae03d6b3.md).

```js hidden
if ("Sanitizer" in window) {
```

```js
// Create sanitizer using SanitizerConfig
const sanitizer = new Sanitizer({
  elements: [{ name: "div", attributes: [{ name: "id" }] }],
  replaceWithChildrenElements: ["span"],
});

// Allow <div> elements.
// Allow id elements but strip their style attributes
sanitizer.allowElement({
  name: "div",
  removeAttributes: ["style"],
});

// Allow <span> elements
sanitizer.allowElement("span");

let sanitizerConfig = sanitizer.get();
log(JSON.stringify(sanitizerConfig, null, 2));
```

```js hidden
} else {
  log("The HTML Sanitizer API is NOT supported in this browser.");
}
```

#### Results

The final configuration is logged, and is shown below.
From the log we can see that the original filter for the `<div>` element has been removed and the new definition appended to the `elements` list.
Adding the `<span>` element to the `elements` list has removed it from the `replaceWithChildrenElements` list.

[Interactive live sample — open upstream](https://developer.mozilla.org/en-US/docs/Web/API/Sanitizer/allowElement)

## Specifications

[Specification links — open upstream](https://developer.mozilla.org/en-US/docs/Web/API/Sanitizer/allowElement)

## Browser compatibility

[Browser compatibility table — open upstream](https://developer.mozilla.org/en-US/docs/Web/API/Sanitizer/allowElement)
