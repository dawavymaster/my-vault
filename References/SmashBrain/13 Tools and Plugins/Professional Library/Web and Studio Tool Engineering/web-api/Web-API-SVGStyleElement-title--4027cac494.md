---
title: 'MDN — SVGStyleElement: title property'
date: '2026-10-24'
tags:
- research
- studio-knowledge
- mdn
type: imported-reference
source_url: https://developer.mozilla.org/en-US/docs/Web/API/SVGStyleElement/title
source_revision: c6a89971a820ca6b76479a7ffc1b32c09aae2415
source_sha256: b2a2d0e3ed949d9dd0f45c0a401c43e27b2a32e4e7170d961ee382ea7c05c136
review_status: automatically-converted; not individually manually studied
implementation_status: examples not executed
license: CC-BY-SA-2.5 prose; code terms depend on original date
platform: Web APIs and studio tooling; not Roblox APIs
source_prose_words: 250
---

# MDN — SVGStyleElement: title property

Related: [Topic index](INDEX.md) · [Scope and conversion guide](../READ%20ME.md) · [`rel="alternate stylesheet"` HTML attribute value](../web-html/Web-HTML-Reference-Attributes-rel-alternate_stylesheet--489939d126.md) · [<circle>](../web-svg/Web-SVG-Reference-Element-circle--f7e216ea62.md) · [<style>](../web-svg/Web-SVG-Reference-Element-style--eb96a12ac9.md)

> **Evidence:** licensed primary reference, automatically converted from a pinned source. Not a manual study or a tested SMASH implementation. Web-specific syntax must not be pasted into Luau.

## Attribution and scope

Original authors: **MDN contributors**. [Canonical page](https://developer.mozilla.org/en-US/docs/Web/API/SVGStyleElement/title) · [Pinned source](https://github.com/mdn/content/blob/c6a89971a820ca6b76479a7ffc1b32c09aae2415/files/en-us/web/api/svgstyleelement/title/index.md) · [Contributor history](https://github.com/mdn/content/commits/c6a89971a820ca6b76479a7ffc1b32c09aae2415/files/en-us/web/api/svgstyleelement/title/index.md).

Prose and this converted prose derivative: [CC BY-SA 2.5](https://creativecommons.org/licenses/by-sa/2.5/). Code examples have date-dependent CC0 or MIT terms; [complete upstream license](../Records/MDN-LICENSE.txt). Changes: local navigation, provenance metadata, template fallbacks and linked rather than copied media. Dynamic compatibility tables and executable samples are not bundled.

- page-type: `web-api-instance-property`
- browser-compat: `api.SVGStyleElement.title`

## Reference text

The **`SVGStyleElement.title`** property is a string corresponding to the [`title`](../web-svg/Web-SVG-Reference-Element-style--eb96a12ac9.md) attribute of the given SVG style element.
It may be used to select between [alternate style sheets](../web-html/Web-HTML-Reference-Attributes-rel-alternate_stylesheet--489939d126.md).

## Value

A string with any value.

The value is initialized with the string specified in the corresponding style's [`title`](../web-svg/Web-SVG-Reference-Element-style--eb96a12ac9.md) attribute.

## Examples

This example demonstrates programmatically getting and setting the `title` property on a style that was defined in an SVG definition.

### HTML

The HTML contains an SVG definition for a [`<circle>`](../web-svg/Web-SVG-Reference-Element-circle--f7e216ea62.md) with a [`<style>`](../web-svg/Web-SVG-Reference-Element-style--eb96a12ac9.md) element that has a `title`.
We also define a text area for logging the current title.

```html
<textarea id="log" rows="3" cols="50"></textarea>
<svg
  xmlns="http://www.w3.org/2000/svg"
  xmlns:xlink="http://www.w3.org/1999/xlink">
  <style title="gold fill style">
    circle {
      fill: gold;
    }
  </style>
  <circle cx="50" cy="40" r="25" />
</svg>
```

### JavaScript

The code below gets the `style` element (an `SVGStyleElement`) using its tag name, logs the title, then changes and logs the title again.

```js
const log = document.getElementById("log");

const svg = document.querySelector("svg");
const style = svg.querySelector("style");
log.value = `Initial title: ${style.title}\n`;
style.title = "Altered Title";
log.value += `New title: ${style.title}`;
```

### Result

The text in the log below shows that the title initially reflects the matching attribute on the `<style>` element, but can then be changed to another value.

[Interactive live sample — open upstream](https://developer.mozilla.org/en-US/docs/Web/API/SVGStyleElement/title)

Note that alternate styles are not applied by default; they must be selected as the preferred stylesheet by the user.
To apply the alternate stylesheets on Firefox:

1. Open the Menu Bar (Press `F10` or tap the `Alt` key)
2. Open **View > Page Style** submenu
3. Select the stylesheets based on their names.

## Specifications

[Specification links — open upstream](https://developer.mozilla.org/en-US/docs/Web/API/SVGStyleElement/title)

## Browser compatibility

[Browser compatibility table — open upstream](https://developer.mozilla.org/en-US/docs/Web/API/SVGStyleElement/title)
