---
title: 'MDN — HTMLCanvasElement: width property'
date: '2026-10-24'
tags:
- research
- studio-knowledge
- mdn
type: imported-reference
source_url: https://developer.mozilla.org/en-US/docs/Web/API/HTMLCanvasElement/width
source_revision: c6a89971a820ca6b76479a7ffc1b32c09aae2415
source_sha256: 1401a3b3b48c22b3b569e61e5f1be0ccc0cc40664e8ae373b913547f326dbdba
review_status: automatically-converted; not individually manually studied
implementation_status: examples not executed
license: CC-BY-SA-2.5 prose; code terms depend on original date
platform: Web APIs and studio tooling; not Roblox APIs
source_prose_words: 181
---

# MDN — HTMLCanvasElement: width property

Related: [Topic index](INDEX.md) · [Scope and conversion guide](../READ%20ME.md) · [CanvasRenderingContext2D: getImageData() method](Web-API-CanvasRenderingContext2D-getImageData--6ab62626d7.md) · [CanvasRenderingContext2D: putImageData() method](Web-API-CanvasRenderingContext2D-putImageData--930e512156.md) · [HTMLCanvasElement](Web-API-HTMLCanvasElement--11b3b2db7c.md) · [HTMLCanvasElement: height property](Web-API-HTMLCanvasElement-height--fc2c03ddfb.md) · [HTMLImageElement: width property](Web-API-HTMLImageElement-width--a9c3446ef3.md) · [`<canvas>` HTML graphics canvas element](../web-html/Web-HTML-Reference-Elements-canvas--3d38fc63ee.md)

> **Evidence:** licensed primary reference, automatically converted from a pinned source. Not a manual study or a tested SMASH implementation. Web-specific syntax must not be pasted into Luau.

## Attribution and scope

Original authors: **MDN contributors**. [Canonical page](https://developer.mozilla.org/en-US/docs/Web/API/HTMLCanvasElement/width) · [Pinned source](https://github.com/mdn/content/blob/c6a89971a820ca6b76479a7ffc1b32c09aae2415/files/en-us/web/api/htmlcanvaselement/width/index.md) · [Contributor history](https://github.com/mdn/content/commits/c6a89971a820ca6b76479a7ffc1b32c09aae2415/files/en-us/web/api/htmlcanvaselement/width/index.md).

Prose and this converted prose derivative: [CC BY-SA 2.5](https://creativecommons.org/licenses/by-sa/2.5/). Code examples have date-dependent CC0 or MIT terms; [complete upstream license](../Records/MDN-LICENSE.txt). Changes: local navigation, provenance metadata, template fallbacks and linked rather than copied media. Dynamic compatibility tables and executable samples are not bundled.

- page-type: `web-api-instance-property`
- browser-compat: `api.HTMLCanvasElement.width`

## Reference text

The **`HTMLCanvasElement.width`** property is a
positive `integer` reflecting the [`width`](../web-html/Web-HTML-Reference-Elements-canvas--3d38fc63ee.md) HTML
attribute of the [canvas](../web-html/Web-HTML-Reference-Elements-canvas--3d38fc63ee.md) element interpreted in CSS pixels. When the
attribute is not specified, or if it is set to an invalid value, like a negative, the
default value of `300` is used.

Setting the `width` property resets the entire rendering context to its default state. This includes clearing the canvas (backing buffer), resetting the current path, and resetting _all_ properties like `fillStyle` and `globalCompositeOperation`. This reset occurs for all context types, and occurs even when setting `width` to its current value. To restore the previous content after changing the width, use [CanvasRenderingContext2D.getImageData()](Web-API-CanvasRenderingContext2D-getImageData--6ab62626d7.md) and [CanvasRenderingContext2D.putImageData()](Web-API-CanvasRenderingContext2D-putImageData--930e512156.md). Context properties must be separately tracked and restored.

This is one of the two properties, the other being
[HTMLCanvasElement.height](Web-API-HTMLCanvasElement-height--fc2c03ddfb.md), that controls the size of the canvas.

## Value

A number.

## Examples

Given this [canvas](../web-html/Web-HTML-Reference-Elements-canvas--3d38fc63ee.md) element:

```html
<canvas id="canvas" width="300" height="300"></canvas>
```

You can get the width of the canvas with the following code:

```js
const canvas = document.getElementById("canvas");
console.log(canvas.width); // 300
```

## Specifications

[Specification links — open upstream](https://developer.mozilla.org/en-US/docs/Web/API/HTMLCanvasElement/width)

## Browser compatibility

[Browser compatibility table — open upstream](https://developer.mozilla.org/en-US/docs/Web/API/HTMLCanvasElement/width)

## See also

- [HTMLCanvasElement](Web-API-HTMLCanvasElement--11b3b2db7c.md): Interface used to define the `HTMLCanvasElement.width` property
- [HTMLCanvasElement.height](Web-API-HTMLCanvasElement-height--fc2c03ddfb.md): Other property used to control the size of the canvas
- [HTMLEmbedElement.width](https://developer.mozilla.org/en-US/docs/Web/API/HTMLEmbedElement/width)
- [HTMLIFrameElement.width](https://developer.mozilla.org/en-US/docs/Web/API/HTMLIFrameElement/width)
- [HTMLImageElement.width](Web-API-HTMLImageElement-width--a9c3446ef3.md)
- [HTMLObjectElement.width](https://developer.mozilla.org/en-US/docs/Web/API/HTMLObjectElement/width)
- [HTMLSourceElement.width](https://developer.mozilla.org/en-US/docs/Web/API/HTMLSourceElement/width)
- [HTMLVideoElement.width](https://developer.mozilla.org/en-US/docs/Web/API/HTMLVideoElement/width)
