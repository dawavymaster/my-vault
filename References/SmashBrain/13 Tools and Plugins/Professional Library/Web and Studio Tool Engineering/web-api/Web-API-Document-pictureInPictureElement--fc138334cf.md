---
title: 'MDN — Document: pictureInPictureElement property'
date: '2026-10-24'
tags:
- research
- studio-knowledge
- mdn
type: imported-reference
source_url: https://developer.mozilla.org/en-US/docs/Web/API/Document/pictureInPictureElement
source_revision: c6a89971a820ca6b76479a7ffc1b32c09aae2415
source_sha256: d01a56cc8c95b9459fffa121781656d80709b5d9c4a4dd357fd45cc0896dff36
review_status: automatically-converted; not individually manually studied
implementation_status: examples not executed
license: CC-BY-SA-2.5 prose; code terms depend on original date
platform: Web APIs and studio tooling; not Roblox APIs
source_prose_words: 158
---

# MDN — Document: pictureInPictureElement property

Related: [Topic index](INDEX.md) · [Scope and conversion guide](../READ%20ME.md) · [Document](Web-API-Document--50ea3a2869.md) · [Document: exitPictureInPicture() method](Web-API-Document-exitPictureInPicture--6639a3fa28.md) · [Element](Web-API-Element--269bf6482f.md) · [HTMLVideoElement: requestPictureInPicture() method](Web-API-HTMLVideoElement-requestPictureInPicture--d0856d6b85.md) · [`:picture-in-picture` CSS pseudo-class](../web-css/Web-CSS-Reference-Selectors--picture-in-picture--f99195ccd2.md)

> **Evidence:** licensed primary reference, automatically converted from a pinned source. Not a manual study or a tested SMASH implementation. Web-specific syntax must not be pasted into Luau.

## Attribution and scope

Original authors: **MDN contributors**. [Canonical page](https://developer.mozilla.org/en-US/docs/Web/API/Document/pictureInPictureElement) · [Pinned source](https://github.com/mdn/content/blob/c6a89971a820ca6b76479a7ffc1b32c09aae2415/files/en-us/web/api/document/pictureinpictureelement/index.md) · [Contributor history](https://github.com/mdn/content/commits/c6a89971a820ca6b76479a7ffc1b32c09aae2415/files/en-us/web/api/document/pictureinpictureelement/index.md).

Prose and this converted prose derivative: [CC BY-SA 2.5](https://creativecommons.org/licenses/by-sa/2.5/). Code examples have date-dependent CC0 or MIT terms; [complete upstream license](../Records/MDN-LICENSE.txt). Changes: local navigation, provenance metadata, template fallbacks and linked rather than copied media. Dynamic compatibility tables and executable samples are not bundled.

- page-type: `web-api-instance-property`
- browser-compat: `api.Document.pictureInPictureElement`

## Reference text

The **`pictureInPictureElement`** read-only property of the [Document](Web-API-Document--50ea3a2869.md) interface returns the [Element](Web-API-Element--269bf6482f.md) that is currently being presented in picture-in-picture mode in this document, or `null` if picture-in-picture mode is not currently in use.

## Value

A reference to the [Element](Web-API-Element--269bf6482f.md) object that's currently in picture-in-picture mode.

Returns `null` if the document has no associated element in picture-in-picture mode. For example, there's no picture-in-picture element, or the element is from an iframe.

Although this property is read-only, it will not throw if it is modified (even in strict mode); the setter is a no-operation and will be ignored.

## Examples

### Basic usage

This example presents a function, `exitPictureInPicture()`, which tests the value returned by `pictureInPictureElement`.
If the document is in picture-in-picture mode (`pictureInPictureElement` isn't `null`), [`Document.exitPictureInPicture()`](Web-API-Document-exitPictureInPicture--6639a3fa28.md) is run to exit picture-in-picture mode.

```js
function exitPictureInPicture() {
  if (document.pictureInPictureElement) {
    document.exitPictureInPicture();
  }
}
```

## Specifications

[Specification links — open upstream](https://developer.mozilla.org/en-US/docs/Web/API/Document/pictureInPictureElement)

## Browser compatibility

[Browser compatibility table — open upstream](https://developer.mozilla.org/en-US/docs/Web/API/Document/pictureInPictureElement)

## See also

- [HTMLVideoElement.requestPictureInPicture()](Web-API-HTMLVideoElement-requestPictureInPicture--d0856d6b85.md)
- [HTMLVideoElement.disablePictureInPicture](https://developer.mozilla.org/en-US/docs/Web/API/HTMLVideoElement/disablePictureInPicture)
- [Document.pictureInPictureEnabled](https://developer.mozilla.org/en-US/docs/Web/API/Document/pictureInPictureEnabled)
- [Document.exitPictureInPicture()](Web-API-Document-exitPictureInPicture--6639a3fa28.md)
- [:picture-in-picture](../web-css/Web-CSS-Reference-Selectors--picture-in-picture--f99195ccd2.md)
