---
title: 'MDN — HTMLImageElement: x property'
date: '2026-10-24'
tags:
- research
- studio-knowledge
- mdn
type: imported-reference
source_url: https://developer.mozilla.org/en-US/docs/Web/API/HTMLImageElement/x
source_revision: c6a89971a820ca6b76479a7ffc1b32c09aae2415
source_sha256: b8a2b5b616590878b1944c09474603186f864247b25afef51577bddf6c0b00b6
review_status: automatically-converted; not individually manually studied
implementation_status: examples not executed
license: CC-BY-SA-2.5 prose; code terms depend on original date
platform: Web APIs and studio tooling; not Roblox APIs
source_prose_words: 205
---

# MDN — HTMLImageElement: x property

Related: [Topic index](INDEX.md) · [Scope and conversion guide](../READ%20ME.md) · [HTMLImageElement](Web-API-HTMLImageElement--8230010f7f.md) · [`<html>` HTML document root element](../web-html/Web-HTML-Reference-Elements-html--8e0215d858.md) · [`<iframe>` HTML inline frame element](../web-html/Web-HTML-Reference-Elements-iframe--10294105bd.md) · [`<img>` HTML image embed element](../web-html/Web-HTML-Reference-Elements-img--54b84efd38.md)

> **Evidence:** licensed primary reference, automatically converted from a pinned source. Not a manual study or a tested SMASH implementation. Web-specific syntax must not be pasted into Luau.

## Attribution and scope

Original authors: **MDN contributors**. [Canonical page](https://developer.mozilla.org/en-US/docs/Web/API/HTMLImageElement/x) · [Pinned source](https://github.com/mdn/content/blob/c6a89971a820ca6b76479a7ffc1b32c09aae2415/files/en-us/web/api/htmlimageelement/x/index.md) · [Contributor history](https://github.com/mdn/content/commits/c6a89971a820ca6b76479a7ffc1b32c09aae2415/files/en-us/web/api/htmlimageelement/x/index.md).

Prose and this converted prose derivative: [CC BY-SA 2.5](https://creativecommons.org/licenses/by-sa/2.5/). Code examples have date-dependent CC0 or MIT terms; [complete upstream license](../Records/MDN-LICENSE.txt). Changes: local navigation, provenance metadata, template fallbacks and linked rather than copied media. Dynamic compatibility tables and executable samples are not bundled.

- page-type: `web-api-instance-property`
- browser-compat: `api.HTMLImageElement.x`

## Reference text

The read-only **`x`** property of the [HTMLImageElement](Web-API-HTMLImageElement--8230010f7f.md) interface indicates the x-coordinate of the [img](../web-html/Web-HTML-Reference-Elements-img--54b84efd38.md) element's left border edge relative to the root element's origin.

## Value

An integer value indicating the distance in pixels from the left edge of the element's nearest root element to the left edge of the [img](../web-html/Web-HTML-Reference-Elements-img--54b84efd38.md) element's border box. The nearest root element is the outermost [html](../web-html/Web-HTML-Reference-Elements-html--8e0215d858.md) element that contains the image. If the image is in an [iframe](../web-html/Web-HTML-Reference-Elements-iframe--10294105bd.md), its `x` is relative to that frame.

In the diagram below, the left border edge is the left edge of the blue padding area. So the value returned by `x` would be the distance from that point to the left edge of the content area.

[Source image: Diagram showing the relationships between the various boxes associated with an element](https://developer.mozilla.org/en-US/docs/Web/API/HTMLImageElement/x/boxmodel-3.png)

## Examples

The example below demonstrates the use of the `HTMLImageElement` properties `x` and [y](https://developer.mozilla.org/en-US/docs/Web/API/HTMLImageElement/y).

### HTML

```html
<img id="avatar" src="/shared-assets/images/examples/grapefruit-slice.jpg" />
<pre id="log"></pre>
```

### JavaScript

The JavaScript code that fetches the image and looks up its `x` and `y` values is below.

```js
const logBox = document.querySelector("pre");

const log = (msg) => {
  logBox.innerText += `${msg}\n`;
};

const image = document.getElementById("avatar");

log(`Image's global X: ${image.x}`);
log(`Image's global Y: ${image.y}`);
```

Finally, we can look up and display the values of the `HTMLImageElement`'s `x` and `y` properties.

### CSS

The CSS defining the image size and its position:

```css
img {
  margin-left: 30px;
  margin-top: 20px;
  max-width: 4em;
}
```

### Result

The resulting image looks like this:

[Interactive live sample — open upstream](https://developer.mozilla.org/en-US/docs/Web/API/HTMLImageElement/x)

## Specifications

[Specification links — open upstream](https://developer.mozilla.org/en-US/docs/Web/API/HTMLImageElement/x)

## Browser compatibility

[Browser compatibility table — open upstream](https://developer.mozilla.org/en-US/docs/Web/API/HTMLImageElement/x)

## See also

- [HTMLImageElement.y](https://developer.mozilla.org/en-US/docs/Web/API/HTMLImageElement/y)
