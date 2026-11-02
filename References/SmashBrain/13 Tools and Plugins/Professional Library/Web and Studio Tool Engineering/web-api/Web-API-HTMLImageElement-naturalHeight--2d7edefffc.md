---
title: 'MDN — HTMLImageElement: naturalHeight property'
date: '2026-10-24'
tags:
- research
- studio-knowledge
- mdn
type: imported-reference
source_url: https://developer.mozilla.org/en-US/docs/Web/API/HTMLImageElement/naturalHeight
source_revision: c6a89971a820ca6b76479a7ffc1b32c09aae2415
source_sha256: c535174fb73b5faf764c0de9620ae5d5c6aa4aebca6e7a6061328ce93dd2f394
review_status: automatically-converted; not individually manually studied
implementation_status: examples not executed
license: CC-BY-SA-2.5 prose; code terms depend on original date
platform: Web APIs and studio tooling; not Roblox APIs
source_prose_words: 344
---

# MDN — HTMLImageElement: naturalHeight property

Related: [Topic index](INDEX.md) · [Scope and conversion guide](../READ%20ME.md) · [HTMLElement: load event](Web-API-HTMLElement-load_event--984fb0bc41.md) · [HTMLImageElement](Web-API-HTMLImageElement--8230010f7f.md) · [HTMLImageElement: height property](Web-API-HTMLImageElement-height--6c6746e2c5.md) · [HTMLImageElement: naturalWidth property](Web-API-HTMLImageElement-naturalWidth--f009ebea42.md) · [`<div>` HTML content division element](../web-html/Web-HTML-Reference-Elements-div--54711d13fa.md) · [`<pre>` HTML preformatted text element](../web-html/Web-HTML-Reference-Elements-pre--104b655c5c.md)

> **Evidence:** licensed primary reference, automatically converted from a pinned source. Not a manual study or a tested SMASH implementation. Web-specific syntax must not be pasted into Luau.

## Attribution and scope

Original authors: **MDN contributors**. [Canonical page](https://developer.mozilla.org/en-US/docs/Web/API/HTMLImageElement/naturalHeight) · [Pinned source](https://github.com/mdn/content/blob/c6a89971a820ca6b76479a7ffc1b32c09aae2415/files/en-us/web/api/htmlimageelement/naturalheight/index.md) · [Contributor history](https://github.com/mdn/content/commits/c6a89971a820ca6b76479a7ffc1b32c09aae2415/files/en-us/web/api/htmlimageelement/naturalheight/index.md).

Prose and this converted prose derivative: [CC BY-SA 2.5](https://creativecommons.org/licenses/by-sa/2.5/). Code examples have date-dependent CC0 or MIT terms; [complete upstream license](../Records/MDN-LICENSE.txt). Changes: local navigation, provenance metadata, template fallbacks and linked rather than copied media. Dynamic compatibility tables and executable samples are not bundled.

- page-type: `web-api-instance-property`
- browser-compat: `api.HTMLImageElement.naturalHeight`

## Reference text

The read-only **`naturalHeight`** property of the [HTMLImageElement](Web-API-HTMLImageElement--8230010f7f.md) interface returns the intrinsic (natural), density-corrected height of the image in [CSS pixels](https://developer.mozilla.org/en-US/docs/Glossary/CSS%20pixel).

This is the height the image is if drawn with nothing constraining its height; if you neither specify a height for the image nor place the image inside a container that limits or expressly specifies the image height, it will be rendered this tall.

> [!NOTE]
> Most of the time the natural height is the actual height of the image sent by the server. Nevertheless, browsers can modify an image before pushing it to the renderer. For example, Chrome [degrades the resolution of images on low-end devices](https://crbug.com/1187043#c7). In such cases, `naturalHeight` will consider the height of the image modified by such browser interventions as the natural height, and returns this value.

## Value

An integer value indicating the intrinsic height of the image, in CSS pixels. This is the height at which the image is naturally drawn when no constraint or specific value is established for the image. This natural height is corrected for the pixel density of the device on which it's being presented, unlike [height](Web-API-HTMLImageElement-height--6c6746e2c5.md).

If the intrinsic height is not available—either because the image does not specify an intrinsic height or because the image data is not available in order to obtain this information, `naturalHeight` returns 0.

## Examples

This example displays both the natural, density-adjusted size of an image and its rendered size as altered by the page's CSS and other factors.

### HTML

```html
<div class="box">
  <img
    src="/en-US/docs/Web/HTML/Reference/Elements/img/clock-demo-400px.png"
    class="image"
    alt="A round wall clock with a white dial and black numbers" />
</div>
<pre></pre>
```

The HTML features a 400x398 pixel image which is placed inside a [div](../web-html/Web-HTML-Reference-Elements-div--54711d13fa.md).

### CSS

```css
.box {
  width: 200px;
  height: 200px;
}

.image {
  width: 100%;
}
```

The main thing of note in the CSS above is that the style used for the container the image will be drawn in is 200px wide, and the image will be drawn to fill its width (100%).

### JavaScript

```js
const output = document.querySelector("pre");
const image = document.querySelector("img");

image.addEventListener("load", (event) => {
  const { naturalWidth, naturalHeight, width, height } = image;
  output.textContent = `
Natural size: ${naturalWidth} x ${naturalHeight} pixels
Displayed size: ${width} x ${height} pixels
`;
});
```

The JavaScript code dumps the natural and as-displayed sizes into the [pre](../web-html/Web-HTML-Reference-Elements-pre--104b655c5c.md). This is done in response to the images's [load](Web-API-HTMLElement-load_event--984fb0bc41.md) event handler, in order to ensure that the image is available before attempting to examine its width and height.

### Result

[Interactive live sample — open upstream](https://developer.mozilla.org/en-US/docs/Web/API/HTMLImageElement/naturalHeight)

## Specifications

[Specification links — open upstream](https://developer.mozilla.org/en-US/docs/Web/API/HTMLImageElement/naturalHeight)

## Browser compatibility

[Browser compatibility table — open upstream](https://developer.mozilla.org/en-US/docs/Web/API/HTMLImageElement/naturalHeight)

## See also

- [HTMLImageElement.height](Web-API-HTMLImageElement-height--6c6746e2c5.md)
- [HTMLImageElement.naturalWidth](Web-API-HTMLImageElement-naturalWidth--f009ebea42.md)
