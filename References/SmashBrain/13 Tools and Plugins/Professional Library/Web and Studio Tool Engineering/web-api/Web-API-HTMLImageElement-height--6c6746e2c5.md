---
title: 'MDN — HTMLImageElement: height property'
date: '2026-10-24'
tags:
- research
- studio-knowledge
- mdn
type: imported-reference
source_url: https://developer.mozilla.org/en-US/docs/Web/API/HTMLImageElement/height
source_revision: c6a89971a820ca6b76479a7ffc1b32c09aae2415
source_sha256: 069e8211bdd29763404bb4e342d3cab835b6e62469262c1a32d9b7f7e2a7dd0d
review_status: automatically-converted; not individually manually studied
implementation_status: examples not executed
license: CC-BY-SA-2.5 prose; code terms depend on original date
platform: Web APIs and studio tooling; not Roblox APIs
source_prose_words: 246
---

# MDN — HTMLImageElement: height property

Related: [Topic index](INDEX.md) · [Scope and conversion guide](../READ%20ME.md) · [HTMLCanvasElement: height property](Web-API-HTMLCanvasElement-height--fc2c03ddfb.md) · [HTMLImageElement](Web-API-HTMLImageElement--8230010f7f.md) · [HTMLImageElement: naturalHeight property](Web-API-HTMLImageElement-naturalHeight--2d7edefffc.md) · [HTMLImageElement: width property](Web-API-HTMLImageElement-width--a9c3446ef3.md) · [`<img>` HTML image embed element](../web-html/Web-HTML-Reference-Elements-img--54b84efd38.md)

> **Evidence:** licensed primary reference, automatically converted from a pinned source. Not a manual study or a tested SMASH implementation. Web-specific syntax must not be pasted into Luau.

## Attribution and scope

Original authors: **MDN contributors**. [Canonical page](https://developer.mozilla.org/en-US/docs/Web/API/HTMLImageElement/height) · [Pinned source](https://github.com/mdn/content/blob/c6a89971a820ca6b76479a7ffc1b32c09aae2415/files/en-us/web/api/htmlimageelement/height/index.md) · [Contributor history](https://github.com/mdn/content/commits/c6a89971a820ca6b76479a7ffc1b32c09aae2415/files/en-us/web/api/htmlimageelement/height/index.md).

Prose and this converted prose derivative: [CC BY-SA 2.5](https://creativecommons.org/licenses/by-sa/2.5/). Code examples have date-dependent CC0 or MIT terms; [complete upstream license](../Records/MDN-LICENSE.txt). Changes: local navigation, provenance metadata, template fallbacks and linked rather than copied media. Dynamic compatibility tables and executable samples are not bundled.

- page-type: `web-api-instance-property`
- browser-compat: `api.HTMLImageElement.height`

## Reference text

The **`height`** property of the [HTMLImageElement](Web-API-HTMLImageElement--8230010f7f.md) interface indicates the height at which the image is drawn, in [CSS pixels](https://developer.mozilla.org/en-US/docs/Glossary/CSS%20pixel), if the image is being drawn or rendered to any visual medium such as a screen or printer. Otherwise, it's the natural, pixel density-corrected height of the image.

## Value

An integer value indicating the height of the image. The way the height is defined depends on whether the image is being rendered to a visual medium or not.

- If the image is being rendered to a visual medium such as a screen or printer, the height is expressed in [CSS pixels](https://developer.mozilla.org/en-US/docs/Glossary/CSS%20pixel).
- Otherwise, the image's height is represented using its natural (intrinsic) height, adjusted for the display density as indicated by [naturalHeight](Web-API-HTMLImageElement-naturalHeight--2d7edefffc.md).

## Examples

In this example, two different sizes are provided for an image of a clock using the [`srcset`](../web-html/Web-HTML-Reference-Elements-img--54b84efd38.md) attribute. One is 200px wide and the other is 400px wide. Further, the [`sizes`](../web-html/Web-HTML-Reference-Elements-img--54b84efd38.md) attribute is provided to specify the width at which the image should be drawn given the viewport's width.

### HTML

For viewports up to 400px wide, the image is drawn at a width of 200px. Otherwise, it's drawn at 400px.

```html
<p>Image height: <span class="size">?</span>px (resize to update)</p>
<img
  src="/en-US/docs/Web/HTML/Reference/Elements/img/clock-demo-200px.png"
  alt="Clock"
  srcset="
    /en-US/docs/Web/HTML/Reference/Elements/img/clock-demo-200px.png 200w,
    /en-US/docs/Web/HTML/Reference/Elements/img/clock-demo-400px.png 400w
  "
  sizes="(width <= 400px) 200px, 300px" />
```

### JavaScript

The JavaScript code looks at the `height` to determine the height of the image given the width at which it's currently drawn.

```js
const clockImage = document.querySelector("img");
let output = document.querySelector(".size");

const updateHeight = () => {
  output.innerText = clockImage.height;
};

updateHeight();
window.addEventListener("resize", updateHeight);
```

### Result

[Interactive live sample — open upstream](https://developer.mozilla.org/en-US/docs/Web/API/HTMLImageElement/height)

This example may be easier to try out [MDN LiveSampleLink — Examples](https://developer.mozilla.org/en-US/docs/Web/API/HTMLImageElement/height).

## Specifications

[Specification links — open upstream](https://developer.mozilla.org/en-US/docs/Web/API/HTMLImageElement/height)

## Browser compatibility

[Browser compatibility table — open upstream](https://developer.mozilla.org/en-US/docs/Web/API/HTMLImageElement/height)

## See also

- [HTMLImageElement.width](Web-API-HTMLImageElement-width--a9c3446ef3.md)
- [HTMLImageElement.naturalHeight](Web-API-HTMLImageElement-naturalHeight--2d7edefffc.md)
- [HTMLCanvasElement.height](Web-API-HTMLCanvasElement-height--fc2c03ddfb.md)
- [HTMLEmbedElement.height](https://developer.mozilla.org/en-US/docs/Web/API/HTMLEmbedElement/height)
- [HTMLIFrameElement.height](https://developer.mozilla.org/en-US/docs/Web/API/HTMLIFrameElement/height)
- [HTMLObjectElement.height](https://developer.mozilla.org/en-US/docs/Web/API/HTMLObjectElement/height)
- [HTMLSourceElement.height](https://developer.mozilla.org/en-US/docs/Web/API/HTMLSourceElement/height)
- [HTMLVideoElement.height](https://developer.mozilla.org/en-US/docs/Web/API/HTMLVideoElement/height)
