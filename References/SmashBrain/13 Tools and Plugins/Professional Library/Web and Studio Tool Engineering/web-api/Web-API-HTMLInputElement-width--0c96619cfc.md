---
title: 'MDN — HTMLInputElement: width property'
date: '2026-10-24'
tags:
- research
- studio-knowledge
- mdn
type: imported-reference
source_url: https://developer.mozilla.org/en-US/docs/Web/API/HTMLInputElement/width
source_revision: c6a89971a820ca6b76479a7ffc1b32c09aae2415
source_sha256: 15345956f54ca3abd4316d9f0fa16374e8c85f1dda52566f8af6b49849df8cf4
review_status: automatically-converted; not individually manually studied
implementation_status: examples not executed
license: CC-BY-SA-2.5 prose; code terms depend on original date
platform: Web APIs and studio tooling; not Roblox APIs
source_prose_words: 201
---

# MDN — HTMLInputElement: width property

Related: [Topic index](INDEX.md) · [Scope and conversion guide](../READ%20ME.md) · [HTMLButtonElement](Web-API-HTMLButtonElement--784a9da456.md) · [HTMLInputElement](Web-API-HTMLInputElement--598ee3757d.md) · [HTMLInputElement: height property](Web-API-HTMLInputElement-height--a568e208c5.md) · [CSS box sizing](../web-css/Web-CSS-Guides-Box_sizing--0696515fd8.md) · [`width` CSS property](../web-css/Web-CSS-Reference-Properties-width--b5ceaed3be.md) · [`<box-edge>` CSS type](../web-css/Web-CSS-Reference-Values-box-edge--682fba4562.md)

> **Evidence:** licensed primary reference, automatically converted from a pinned source. Not a manual study or a tested SMASH implementation. Web-specific syntax must not be pasted into Luau.

## Attribution and scope

Original authors: **MDN contributors**. [Canonical page](https://developer.mozilla.org/en-US/docs/Web/API/HTMLInputElement/width) · [Pinned source](https://github.com/mdn/content/blob/c6a89971a820ca6b76479a7ffc1b32c09aae2415/files/en-us/web/api/htmlinputelement/width/index.md) · [Contributor history](https://github.com/mdn/content/commits/c6a89971a820ca6b76479a7ffc1b32c09aae2415/files/en-us/web/api/htmlinputelement/width/index.md).

Prose and this converted prose derivative: [CC BY-SA 2.5](https://creativecommons.org/licenses/by-sa/2.5/). Code examples have date-dependent CC0 or MIT terms; [complete upstream license](../Records/MDN-LICENSE.txt). Changes: local navigation, provenance metadata, template fallbacks and linked rather than copied media. Dynamic compatibility tables and executable samples are not bundled.

- page-type: `web-api-instance-property`
- browser-compat: `api.HTMLInputElement.width`

## Reference text

The **`width`** property of the [HTMLInputElement](Web-API-HTMLInputElement--598ee3757d.md) interface specifies the width of a control. It reflects the [input](../web-html/Web-HTML-Reference-Elements-input--468e218f3a.md) element's [`width`](../web-html/Web-HTML-Reference-Elements-input--468e218f3a.md) attribute.

The `width` property is valid for the [`image`](../web-html/Web-HTML-Reference-Elements-input-image--550bb35701.md) type only. It defines the preferred horizontal size of the image button, in pixels. The property value is the width of the [content-box](../web-css/Web-CSS-Reference-Values-box-edge--682fba4562.md) of the rendered button. CSS box model properties impacting the size of the control take precedence.

If no `width` is set and no CSS width properties impact the control, the `width` will be the intrinsic width of the image. If the image didn't load, the value will be the maximum intrinsic width of the `alt` text. The `width` will be `0` if the width is not known; if no `width` is set, no CSS dimensions apply, no image loaded, and either the value of the [alt](https://developer.mozilla.org/en-US/docs/Web/API/HTMLInputElement/alt) is the empty string or no `src` is set.

## Value

A number.

## Examples

```js
const inputElement = document.getElementById("imageButton");
console.log(inputElement.width);
```

## Specifications

[Specification links — open upstream](https://developer.mozilla.org/en-US/docs/Web/API/HTMLInputElement/width)

## Browser compatibility

[Browser compatibility table — open upstream](https://developer.mozilla.org/en-US/docs/Web/API/HTMLInputElement/width)

## See also

- [HTMLInputElement.height](Web-API-HTMLInputElement-height--a568e208c5.md)
- [HTMLInputElement.src](https://developer.mozilla.org/en-US/docs/Web/API/HTMLInputElement/src)
- [HTMLInputElement.alt](https://developer.mozilla.org/en-US/docs/Web/API/HTMLInputElement/alt)
- [HTMLButtonElement](Web-API-HTMLButtonElement--784a9da456.md)
- [button](../web-html/Web-HTML-Reference-Elements-button--7f37a65258.md)
- [input](../web-html/Web-HTML-Reference-Elements-input--468e218f3a.md)
- [img](../web-html/Web-HTML-Reference-Elements-img--54b84efd38.md)
- CSS [inline-size](https://developer.mozilla.org/en-US/docs/Web/CSS/inline-size) property
- CSS [width](../web-css/Web-CSS-Reference-Properties-width--b5ceaed3be.md) property
- CSS [aspect-ratio](https://developer.mozilla.org/en-US/docs/Web/CSS/aspect-ratio) property
- [CSS box sizing](../web-css/Web-CSS-Guides-Box_sizing--0696515fd8.md) module
