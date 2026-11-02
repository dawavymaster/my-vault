---
title: 'MDN — HTMLVideoElement: requestPictureInPicture() method'
date: '2026-10-24'
tags:
- research
- studio-knowledge
- mdn
type: imported-reference
source_url: https://developer.mozilla.org/en-US/docs/Web/API/HTMLVideoElement/requestPictureInPicture
source_revision: c6a89971a820ca6b76479a7ffc1b32c09aae2415
source_sha256: 0048c2247d14a9ae47fd5bc1b67f3b4c5175544d7ad49a6f7de7de0b360416c6
review_status: automatically-converted; not individually manually studied
implementation_status: examples not executed
license: CC-BY-SA-2.5 prose; code terms depend on original date
platform: Web APIs and studio tooling; not Roblox APIs
source_prose_words: 231
---

# MDN — HTMLVideoElement: requestPictureInPicture() method

Related: [Topic index](INDEX.md) · [Scope and conversion guide](../READ%20ME.md) · [DOMException](Web-API-DOMException--e2b088cb9e.md) · [Document: exitPictureInPicture() method](Web-API-Document-exitPictureInPicture--6639a3fa28.md) · [Document: pictureInPictureElement property](Web-API-Document-pictureInPictureElement--fc138334cf.md) · [HTMLVideoElement](Web-API-HTMLVideoElement--58d89a788e.md) · [`:picture-in-picture` CSS pseudo-class](../web-css/Web-CSS-Reference-Selectors--picture-in-picture--f99195ccd2.md) · [`<video>` HTML video embed element](../web-html/Web-HTML-Reference-Elements-video--d2898f71cf.md)

> **Evidence:** licensed primary reference, automatically converted from a pinned source. Not a manual study or a tested SMASH implementation. Web-specific syntax must not be pasted into Luau.

## Attribution and scope

Original authors: **MDN contributors**. [Canonical page](https://developer.mozilla.org/en-US/docs/Web/API/HTMLVideoElement/requestPictureInPicture) · [Pinned source](https://github.com/mdn/content/blob/c6a89971a820ca6b76479a7ffc1b32c09aae2415/files/en-us/web/api/htmlvideoelement/requestpictureinpicture/index.md) · [Contributor history](https://github.com/mdn/content/commits/c6a89971a820ca6b76479a7ffc1b32c09aae2415/files/en-us/web/api/htmlvideoelement/requestpictureinpicture/index.md).

Prose and this converted prose derivative: [CC BY-SA 2.5](https://creativecommons.org/licenses/by-sa/2.5/). Code examples have date-dependent CC0 or MIT terms; [complete upstream license](../Records/MDN-LICENSE.txt). Changes: local navigation, provenance metadata, template fallbacks and linked rather than copied media. Dynamic compatibility tables and executable samples are not bundled.

- page-type: `web-api-instance-method`
- browser-compat: `api.HTMLVideoElement.requestPictureInPicture`

## Reference text

The **`requestPictureInPicture()`** method of the [HTMLVideoElement](Web-API-HTMLVideoElement--58d89a788e.md) interface issues an asynchronous request to display the video in picture-in-picture mode.

It's not guaranteed that the video will be put into picture-in-picture.
If permission to enter that mode is granted, the returned [Promise](../web-javascript/Web-JavaScript-Reference-Global_Objects-Promise--2ba1291742.md) will resolve and the video will receive an [enterpictureinpicture](https://developer.mozilla.org/en-US/docs/Web/API/HTMLVideoElement/enterpictureinpicture_event) event to let it know that it's now in picture-in-picture.

## Syntax

```js-nolint
requestPictureInPicture()
```

### Parameters

None.

### Return value

A [Promise](../web-javascript/Web-JavaScript-Reference-Global_Objects-Promise--2ba1291742.md) that will resolve to a [PictureInPictureWindow](https://developer.mozilla.org/en-US/docs/Web/API/PictureInPictureWindow) object that can be used to listen when a user will resize that floating window.

### Exceptions

- `NotSupportedError` [DOMException](Web-API-DOMException--e2b088cb9e.md)
  - : Thrown if the feature is not supported (for example, disabled by a user preference or by a platform limitation).
- `SecurityError` [DOMException](Web-API-DOMException--e2b088cb9e.md)
  - : Thrown if the feature is blocked by a [Permissions Policy](../web-http/Web-HTTP-Guides-Permissions_Policy--0160633b3a.md).
- `InvalidStateError` [DOMException](Web-API-DOMException--e2b088cb9e.md)
  - : Thrown if the video element's `readState` is `HAVE_NOTHING`, or if the video element has no video track, or if the video element's `disablePictureInPicture` attribute is `true`.
- `NotAllowedError` [DOMException](Web-API-DOMException--e2b088cb9e.md)
  - : Thrown if `document.pictureInPictureElement` is `null` and the document does not have [transient activation](https://developer.mozilla.org/en-US/docs/Glossary/transient%20activation).

## Security

[Transient user activation](../web-security/Web-Security-Defenses-User_activation--971dd5fee9.md) is required. The user has to interact with the page or a UI element for this feature to work.

## Examples

This example requests that the video enters Picture-in-Picture mode, and sets an event listener to handle the floating window resizing.

```js
function enterPictureInPicture() {
  videoElement.requestPictureInPicture().then((pictureInPictureWindow) => {
    pictureInPictureWindow.addEventListener("resize", () =>
      onPipWindowResize(),
    );
  });
}
```

## Specifications

[Specification links — open upstream](https://developer.mozilla.org/en-US/docs/Web/API/HTMLVideoElement/requestPictureInPicture)

## Browser compatibility

[Browser compatibility table — open upstream](https://developer.mozilla.org/en-US/docs/Web/API/HTMLVideoElement/requestPictureInPicture)

## See also

- The [video](../web-html/Web-HTML-Reference-Elements-video--d2898f71cf.md) element
- [HTMLVideoElement.disablePictureInPicture](https://developer.mozilla.org/en-US/docs/Web/API/HTMLVideoElement/disablePictureInPicture)
- [Document.pictureInPictureEnabled](https://developer.mozilla.org/en-US/docs/Web/API/Document/pictureInPictureEnabled)
- [Document.exitPictureInPicture()](Web-API-Document-exitPictureInPicture--6639a3fa28.md)
- [Document.pictureInPictureElement](Web-API-Document-pictureInPictureElement--fc138334cf.md)
- [:picture-in-picture](../web-css/Web-CSS-Reference-Selectors--picture-in-picture--f99195ccd2.md)
