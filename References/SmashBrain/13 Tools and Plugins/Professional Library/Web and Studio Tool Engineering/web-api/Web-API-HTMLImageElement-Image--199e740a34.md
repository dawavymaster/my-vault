---
title: 'MDN — HTMLImageElement: Image() constructor'
date: '2026-10-24'
tags:
- research
- studio-knowledge
- mdn
type: imported-reference
source_url: https://developer.mozilla.org/en-US/docs/Web/API/HTMLImageElement/Image
source_revision: c6a89971a820ca6b76479a7ffc1b32c09aae2415
source_sha256: 7e4dfea4a928bbc425ecbffcb2370b685e1fa7558438dfb0c8fd4648b3c474d0
review_status: automatically-converted; not individually manually studied
implementation_status: examples not executed
license: CC-BY-SA-2.5 prose; code terms depend on original date
platform: Web APIs and studio tooling; not Roblox APIs
source_prose_words: 162
---

# MDN — HTMLImageElement: Image() constructor

Related: [Topic index](INDEX.md) · [Scope and conversion guide](../READ%20ME.md) · [Document: createElement() method](Web-API-Document-createElement--9564d3a467.md) · [HTMLImageElement](Web-API-HTMLImageElement--8230010f7f.md) · [HTMLImageElement: height property](Web-API-HTMLImageElement-height--6c6746e2c5.md) · [HTMLImageElement: naturalHeight property](Web-API-HTMLImageElement-naturalHeight--2d7edefffc.md) · [HTMLImageElement: naturalWidth property](Web-API-HTMLImageElement-naturalWidth--f009ebea42.md) · [HTMLImageElement: width property](Web-API-HTMLImageElement-width--a9c3446ef3.md)

> **Evidence:** licensed primary reference, automatically converted from a pinned source. Not a manual study or a tested SMASH implementation. Web-specific syntax must not be pasted into Luau.

## Attribution and scope

Original authors: **MDN contributors**. [Canonical page](https://developer.mozilla.org/en-US/docs/Web/API/HTMLImageElement/Image) · [Pinned source](https://github.com/mdn/content/blob/c6a89971a820ca6b76479a7ffc1b32c09aae2415/files/en-us/web/api/htmlimageelement/image/index.md) · [Contributor history](https://github.com/mdn/content/commits/c6a89971a820ca6b76479a7ffc1b32c09aae2415/files/en-us/web/api/htmlimageelement/image/index.md).

Prose and this converted prose derivative: [CC BY-SA 2.5](https://creativecommons.org/licenses/by-sa/2.5/). Code examples have date-dependent CC0 or MIT terms; [complete upstream license](../Records/MDN-LICENSE.txt). Changes: local navigation, provenance metadata, template fallbacks and linked rather than copied media. Dynamic compatibility tables and executable samples are not bundled.

- page-type: `web-api-constructor`
- browser-compat: `api.HTMLImageElement.Image`

## Reference text

The **`Image()`**
constructor creates a new [HTMLImageElement](Web-API-HTMLImageElement--8230010f7f.md) instance. It is functionally
equivalent to [document.createElement('img')](Web-API-Document-createElement--9564d3a467.md).

> [!NOTE]
> This function should not be confused with the CSS [`image()`](../web-css/Web-CSS-Reference-Values-image-image--1ede4ac113.md) function.

## Syntax

```js-nolint
new Image()
new Image(width)
new Image(width, height)
```

### Parameters

- `width` *[optional]*
  - : The width of the image (i.e., the value for the [`width`](../web-html/Web-HTML-Reference-Elements-img--54b84efd38.md)
    attribute).
- `height` *[optional]*
  - : The height of the image (i.e., the value for the [`height`](../web-html/Web-HTML-Reference-Elements-img--54b84efd38.md)
    attribute).

## Usage note

The entire bitmap is loaded regardless of the sizes specified in the constructor. The
size specified in the constructor is reflected through the properties
[HTMLImageElement.width](Web-API-HTMLImageElement-width--a9c3446ef3.md) and [HTMLImageElement.height](Web-API-HTMLImageElement-height--6c6746e2c5.md) of the
resulting instance. The intrinsic width and height of the image in CSS pixels are
reflected through the properties [HTMLImageElement.naturalWidth](Web-API-HTMLImageElement-naturalWidth--f009ebea42.md) and
[HTMLImageElement.naturalHeight](Web-API-HTMLImageElement-naturalHeight--2d7edefffc.md). If no size is specified in the
constructor both pairs of properties have the same values.

## Examples

```js
const myImage = new Image(100, 200);
myImage.src = "picture.jpg";
document.body.appendChild(myImage);
```

This would be the equivalent of defining the following HTML tag inside the
[body](../web-html/Web-HTML-Reference-Elements-body--4ad1ad4015.md):

```html
<img width="100" height="200" src="picture.jpg" />
```

## Specifications

[Specification links — open upstream](https://developer.mozilla.org/en-US/docs/Web/API/HTMLImageElement/Image)

## Browser compatibility

[Browser compatibility table — open upstream](https://developer.mozilla.org/en-US/docs/Web/API/HTMLImageElement/Image)
