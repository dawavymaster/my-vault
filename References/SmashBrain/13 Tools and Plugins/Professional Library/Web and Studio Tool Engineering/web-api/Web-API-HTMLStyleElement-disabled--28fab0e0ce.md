---
title: 'MDN — HTMLStyleElement: disabled property'
date: '2026-10-24'
tags:
- research
- studio-knowledge
- mdn
type: imported-reference
source_url: https://developer.mozilla.org/en-US/docs/Web/API/HTMLStyleElement/disabled
source_revision: c6a89971a820ca6b76479a7ffc1b32c09aae2415
source_sha256: ff02fcf2434b51eff4fec2811d4371c5bb4f3abf97a0ac71c59e587b7706665e
review_status: automatically-converted; not individually manually studied
implementation_status: examples not executed
license: CC-BY-SA-2.5 prose; code terms depend on original date
platform: Web APIs and studio tooling; not Roblox APIs
source_prose_words: 447
---

# MDN — HTMLStyleElement: disabled property

Related: [Topic index](INDEX.md) · [Scope and conversion guide](../READ%20ME.md) · [Document: createElement() method](Web-API-Document-createElement--9564d3a467.md) · [SVGStyleElement: disabled property](Web-API-SVGStyleElement-disabled--789c9e145a.md) · [`<style>` HTML style information element](../web-html/Web-HTML-Reference-Elements-style--95c6887f65.md)

> **Evidence:** licensed primary reference, automatically converted from a pinned source. Not a manual study or a tested SMASH implementation. Web-specific syntax must not be pasted into Luau.

## Attribution and scope

Original authors: **MDN contributors**. [Canonical page](https://developer.mozilla.org/en-US/docs/Web/API/HTMLStyleElement/disabled) · [Pinned source](https://github.com/mdn/content/blob/c6a89971a820ca6b76479a7ffc1b32c09aae2415/files/en-us/web/api/htmlstyleelement/disabled/index.md) · [Contributor history](https://github.com/mdn/content/commits/c6a89971a820ca6b76479a7ffc1b32c09aae2415/files/en-us/web/api/htmlstyleelement/disabled/index.md).

Prose and this converted prose derivative: [CC BY-SA 2.5](https://creativecommons.org/licenses/by-sa/2.5/). Code examples have date-dependent CC0 or MIT terms; [complete upstream license](../Records/MDN-LICENSE.txt). Changes: local navigation, provenance metadata, template fallbacks and linked rather than copied media. Dynamic compatibility tables and executable samples are not bundled.

- page-type: `web-api-instance-property`
- browser-compat: `api.HTMLStyleElement.disabled`

## Reference text

The **`HTMLStyleElement.disabled`** property can be used to get and set whether the stylesheet is disabled (`true`) or not (`false`).

Note that there is no corresponding `disabled` attribute on the [HTML `<style>` element](../web-html/Web-HTML-Reference-Elements-style--95c6887f65.md).

## Value

Returns `true` if the stylesheet is disabled, or there is no associated stylesheet; otherwise `false`.
The value is `false` by default (if there is an associated stylesheet).

The property can be used to enable or disable an associated stylesheet.
Setting the property to `true` when there is no associated stylesheet has no effect.

## Examples

### Disabling an inline style

This example demonstrates programmatically setting the disabled property on a style that was defined in the HTML using the [HTML `<style>` element](../web-html/Web-HTML-Reference-Elements-style--95c6887f65.md).
Note that you can also access any/all stylesheets in the document using [`Document.styleSheets`](https://developer.mozilla.org/en-US/docs/Web/API/Document/styleSheets).

#### HTML

The HTML contains an HTML [`<style>`](../web-html/Web-HTML-Reference-Elements-style--95c6887f65.md) element that makes paragraph elements blue, a paragraph element, and a button that will be used to enable and disable the style.

```html
<button>Enable</button>
<style id="InlineStyle">
  p {
    color: blue;
  }
</style>
<p>Text is black when style is disabled; blue when enabled.</p>
<p></p>
```

#### JavaScript

The code below gets the `style` element using its id, and then sets it as disabled.
As the style already exists, as it is defined in the SVG, this should succeed.

```js
const style = document.getElementById("InlineStyle");
style.disabled = true;
```

We then add an event handler for the button that toggles the `disabled` value and button text.

```js
const button = document.querySelector("button");

button.addEventListener("click", () => {
  style.disabled = !style.disabled;
  const buttonText = style.disabled ? "Enable" : "Disable";
  button.innerText = buttonText;
});
```

#### Result

The result is shown below.
Press the button to toggle the `disabled` property value on the style used for the paragraph text.

[Interactive live sample — open upstream](https://developer.mozilla.org/en-US/docs/Web/API/HTMLStyleElement/disabled)

### Disabling a programmatically defined style

This example is very similar to the one above, except that the style is defined programmatically.

#### HTML

The HTML is similar to the previous case, but the definition does not include any default styling.

```html
<button>Enable</button>
<p>Text is black when style is disabled; blue when enabled.</p>
<p></p>
```

#### JavaScript

First we create the new style element on the HTML.
This is done by first creating a style element using [`Document.createElement()`](Web-API-Document-createElement--9564d3a467.md), creating and appending a text node with the style definition, and then appending the style element to the document body.

```js
// Create the `style` element
const style = document.createElement("style");
const node = document.createTextNode("p { color: blue; }");
style.appendChild(node);
document.body.appendChild(style);
```

We can then disable the style as shown below.
Note that this is the earliest point at which setting the property to `true` will succeed.
Before this point the document did not have an associated style, and so the value defaults to `false`.

```js
// Disable the style
style.disabled = true;
```

Last of all we add an event handler for the button that toggles the disabled state and button text (this is the same as in the previous example).

```js
const button = document.querySelector("button");

button.addEventListener("click", () => {
  style.disabled = !style.disabled;
  const buttonText = style.disabled ? "Enable" : "Disable";
  button.innerText = buttonText;
});
```

#### Result

The result is shown below.
Press the button to toggle the `disabled` state on the style used for the text.

[Interactive live sample — open upstream](https://developer.mozilla.org/en-US/docs/Web/API/HTMLStyleElement/disabled)

## Specifications

[Specification links — open upstream](https://developer.mozilla.org/en-US/docs/Web/API/HTMLStyleElement/disabled)

## Browser compatibility

[Browser compatibility table — open upstream](https://developer.mozilla.org/en-US/docs/Web/API/HTMLStyleElement/disabled)

## See also

- [SVGStyleElement.disabled](Web-API-SVGStyleElement-disabled--789c9e145a.md)
