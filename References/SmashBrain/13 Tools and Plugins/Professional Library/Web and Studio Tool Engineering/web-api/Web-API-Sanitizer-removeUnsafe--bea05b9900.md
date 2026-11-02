---
title: 'MDN — Sanitizer: removeUnsafe() method'
date: '2026-10-24'
tags:
- research
- studio-knowledge
- mdn
type: imported-reference
source_url: https://developer.mozilla.org/en-US/docs/Web/API/Sanitizer/removeUnsafe
source_revision: c6a89971a820ca6b76479a7ffc1b32c09aae2415
source_sha256: fd37b1ba061f79f5a74bb4a750bb5c9d82b272f2474d4cfc7308eb6e41e245e1
review_status: automatically-converted; not individually manually studied
implementation_status: examples not executed
license: CC-BY-SA-2.5 prose; code terms depend on original date
platform: Web APIs and studio tooling; not Roblox APIs
source_prose_words: 284
---

# MDN — Sanitizer: removeUnsafe() method

Related: [Topic index](INDEX.md) · [Scope and conversion guide](../READ%20ME.md) · [Element: setHTML() method](Web-API-Element-setHTML--1c33afa742.md) · [Sanitizer](Web-API-Sanitizer--f9a4251cd5.md) · [ShadowRoot: setHTML() method](Web-API-ShadowRoot-setHTML--f0f65b67e5.md) · [`<base>` HTML document base URL element](../web-html/Web-HTML-Reference-Elements-base--1ad2123a63.md) · [`<embed>` HTML embed external content element](../web-html/Web-HTML-Reference-Elements-embed--65e5a5bb9b.md) · [`<iframe>` HTML inline frame element](../web-html/Web-HTML-Reference-Elements-iframe--10294105bd.md)

> **Evidence:** licensed primary reference, automatically converted from a pinned source. Not a manual study or a tested SMASH implementation. Web-specific syntax must not be pasted into Luau.

## Attribution and scope

Original authors: **MDN contributors**. [Canonical page](https://developer.mozilla.org/en-US/docs/Web/API/Sanitizer/removeUnsafe) · [Pinned source](https://github.com/mdn/content/blob/c6a89971a820ca6b76479a7ffc1b32c09aae2415/files/en-us/web/api/sanitizer/removeunsafe/index.md) · [Contributor history](https://github.com/mdn/content/commits/c6a89971a820ca6b76479a7ffc1b32c09aae2415/files/en-us/web/api/sanitizer/removeunsafe/index.md).

Prose and this converted prose derivative: [CC BY-SA 2.5](https://creativecommons.org/licenses/by-sa/2.5/). Code examples have date-dependent CC0 or MIT terms; [complete upstream license](../Records/MDN-LICENSE.txt). Changes: local navigation, provenance metadata, template fallbacks and linked rather than copied media. Dynamic compatibility tables and executable samples are not bundled.

- page-type: `web-api-instance-method`
- browser-compat: `api.Sanitizer.removeUnsafe`

## Reference text

The **`removeUnsafe()`** method of the [Sanitizer](Web-API-Sanitizer--f9a4251cd5.md) interface configures the sanitizer so that it will remove all elements and attributes that are considered XSS-unsafe by the browser.

The method can be called to make any `Sanitizer` XSS-safe.

## Syntax

```js-nolint
removeUnsafe()
```

### Parameters

None.

### Return value

`true` if the operation removed any elements, attributes, or event handler content attributes that are considered XSS-unsafe, and `false` if no elements or attributes were removed.

## Description

The **`removeUnsafe()`** method configures the sanitizer so that it will remove all elements and attributes that are considered XSS-unsafe by the browser.
This includes the elements [base](../web-html/Web-HTML-Reference-Elements-base--1ad2123a63.md), [embed](../web-html/Web-HTML-Reference-Elements-embed--65e5a5bb9b.md), [frame](https://developer.mozilla.org/en-US/docs/Web/HTML/Reference/Elements/frame), [iframe](../web-html/Web-HTML-Reference-Elements-iframe--10294105bd.md), [object](../web-html/Web-HTML-Reference-Elements-object--5b33bf4c84.md), [script](../web-html/Web-HTML-Reference-Elements-script--95b9671d49.md), and [use](../web-svg/Web-SVG-Reference-Element-use--b16e1da4ab.md), and the event handler content attributes such as `onafterprint`, `onbeforeinput`, and so on.

Note that if you're using the sanitizer with one of the "safe" HTML setters, such as [Element.setHTML()](Web-API-Element-setHTML--1c33afa742.md) and [ShadowRoot.setHTML()](Web-API-ShadowRoot-setHTML--f0f65b67e5.md), you do not need to call this method to make the sanitizer safe.
When used in these setters the same elements and attributes are removed from the input, without modifying the `Sanitizer` instance that is passed.

## Examples

### Basic usage

The following code shows how `removeUnsafe()` is used.

```js
// Create sanitizer.
const sanitizer = new Sanitizer(/* Some configuration */);

// Make the configuration XSS-safe
sanitizer.removeUnsafe();
```

### Making a sanitizer configuration safe

This example demonstrates how calling `removeUnsafe()` makes the sanitizer configuration XSS-safe.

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
  logElement.textContent += text;
}
```

#### JavaScript

The code first creates a new `Sanitizer` object that allows the safe element [p](../web-html/Web-HTML-Reference-Elements-p--efd25df974.md), the unsafe elements [script](../web-html/Web-HTML-Reference-Elements-script--95b9671d49.md) and [iframe](../web-html/Web-HTML-Reference-Elements-iframe--10294105bd.md), and the unsafe `onwebkitanimationend` event handler attribute.

The code then calls `removeUnsafe()` on the sanitizer and logs its configuration.

```js hidden
if ("Sanitizer" in window) {
```

```js
// Create sanitizer that allows
const sanitizer = new Sanitizer({
  elements: ["p", "script"],
  attributes: ["onwebkitanimationend"],
  replaceWithChildrenElements: ["iframe"],
});

// Make the sanitizer safe!
sanitizer.removeUnsafe();

// Log the sanitizer configuration
const sanitizerConfig = sanitizer.get();
log(JSON.stringify(sanitizerConfig, null, 2));
```

```js hidden
} else {
  log("The HTML Sanitizer API is NOT supported in this browser.");
}
```

#### Results

The resulting configuration is shown below.
Note how the unsafe elements and attributes have been removed from the "allow" lists to the corresponding "remove" lists.
In this case we still have [p](../web-html/Web-HTML-Reference-Elements-p--efd25df974.md) in the allowed elements, so only `<p>` elements in the input will be imported when the sanitizer is used.

[Interactive live sample — open upstream](https://developer.mozilla.org/en-US/docs/Web/API/Sanitizer/removeUnsafe)

## Specifications

[Specification links — open upstream](https://developer.mozilla.org/en-US/docs/Web/API/Sanitizer/removeUnsafe)

## Browser compatibility

[Browser compatibility table — open upstream](https://developer.mozilla.org/en-US/docs/Web/API/Sanitizer/removeUnsafe)
