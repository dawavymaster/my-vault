---
title: 'MDN — Sanitizer: Sanitizer() constructor'
date: '2026-10-24'
tags:
- research
- studio-knowledge
- mdn
type: imported-reference
source_url: https://developer.mozilla.org/en-US/docs/Web/API/Sanitizer/Sanitizer
source_revision: c6a89971a820ca6b76479a7ffc1b32c09aae2415
source_sha256: 29e03c01d74c1f521970b16cfcac76b8a0fd8a4bb170489fa69dbd09cf6e5e0e
review_status: automatically-converted; not individually manually studied
implementation_status: examples not executed
license: CC-BY-SA-2.5 prose; code terms depend on original date
platform: Web APIs and studio tooling; not Roblox APIs
source_prose_words: 599
---

# MDN — Sanitizer: Sanitizer() constructor

Related: [Topic index](INDEX.md) · [Scope and conversion guide](../READ%20ME.md) · [Element: setHTML() method](Web-API-Element-setHTML--1c33afa742.md) · [HTML Sanitizer API](Web-API-HTML_Sanitizer_API--2edf651734.md) · [Default sanitizer configuration](Web-API-HTML_Sanitizer_API-Default_sanitizer_configuration--ee59f70271.md) · [Sanitizer](Web-API-Sanitizer--f9a4251cd5.md) · [Sanitizer: allowAttribute() method](Web-API-Sanitizer-allowAttribute--67c8164209.md) · [SanitizerConfig](Web-API-SanitizerConfig--81ae03d6b3.md)

> **Evidence:** licensed primary reference, automatically converted from a pinned source. Not a manual study or a tested SMASH implementation. Web-specific syntax must not be pasted into Luau.

## Attribution and scope

Original authors: **MDN contributors**. [Canonical page](https://developer.mozilla.org/en-US/docs/Web/API/Sanitizer/Sanitizer) · [Pinned source](https://github.com/mdn/content/blob/c6a89971a820ca6b76479a7ffc1b32c09aae2415/files/en-us/web/api/sanitizer/sanitizer/index.md) · [Contributor history](https://github.com/mdn/content/commits/c6a89971a820ca6b76479a7ffc1b32c09aae2415/files/en-us/web/api/sanitizer/sanitizer/index.md).

Prose and this converted prose derivative: [CC BY-SA 2.5](https://creativecommons.org/licenses/by-sa/2.5/). Code examples have date-dependent CC0 or MIT terms; [complete upstream license](../Records/MDN-LICENSE.txt). Changes: local navigation, provenance metadata, template fallbacks and linked rather than copied media. Dynamic compatibility tables and executable samples are not bundled.

- page-type: `web-api-constructor`
- browser-compat: `api.Sanitizer.Sanitizer`

## Reference text

The **`Sanitizer()`** constructor creates a new [Sanitizer](Web-API-Sanitizer--f9a4251cd5.md) object, which can be used to filter unwanted elements and attributes from HTML or documents before they are inserted/parsed into the DOM.

## Syntax

```js-nolint
new Sanitizer()
new Sanitizer(configuration)
```

### Parameters

- `configuration` *[optional]*
  - : A [SanitizerConfig](Web-API-SanitizerConfig--81ae03d6b3.md) defining a [valid configuration](Web-API-SanitizerConfig--81ae03d6b3.md), or the string `"default"` to indicate the [default sanitizer configuration](Web-API-HTML_Sanitizer_API-Default_sanitizer_configuration--ee59f70271.md).
    The "empty configuration" (`{}`) can also be passed, and results in a [remove configuration](Web-API-HTML_Sanitizer_API--2edf651734.md) with empty arrays.

    If omitted, the constructor returns a `Sanitizer` with the default configuration.

### Returns

An instance of the [Sanitizer](Web-API-Sanitizer--f9a4251cd5.md) object.

### Exceptions

- [TypeError](../web-javascript/Web-JavaScript-Reference-Global_Objects-TypeError--6d994e6ace.md)
  - : The `configuration` parameter is passed one of the following:
    - a [SanitizerConfig](Web-API-SanitizerConfig--81ae03d6b3.md) that isn't a valid configuration.
      For example, a configuration that includes both "allowed" and "removed" configuration settings.
    - a string that does not have the value `"default"`.

## Description

The constructor creates a new [Sanitizer](Web-API-Sanitizer--f9a4251cd5.md) object, which can be used to filter unwanted elements and attributes from HTML or documents before they are inserted/parsed into the DOM.

The [default sanitizer configuration](Web-API-HTML_Sanitizer_API-Default_sanitizer_configuration--ee59f70271.md) is an [allow sanitizer](Web-API-HTML_Sanitizer_API--2edf651734.md) that omits XSS-unsafe elements and attributes, along with other elements and attributes that can potentially be used in other attacks, such as clickjacking and spoofing.
This configuration is suitable for the majority of sanitization use cases.
It is created if `"default"` or no object is passed to the constructor.

The constructor can be passed a [SanitizerConfig](Web-API-SanitizerConfig--81ae03d6b3.md) with a [valid configuration](Web-API-SanitizerConfig--81ae03d6b3.md) to customize the sanitizer behavior.

A valid configuration can specify either `elements` or `removeElements` arrays (but not both) and either the `attributes` or `removeAttributes` arrays (but not both).
In most cases it does not matter which of these arrays you use because, for example, the [allowAttribute()](Web-API-Sanitizer-allowAttribute--67c8164209.md) method can implement the same behavior by adding the attribute to the `attributes` array or by removing it from the `removeAttributes` array.
The main thing to note is that if you have a configuration with `removeElements` then you cannot have per-element attributes, as these must be defined on the `elements` array.

## Examples

### Creating the default sanitizer

This example shows how you can create the default `Sanitizer` and logs the resulting configuration object.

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

#### JavaScript

The code first tests whether the `Sanitizer` interface is supported.
It then creates the default `Sanitizer`, passing no options, and then gets and logs the configuration.

```js hidden
const logElement = document.querySelector("#log");
function log(text) {
  logElement.textContent = text;
}
```

```js hidden
if ("Sanitizer" in window) {
```

```js
// Create default sanitizer
const sanitizer = new Sanitizer();

// Get and log the (default) configuration
const defaultConfig = sanitizer.get();
log(JSON.stringify(defaultConfig, null, 2));
```

```js hidden
} else {
  log("The HTML Sanitizer API is NOT supported in this browser.");
}
```

#### Results

The output is logged below.
Note that the default configuration is an allow configuration, having both `elements` and `attributes` arrays that contain the elements that are allowed when the sanitizer is used.

[Interactive live sample — open upstream](https://developer.mozilla.org/en-US/docs/Web/API/Sanitizer/Sanitizer)

### Creating a `Sanitizer` and using it with `setHTML()`

This example shows how you might create and use a custom sanitizer in a safe HTML DOM insertion method.

#### HTML

Here we define two [pre](../web-html/Web-HTML-Reference-Elements-pre--104b655c5c.md) elements in which we'll display both the sanitized and unsanitized HTML.

```html
<pre id="unmodified"></pre>
<pre id="setHTML"></pre>
```

```html hidden
<pre id="log"></pre>
```

```css hidden
#log {
  height: 430px;
  overflow: scroll;
  padding: 0.5rem;
  border: 1px solid black;
}
```

#### JavaScript

```js hidden
const logElement = document.querySelector("#log");
function log(text) {
  logElement.textContent = text;
}
```

The following code tests whether the `Sanitizer` interface is supported.
It then defines a string of "unsafe HTML", which contains bot safe elements, such as [p](../web-html/Web-HTML-Reference-Elements-p--efd25df974.md) and [span](../web-html/Web-HTML-Reference-Elements-span--e51ef2d8e2.md), and XSS-unsafe elements such as [script](../web-html/Web-HTML-Reference-Elements-script--95b9671d49.md)

We then create a `Sanitizer` object with a [SanitizerConfig](Web-API-SanitizerConfig--81ae03d6b3.md) that allows the HTML elements: [div](../web-html/Web-HTML-Reference-Elements-div--54711d13fa.md), [p](../web-html/Web-HTML-Reference-Elements-p--efd25df974.md), [span](../web-html/Web-HTML-Reference-Elements-span--e51ef2d8e2.md), and [script](../web-html/Web-HTML-Reference-Elements-script--95b9671d49.md).
The sanitizer is used with the unsafe string in [Element.setHTML()](Web-API-Element-setHTML--1c33afa742.md).
Both the original and sanitized strings are displayed as text nodes.

```js hidden
if ("Sanitizer" in window) {
```

```js
// Define unsafe string of HTML
const unsafeHTMLString = `
  <div>
    <p>This is a paragraph. <span onclick="alert('You clicked the span!')">Click me</span></p>
    <script src="path/to/amodule.js" type="module"
  </div>
`;

// Set unsafe string as a text node of first element
const unmodifiedElement = document.querySelector("#unmodified");
unmodifiedElement.innerText = unsafeHTMLString;

// Create sanitizer using a SanitizerConfig that allows script (and other elements)
const sanitizer = new Sanitizer({ elements: ["div", "p", "span", "script"] });

// Use the sanitizer to set the HTML of the second element using the safe method
const setHTMLElement = document.querySelector("#setHTML");
setHTMLElement.setHTML(unsafeHTMLString, { sanitizer });

// Get that HTML and set it back to the element as a text node
// (so we can see the elements)
setHTMLElement.innerText = setHTMLElement.innerHTML;

// Log the configuration
const sanitizerConfig = sanitizer.get();
log(JSON.stringify(sanitizerConfig, null, 2));
```

```js hidden
} else {
  log("The HTML Sanitizer API is NOT supported in this browser.");
}
```

#### Results

The original string and sanitized HTML that was parsed into the DOM are shown below.
Note that even though the sanitizer allows `<script>` elements, these are stripped out of the injected HTML when using [Element.setHTML()](Web-API-Element-setHTML--1c33afa742.md).
Also note that the configuration includes both the names of the elements and their namespaces.

[Interactive live sample — open upstream](https://developer.mozilla.org/en-US/docs/Web/API/Sanitizer/Sanitizer)

## Specifications

[Specification links — open upstream](https://developer.mozilla.org/en-US/docs/Web/API/Sanitizer/Sanitizer)

## Browser compatibility

[Browser compatibility table — open upstream](https://developer.mozilla.org/en-US/docs/Web/API/Sanitizer/Sanitizer)
