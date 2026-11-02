---
title: MDN — HTMLCanvasElement
date: '2026-10-24'
tags:
- research
- studio-knowledge
- mdn
type: imported-reference
source_url: https://developer.mozilla.org/en-US/docs/Web/API/HTMLCanvasElement
source_revision: c6a89971a820ca6b76479a7ffc1b32c09aae2415
source_sha256: 61c456f1de2486cb213de712525325d5e9f999c6d6df00b0a6b8ef8e0acffcc3
review_status: automatically-converted; not individually manually studied
implementation_status: examples not executed
license: CC-BY-SA-2.5 prose; code terms depend on original date
platform: Web APIs and studio tooling; not Roblox APIs
source_prose_words: 646
---

# MDN — HTMLCanvasElement

Related: [Topic index](INDEX.md) · [Scope and conversion guide](../READ%20ME.md) · [Blob](Web-API-Blob--ebae84163e.md) · [EventTarget: addEventListener() method](Web-API-EventTarget-addEventListener--62919e8c7d.md) · [HTMLCanvasElement: captureStream() method](Web-API-HTMLCanvasElement-captureStream--59bbd1eb27.md) · [HTMLCanvasElement: contextlost event](Web-API-HTMLCanvasElement-contextlost_event--9ee1931aca.md) · [HTMLCanvasElement: getContext() method](Web-API-HTMLCanvasElement-getContext--58ccb31395.md) · [HTMLCanvasElement: height property](Web-API-HTMLCanvasElement-height--fc2c03ddfb.md)

> **Evidence:** licensed primary reference, automatically converted from a pinned source. Not a manual study or a tested SMASH implementation. Web-specific syntax must not be pasted into Luau.

## Attribution and scope

Original authors: **MDN contributors**. [Canonical page](https://developer.mozilla.org/en-US/docs/Web/API/HTMLCanvasElement) · [Pinned source](https://github.com/mdn/content/blob/c6a89971a820ca6b76479a7ffc1b32c09aae2415/files/en-us/web/api/htmlcanvaselement/index.md) · [Contributor history](https://github.com/mdn/content/commits/c6a89971a820ca6b76479a7ffc1b32c09aae2415/files/en-us/web/api/htmlcanvaselement/index.md).

Prose and this converted prose derivative: [CC BY-SA 2.5](https://creativecommons.org/licenses/by-sa/2.5/). Code examples have date-dependent CC0 or MIT terms; [complete upstream license](../Records/MDN-LICENSE.txt). Changes: local navigation, provenance metadata, template fallbacks and linked rather than copied media. Dynamic compatibility tables and executable samples are not bundled.

- page-type: `web-api-interface`
- browser-compat: `api.HTMLCanvasElement`

## Reference text

The **`HTMLCanvasElement`** interface provides properties and methods for manipulating the layout and presentation of [canvas](../web-html/Web-HTML-Reference-Elements-canvas--3d38fc63ee.md) elements. The `HTMLCanvasElement` interface also inherits the properties and methods of the [HTMLElement](Web-API-HTMLElement--e83df8ee38.md) interface.

[Inheritance diagram — open upstream](https://developer.mozilla.org/en-US/docs/Web/API/HTMLCanvasElement)

## Instance properties

_Inherits properties from its parent, [HTMLElement](Web-API-HTMLElement--e83df8ee38.md)._

- [HTMLCanvasElement.height](Web-API-HTMLCanvasElement-height--fc2c03ddfb.md)
  - : The [`height`](../web-html/Web-HTML-Reference-Elements-canvas--3d38fc63ee.md) HTML attribute of the [canvas](../web-html/Web-HTML-Reference-Elements-canvas--3d38fc63ee.md) element is a non-negative `integer` reflecting the number of logical pixels (or RGBA values) going down one column of the canvas. When the attribute is not specified, or if it is set to an invalid value, like a negative, the default value of `150` is used. If no \[separate] CSS height is assigned to the [canvas](../web-html/Web-HTML-Reference-Elements-canvas--3d38fc63ee.md), then this value will also be used as the height of the canvas in the length-unit CSS Pixel.
- [HTMLCanvasElement.width](Web-API-HTMLCanvasElement-width--c8662724ad.md)
  - : The [`width`](../web-html/Web-HTML-Reference-Elements-canvas--3d38fc63ee.md) HTML attribute of the [canvas](../web-html/Web-HTML-Reference-Elements-canvas--3d38fc63ee.md) element is a non-negative `integer` reflecting the number of logical pixels (or RGBA values) going across one row of the canvas. When the attribute is not specified, or if it is set to an invalid value, like a negative, the default value of `300` is used. If no \[separate] CSS width is assigned to the [canvas](../web-html/Web-HTML-Reference-Elements-canvas--3d38fc63ee.md), then this value will also be used as the width of the canvas in the length-unit CSS Pixel.
- [HTMLCanvasElement.mozOpaque](https://developer.mozilla.org/en-US/docs/Web/API/HTMLCanvasElement/mozOpaque) [Upstream template: non-standard_inline] *[deprecated]*
  - : A boolean value reflecting the [`moz-opaque`](../web-html/Web-HTML-Reference-Elements-canvas--3d38fc63ee.md) HTML attribute of the [canvas](../web-html/Web-HTML-Reference-Elements-canvas--3d38fc63ee.md) element. It lets the canvas know whether or not translucency will be a factor. If the canvas knows there's no translucency, painting performance can be optimized. This is only supported in Mozilla-based browsers; use the standardized [canvas.getContext('2d', { alpha: false })](Web-API-HTMLCanvasElement-getContext--58ccb31395.md) instead.
- [HTMLCanvasElement.mozPrintCallback](https://developer.mozilla.org/en-US/docs/Web/API/HTMLCanvasElement/mozPrintCallback) [Upstream template: non-standard_inline]
  - : A `function` that is Initially null. Web content can set this to a JavaScript function that will be called when the canvas is to be redrawn while the page is being printed. When called, the callback is passed a "printState" object that implements the [MozCanvasPrintState](https://searchfox.org/firefox-main/search?q=interface%20MozCanvasPrintState&path=HTMLCanvasElement.webidl) interface. The callback can get the context to draw to from the printState object and must then call done() on it when finished. The purpose of `mozPrintCallback` is to obtain a higher resolution rendering of the canvas at the resolution of the printer being used. [See this blog post.](https://blog.mozilla.org/labs/2012/09/a-new-way-to-control-printing-output/)

## Instance methods

_Inherits methods from its parent, [HTMLElement](Web-API-HTMLElement--e83df8ee38.md)._

- [HTMLCanvasElement.captureStream()](Web-API-HTMLCanvasElement-captureStream--59bbd1eb27.md)
  - : Returns a [CanvasCaptureMediaStreamTrack](https://developer.mozilla.org/en-US/docs/Web/API/CanvasCaptureMediaStreamTrack) that is a real-time video capture of the surface of the canvas.
- [HTMLCanvasElement.getContext()](Web-API-HTMLCanvasElement-getContext--58ccb31395.md)
  - : Returns a drawing context on the canvas, or [`null`](../web-javascript/Web-JavaScript-Reference-Operators-null--50da0e10c7.md) if the context identifier is not supported, or the canvas has already been set to a different context mode.
- [HTMLCanvasElement.toDataURL()](Web-API-HTMLCanvasElement-toDataURL--a29d57fd15.md)
  - : Returns a data-URL containing a representation of the image in the format specified by the `type` parameter (defaults to `png`). The returned image is in a resolution of 96dpi.
- [HTMLCanvasElement.toBlob()](Web-API-HTMLCanvasElement-toBlob--b34e86e722.md)
  - : Creates a [Blob](Web-API-Blob--ebae84163e.md) object representing the image contained in the canvas; this file may be cached on the disk or stored in memory at the discretion of the user agent.
- [HTMLCanvasElement.transferControlToOffscreen()](https://developer.mozilla.org/en-US/docs/Web/API/HTMLCanvasElement/transferControlToOffscreen)
  - : Transfers control to an [OffscreenCanvas](Web-API-OffscreenCanvas--892de2c177.md) object, either on the main thread or on a worker.

## Events

_Inherits events from its parent, [HTMLElement](Web-API-HTMLElement--e83df8ee38.md)._

Listen to these events using [addEventListener()](Web-API-EventTarget-addEventListener--62919e8c7d.md) or by assigning an event listener to the `oneventname` property of this interface.

- [`contextlost`](Web-API-HTMLCanvasElement-contextlost_event--9ee1931aca.md)
  - : Fired if the browser detects that the `CanvasRenderingContext2D` context has been lost.
- [`contextrestored`](https://developer.mozilla.org/en-US/docs/Web/API/HTMLCanvasElement/contextrestored_event)
  - : Fired if the browser successfully restores a `CanvasRenderingContext2D` context
- [`webglcontextcreationerror`](https://developer.mozilla.org/en-US/docs/Web/API/HTMLCanvasElement/webglcontextcreationerror_event)
  - : Fired if the user agent is unable to create a `WebGLRenderingContext` or `WebGL2RenderingContext` context.
- [`webglcontextlost`](https://developer.mozilla.org/en-US/docs/Web/API/HTMLCanvasElement/webglcontextlost_event)
  - : Fired if the user agent detects that the drawing buffer associated with a `WebGLRenderingContext` or `WebGL2RenderingContext` object has been lost.
- [`webglcontextrestored`](https://developer.mozilla.org/en-US/docs/Web/API/HTMLCanvasElement/webglcontextrestored_event)
  - : Fired if the user agent restores the drawing buffer for a `WebGLRenderingContext` or `WebGL2RenderingContext` object.

## Specifications

[Specification links — open upstream](https://developer.mozilla.org/en-US/docs/Web/API/HTMLCanvasElement)

## Browser compatibility

[Browser compatibility table — open upstream](https://developer.mozilla.org/en-US/docs/Web/API/HTMLCanvasElement)

## See also

- HTML element implementing this interface: [canvas](../web-html/Web-HTML-Reference-Elements-canvas--3d38fc63ee.md)
