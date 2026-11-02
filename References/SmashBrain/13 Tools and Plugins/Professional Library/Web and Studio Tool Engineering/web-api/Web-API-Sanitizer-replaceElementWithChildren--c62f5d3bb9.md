---
title: 'MDN — Sanitizer: replaceElementWithChildren() method'
date: '2026-10-24'
tags:
- research
- studio-knowledge
- mdn
type: imported-reference
source_url: https://developer.mozilla.org/en-US/docs/Web/API/Sanitizer/replaceElementWithChildren
source_revision: c6a89971a820ca6b76479a7ffc1b32c09aae2415
source_sha256: 790f96aae7c6a0dd23bbc1fe751ee98fe8b004787a9574d195d9da74a724d967
review_status: automatically-converted; not individually manually studied
implementation_status: examples not executed
license: CC-BY-SA-2.5 prose; code terms depend on original date
platform: Web APIs and studio tooling; not Roblox APIs
source_prose_words: 363
---

# MDN — Sanitizer: replaceElementWithChildren() method

Related: [Topic index](INDEX.md) · [Scope and conversion guide](../READ%20ME.md) · [Element: setHTML() method](Web-API-Element-setHTML--1c33afa742.md) · [Sanitizer](Web-API-Sanitizer--f9a4251cd5.md) · [`<em>` HTML emphasis element](../web-html/Web-HTML-Reference-Elements-em--dea393b1c3.md) · [`<html>` HTML document root element](../web-html/Web-HTML-Reference-Elements-html--8e0215d858.md) · [`<p>` HTML paragraph element](../web-html/Web-HTML-Reference-Elements-p--efd25df974.md) · [`<strong>` HTML strong importance element](../web-html/Web-HTML-Reference-Elements-strong--5d2550fe8b.md)

> **Evidence:** licensed primary reference, automatically converted from a pinned source. Not a manual study or a tested SMASH implementation. Web-specific syntax must not be pasted into Luau.

## Attribution and scope

Original authors: **MDN contributors**. [Canonical page](https://developer.mozilla.org/en-US/docs/Web/API/Sanitizer/replaceElementWithChildren) · [Pinned source](https://github.com/mdn/content/blob/c6a89971a820ca6b76479a7ffc1b32c09aae2415/files/en-us/web/api/sanitizer/replaceelementwithchildren/index.md) · [Contributor history](https://github.com/mdn/content/commits/c6a89971a820ca6b76479a7ffc1b32c09aae2415/files/en-us/web/api/sanitizer/replaceelementwithchildren/index.md).

Prose and this converted prose derivative: [CC BY-SA 2.5](https://creativecommons.org/licenses/by-sa/2.5/). Code examples have date-dependent CC0 or MIT terms; [complete upstream license](../Records/MDN-LICENSE.txt). Changes: local navigation, provenance metadata, template fallbacks and linked rather than copied media. Dynamic compatibility tables and executable samples are not bundled.

- page-type: `web-api-instance-method`
- browser-compat: `api.Sanitizer.replaceElementWithChildren`

## Reference text

The **`replaceElementWithChildren()`** method of the [Sanitizer](Web-API-Sanitizer--f9a4251cd5.md) interface sets an element to be replaced by its child HTML elements when the sanitizer is used.
This is primarily used for stripping styles from text.

## Syntax

```js-nolint
replaceElementWithChildren(element)
```

### Parameters

- `element`
  - : A string indicating the name of the element to be replaced, or an object with the following properties:
    - `name`
      - : A string containing the name of the element.
    - `namespace` *[optional]*
      - : A string containing the namespace of the element.
        The default namespace is `"http://www.w3.org/1999/xhtml"`.

### Return value

A boolean value: `true` if the operation updated the `Sanitizer` configuration to replace the element with its children, and `false` otherwise.

The method returns `false` if the sanitizer is already configured to replace the given element, or if the resolved element is [not allowed](#disallowed_replacement_elements).

## Description

The **`replaceElementWithChildren()`** method specifies an element that will be replaced by its child elements and/or text nodes when the sanitizer is used.
This is primarily used for stripping styles from text.

### Disallowed replacement elements

The following elements are not allowed as replacement elements:

- [html](../web-html/Web-HTML-Reference-Elements-html--8e0215d858.md) in the HTML namespace (`http://www.w3.org/1999/xhtml`).
- [svg](../web-svg/Web-SVG-Reference-Element-svg--60b6fdde87.md) in the SVG namespace (`http://www.w3.org/2000/svg`).
- [math](../web-mathml/Web-MathML-Reference-Element-math--38be113c29.md) in the MathML namespace (`http://www.w3.org/1998/Math/MathML`).

All the following method calls return `false` because the `Sanitizer` can't be updated for these elements:

```js
const sanitizer = new Sanitizer();

sanitizer.replaceElementWithChildren("html");
sanitizer.replaceElementWithChildren({ name: "html" });
sanitizer.replaceElementWithChildren({
  name: "html",
  namespace: "http://www.w3.org/1999/xhtml",
});
sanitizer.replaceElementWithChildren({
  name: "svg",
  namespace: "http://www.w3.org/2000/svg",
});
sanitizer.replaceElementWithChildren({
  name: "math",
  namespace: "http://www.w3.org/1998/Math/MathML",
});
```

## Examples

### Basic usage

This example shows the basic usage of the method, configuring a `Sanitizer` that replaces the `<em>` element in inputs with its child content.

```js
// Create sanitizer (in this case the default)
const sanitizer = new Sanitizer();

// Replace <em> elements with their innerHTML
sanitizer.replaceElementWithChildren("em");
```

### How to strip styles from text

This example shows how `replaceElementWithChildren()` can be used to strip styles from text.

```html hidden
<pre id="log"></pre>
```

```css hidden
#log {
  height: 480px;
  overflow: scroll;
  padding: 0.5rem;
  border: 1px solid black;
}
```

```js hidden
const logElement = document.querySelector("#log");
function log(text) {
  logElement.textContent += text;
}
```

#### JavaScript

The code first creates a new `Sanitizer` object that initially allows [p](../web-html/Web-HTML-Reference-Elements-p--efd25df974.md), [em](../web-html/Web-HTML-Reference-Elements-em--dea393b1c3.md), and [strong](../web-html/Web-HTML-Reference-Elements-strong--5d2550fe8b.md) elements.
We then call `replaceElementWithChildren()` on the sanitizer specifying that `<strong>` elements should be replaced.

The code defines a string that has `<strong>` elements and uses [Element.setHTML()](Web-API-Element-setHTML--1c33afa742.md) with the sanitizer to inject the string.
The original string, the sanitized HTML from the element, and the sanitizer are logged.

```js hidden
if ("Sanitizer" in window) {
```

```js
// Create sanitizer using SanitizerConfig
const sanitizer = new Sanitizer({
  elements: ["p", "em", "strong"],
});

// Replace the <strong> element
sanitizer.replaceElementWithChildren("strong");

const unsanitizedString = `<p>This is a with <strong>important</strong> text <em>highlighted</em>.</p>`;
log(`unsanitizedHTMLString:\n ${unsanitizedString}`);

// Create a <div> element
const divElement = document.createElement("div");

divElement.setHTML(unsanitizedString, { sanitizer });
log(`\n\nsanitizedHTML:\n ${divElement.innerHTML}`);

// Log the sanitizer configuration
const sanitizerConfig = sanitizer.get();
log(`\n\nsanitizerConfig:\n ${JSON.stringify(sanitizerConfig, null, 2)}`);
```

```js hidden
} else {
  log("The HTML Sanitizer API is NOT supported in this browser.");
}
```

#### Results

The original unsanitized HTML string, the sanitized string from the element, and the sanitizer are logged below.
Note that the `<strong>` styling is stripped from the text, but the `<em>` element is not.
Note also that the `<strong>` element was originally in the `elements` list in the configuration, but was removed when it was added to the `replaceWithChildrenElements` list.

[Interactive live sample — open upstream](https://developer.mozilla.org/en-US/docs/Web/API/Sanitizer/replaceElementWithChildren)

## Specifications

[Specification links — open upstream](https://developer.mozilla.org/en-US/docs/Web/API/Sanitizer/replaceElementWithChildren)

## Browser compatibility

[Browser compatibility table — open upstream](https://developer.mozilla.org/en-US/docs/Web/API/Sanitizer/replaceElementWithChildren)
