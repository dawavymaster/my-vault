---
title: 'MDN — Document: exitPictureInPicture() method'
date: '2026-10-24'
tags:
- research
- studio-knowledge
- mdn
type: imported-reference
source_url: https://developer.mozilla.org/en-US/docs/Web/API/Document/exitPictureInPicture
source_revision: c6a89971a820ca6b76479a7ffc1b32c09aae2415
source_sha256: feaf46905a9292040de47addcbc795e39df12c45afe28c321d2ccbb23c3f2d21
review_status: automatically-converted; not individually manually studied
implementation_status: examples not executed
license: CC-BY-SA-2.5 prose; code terms depend on original date
platform: Web APIs and studio tooling; not Roblox APIs
source_prose_words: 177
---

# MDN — Document: exitPictureInPicture() method

Related: [Topic index](INDEX.md) · [Scope and conversion guide](../READ%20ME.md) · [DOMException](Web-API-DOMException--e2b088cb9e.md) · [Document](Web-API-Document--50ea3a2869.md) · [Document: pictureInPictureElement property](Web-API-Document-pictureInPictureElement--fc138334cf.md) · [HTMLVideoElement](Web-API-HTMLVideoElement--58d89a788e.md) · [HTMLVideoElement: requestPictureInPicture() method](Web-API-HTMLVideoElement-requestPictureInPicture--d0856d6b85.md) · [Picture-in-Picture API](Web-API-Picture-in-Picture_API--962b0300bc.md)

> **Evidence:** licensed primary reference, automatically converted from a pinned source. Not a manual study or a tested SMASH implementation. Web-specific syntax must not be pasted into Luau.

## Attribution and scope

Original authors: **MDN contributors**. [Canonical page](https://developer.mozilla.org/en-US/docs/Web/API/Document/exitPictureInPicture) · [Pinned source](https://github.com/mdn/content/blob/c6a89971a820ca6b76479a7ffc1b32c09aae2415/files/en-us/web/api/document/exitpictureinpicture/index.md) · [Contributor history](https://github.com/mdn/content/commits/c6a89971a820ca6b76479a7ffc1b32c09aae2415/files/en-us/web/api/document/exitpictureinpicture/index.md).

Prose and this converted prose derivative: [CC BY-SA 2.5](https://creativecommons.org/licenses/by-sa/2.5/). Code examples have date-dependent CC0 or MIT terms; [complete upstream license](../Records/MDN-LICENSE.txt). Changes: local navigation, provenance metadata, template fallbacks and linked rather than copied media. Dynamic compatibility tables and executable samples are not bundled.

- page-type: `web-api-instance-method`
- browser-compat: `api.Document.exitPictureInPicture`

## Reference text

The **`exitPictureInPicture()`** method of the [Document](Web-API-Document--50ea3a2869.md) interface requests that a video contained in this document, which is currently floating, be taken out of picture-in-picture mode.

This attempts to reverse the effects of a previous call to [HTMLVideoElement.requestPictureInPicture()](Web-API-HTMLVideoElement-requestPictureInPicture--d0856d6b85.md), restoring the video back into the website flow.

## Syntax

```js-nolint
exitPictureInPicture()
```

### Parameters

None.

### Return value

A [Promise](../web-javascript/Web-JavaScript-Reference-Global_Objects-Promise--2ba1291742.md), which is resolved once the [user agent](https://developer.mozilla.org/en-US/docs/Glossary/user%20agent) has finished exiting picture-in-picture mode.
If an error occurs while attempting to exit picture-in-picture mode, the `catch()` handler for the promise is called.

### Exceptions

- `InvalidStateError` [DOMException](Web-API-DOMException--e2b088cb9e.md)
  - : Thrown if `document.pictureInPictureElement` is `null`.

## Examples

### Basic usage

This example causes the current document to exit picture-in-picture mode whenever the mouse button is clicked within it.

```js
document.onclick = (event) => {
  if (document.pictureInPictureElement) {
    document
      .exitPictureInPicture()
      .then(() => console.log("Document Exited from Picture-in-Picture mode"))
      .catch((err) => console.error(err));
  } else {
    video.requestPictureInPicture();
  }
};
```

Note that if you want to track which video on your page is currently playing in picture-in-picture mode, you should listen to the `enterpictureinpicture` and `leavepictureinpicture` events on the [HTMLVideoElement](Web-API-HTMLVideoElement--58d89a788e.md) element(s) in question.
Alternatively, you can check whether [Document.pictureInPictureElement](Web-API-Document-pictureInPictureElement--fc138334cf.md) refers to the current [HTMLVideoElement](Web-API-HTMLVideoElement--58d89a788e.md) element.

## Specifications

[Specification links — open upstream](https://developer.mozilla.org/en-US/docs/Web/API/Document/exitPictureInPicture)

## Browser compatibility

[Browser compatibility table — open upstream](https://developer.mozilla.org/en-US/docs/Web/API/Document/exitPictureInPicture)

## See also

- [HTMLVideoElement.requestPictureInPicture()](Web-API-HTMLVideoElement-requestPictureInPicture--d0856d6b85.md)
- [HTMLVideoElement.disablePictureInPicture](https://developer.mozilla.org/en-US/docs/Web/API/HTMLVideoElement/disablePictureInPicture)
- [Document.pictureInPictureEnabled](https://developer.mozilla.org/en-US/docs/Web/API/Document/pictureInPictureEnabled)
- [Document.pictureInPictureElement](Web-API-Document-pictureInPictureElement--fc138334cf.md)
- [:picture-in-picture](../web-css/Web-CSS-Reference-Selectors--picture-in-picture--f99195ccd2.md)
- [Picture-in-Picture events](Web-API-Picture-in-Picture_API--962b0300bc.md)
