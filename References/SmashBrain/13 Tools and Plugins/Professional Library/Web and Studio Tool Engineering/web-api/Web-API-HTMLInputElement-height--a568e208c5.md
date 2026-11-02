---
title: 'MDN — HTMLInputElement: height property'
date: '2026-10-24'
tags:
- research
- studio-knowledge
- mdn
type: imported-reference
source_url: https://developer.mozilla.org/en-US/docs/Web/API/HTMLInputElement/height
source_revision: c6a89971a820ca6b76479a7ffc1b32c09aae2415
source_sha256: 62a024749970dedad1e2769adb4051f9eeb1925797305108b4af2fc2fa7ad4cd
review_status: automatically-converted; not individually manually studied
implementation_status: examples not executed
license: CC-BY-SA-2.5 prose; code terms depend on original date
platform: Web APIs and studio tooling; not Roblox APIs
source_prose_words: 194
---

# MDN — HTMLInputElement: height property

Related: [Topic index](INDEX.md) · [Scope and conversion guide](../READ%20ME.md) · [HTMLButtonElement](Web-API-HTMLButtonElement--784a9da456.md) · [HTMLInputElement](Web-API-HTMLInputElement--598ee3757d.md) · [HTMLInputElement: width property](Web-API-HTMLInputElement-width--0c96619cfc.md) · [CSS box sizing](../web-css/Web-CSS-Guides-Box_sizing--0696515fd8.md) · [`height` CSS property](../web-css/Web-CSS-Reference-Properties-height--40f535d07f.md) · [`<button>` HTML button element](../web-html/Web-HTML-Reference-Elements-button--7f37a65258.md)

> **Evidence:** licensed primary reference, automatically converted from a pinned source. Not a manual study or a tested SMASH implementation. Web-specific syntax must not be pasted into Luau.

## Attribution and scope

Original authors: **MDN contributors**. [Canonical page](https://developer.mozilla.org/en-US/docs/Web/API/HTMLInputElement/height) · [Pinned source](https://github.com/mdn/content/blob/c6a89971a820ca6b76479a7ffc1b32c09aae2415/files/en-us/web/api/htmlinputelement/height/index.md) · [Contributor history](https://github.com/mdn/content/commits/c6a89971a820ca6b76479a7ffc1b32c09aae2415/files/en-us/web/api/htmlinputelement/height/index.md).

Prose and this converted prose derivative: [CC BY-SA 2.5](https://creativecommons.org/licenses/by-sa/2.5/). Code examples have date-dependent CC0 or MIT terms; [complete upstream license](../Records/MDN-LICENSE.txt). Changes: local navigation, provenance metadata, template fallbacks and linked rather than copied media. Dynamic compatibility tables and executable samples are not bundled.

- page-type: `web-api-instance-property`
- browser-compat: `api.HTMLInputElement.height`

## Reference text

The **`height`** property of the [HTMLInputElement](Web-API-HTMLInputElement--598ee3757d.md) interface specifies the height of a control. It reflects the [input](../web-html/Web-HTML-Reference-Elements-input--468e218f3a.md) element's [`height`](../web-html/Web-HTML-Reference-Elements-input--468e218f3a.md) attribute.

The `height` property is valid for the [`image`](../web-html/Web-HTML-Reference-Elements-input-image--550bb35701.md) type only. It defines the vertical dimension of the image button, in pixels. If CSS sizing properties apply to the control, the value is the height of the content box of the rendered control, not the value of the `height` attribute. If no `height` is set and CSS does not impact the control's size, the `height` will be the intrinsic height of the image. If the image didn't load, the value will be the height of the `alt` text. The `height` will be `0` if the height is not known; if no `height` is set, CSS doesn't impact the height, the image didn't load, and either the value of the [alt](https://developer.mozilla.org/en-US/docs/Web/API/HTMLInputElement/alt) is the empty string or no `src` is set.

## Value

A number.

## Examples

```js
const inputElement = document.getElementById("imageButton");
console.log(inputElement.height);
```

## Specifications

[Specification links — open upstream](https://developer.mozilla.org/en-US/docs/Web/API/HTMLInputElement/height)

## Browser compatibility

[Browser compatibility table — open upstream](https://developer.mozilla.org/en-US/docs/Web/API/HTMLInputElement/height)

## See also

- [HTMLInputElement.width](Web-API-HTMLInputElement-width--0c96619cfc.md)
- [HTMLInputElement.src](https://developer.mozilla.org/en-US/docs/Web/API/HTMLInputElement/src)
- [HTMLInputElement.alt](https://developer.mozilla.org/en-US/docs/Web/API/HTMLInputElement/alt)
- [HTMLButtonElement](Web-API-HTMLButtonElement--784a9da456.md)
- [button](../web-html/Web-HTML-Reference-Elements-button--7f37a65258.md)
- [input](../web-html/Web-HTML-Reference-Elements-input--468e218f3a.md)
- [img](../web-html/Web-HTML-Reference-Elements-img--54b84efd38.md)
- CSS [inline-size](https://developer.mozilla.org/en-US/docs/Web/CSS/inline-size) property
- CSS [height](../web-css/Web-CSS-Reference-Properties-height--40f535d07f.md) property
- CSS [aspect-ratio](https://developer.mozilla.org/en-US/docs/Web/CSS/aspect-ratio) property
- [CSS box sizing](../web-css/Web-CSS-Guides-Box_sizing--0696515fd8.md) module
