---
title: 'MDN — HTMLCanvasElement: height property'
date: '2026-10-24'
tags:
- research
- studio-knowledge
- mdn
type: imported-reference
source_url: https://developer.mozilla.org/en-US/docs/Web/API/HTMLCanvasElement/height
source_revision: c6a89971a820ca6b76479a7ffc1b32c09aae2415
source_sha256: 20663d1a650be630685952a238e00195d90a64adab415dfb6be391d69772dbd5
review_status: automatically-converted; not individually manually studied
implementation_status: examples not executed
license: CC-BY-SA-2.5 prose; code terms depend on original date
platform: Web APIs and studio tooling; not Roblox APIs
source_prose_words: 181
---

# MDN — HTMLCanvasElement: height property

Related: [Topic index](INDEX.md) · [Scope and conversion guide](../READ%20ME.md) · [CanvasRenderingContext2D: getImageData() method](Web-API-CanvasRenderingContext2D-getImageData--6ab62626d7.md) · [CanvasRenderingContext2D: putImageData() method](Web-API-CanvasRenderingContext2D-putImageData--930e512156.md) · [HTMLCanvasElement](Web-API-HTMLCanvasElement--11b3b2db7c.md) · [HTMLCanvasElement: width property](Web-API-HTMLCanvasElement-width--c8662724ad.md) · [HTMLImageElement: height property](Web-API-HTMLImageElement-height--6c6746e2c5.md) · [`<canvas>` HTML graphics canvas element](../web-html/Web-HTML-Reference-Elements-canvas--3d38fc63ee.md)

> **Evidence:** licensed primary reference, automatically converted from a pinned source. Not a manual study or a tested SMASH implementation. Web-specific syntax must not be pasted into Luau.

## Attribution and scope

Original authors: **MDN contributors**. [Canonical page](https://developer.mozilla.org/en-US/docs/Web/API/HTMLCanvasElement/height) · [Pinned source](https://github.com/mdn/content/blob/c6a89971a820ca6b76479a7ffc1b32c09aae2415/files/en-us/web/api/htmlcanvaselement/height/index.md) · [Contributor history](https://github.com/mdn/content/commits/c6a89971a820ca6b76479a7ffc1b32c09aae2415/files/en-us/web/api/htmlcanvaselement/height/index.md).

Prose and this converted prose derivative: [CC BY-SA 2.5](https://creativecommons.org/licenses/by-sa/2.5/). Code examples have date-dependent CC0 or MIT terms; [complete upstream license](../Records/MDN-LICENSE.txt). Changes: local navigation, provenance metadata, template fallbacks and linked rather than copied media. Dynamic compatibility tables and executable samples are not bundled.

- page-type: `web-api-instance-property`
- browser-compat: `api.HTMLCanvasElement.height`

## Reference text

The **`HTMLCanvasElement.height`** property is a
positive `integer` reflecting the [`height`](../web-html/Web-HTML-Reference-Elements-canvas--3d38fc63ee.md) HTML
attribute of the [canvas](../web-html/Web-HTML-Reference-Elements-canvas--3d38fc63ee.md) element interpreted in CSS pixels. When the
attribute is not specified, or if it is set to an invalid value, like a negative, the
default value of `150` is used.

Setting the `height` property resets the entire rendering context to its default state. This includes clearing the canvas (backing buffer), resetting the current path, and resetting _all_ properties like `fillStyle` and `globalCompositeOperation`. This reset occurs for all context types, and occurs even when setting `height` to its current value. To restore the previous content after changing the height, use [CanvasRenderingContext2D.getImageData()](Web-API-CanvasRenderingContext2D-getImageData--6ab62626d7.md) and [CanvasRenderingContext2D.putImageData()](Web-API-CanvasRenderingContext2D-putImageData--930e512156.md). Context properties must be separately tracked and restored.

This is one of the two properties, the other being
[HTMLCanvasElement.width](Web-API-HTMLCanvasElement-width--c8662724ad.md), that controls the size of the canvas.

## Value

A number.

## Examples

Given this [canvas](../web-html/Web-HTML-Reference-Elements-canvas--3d38fc63ee.md) element:

```html
<canvas id="canvas" width="300" height="300"></canvas>
```

You can get the height of the canvas with the following code:

```js
const canvas = document.getElementById("canvas");
console.log(canvas.height); // 300
```

## Specifications

[Specification links — open upstream](https://developer.mozilla.org/en-US/docs/Web/API/HTMLCanvasElement/height)

## Browser compatibility

[Browser compatibility table — open upstream](https://developer.mozilla.org/en-US/docs/Web/API/HTMLCanvasElement/height)

## See also

- [HTMLCanvasElement](Web-API-HTMLCanvasElement--11b3b2db7c.md): Interface used to define the `HTMLCanvasElement.height` property
- [HTMLCanvasElement.width](Web-API-HTMLCanvasElement-width--c8662724ad.md): Other property used to control the size of the canvas
- [HTMLEmbedElement.height](https://developer.mozilla.org/en-US/docs/Web/API/HTMLEmbedElement/height)
- [HTMLIFrameElement.height](https://developer.mozilla.org/en-US/docs/Web/API/HTMLIFrameElement/height)
- [HTMLImageElement.height](Web-API-HTMLImageElement-height--6c6746e2c5.md)
- [HTMLObjectElement.height](https://developer.mozilla.org/en-US/docs/Web/API/HTMLObjectElement/height)
- [HTMLSourceElement.height](https://developer.mozilla.org/en-US/docs/Web/API/HTMLSourceElement/height)
- [HTMLVideoElement.height](https://developer.mozilla.org/en-US/docs/Web/API/HTMLVideoElement/height)
