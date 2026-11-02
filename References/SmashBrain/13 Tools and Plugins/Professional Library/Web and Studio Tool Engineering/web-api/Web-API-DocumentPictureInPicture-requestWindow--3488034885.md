---
title: 'MDN — DocumentPictureInPicture: requestWindow() method'
date: '2026-10-24'
tags:
- research
- studio-knowledge
- mdn
type: imported-reference
source_url: https://developer.mozilla.org/en-US/docs/Web/API/DocumentPictureInPicture/requestWindow
source_revision: c6a89971a820ca6b76479a7ffc1b32c09aae2415
source_sha256: 8cbc775169d3fb9b90e346e8dc2ee5b8c4433a9b8a971db0a55652e0149d05c4
review_status: automatically-converted; not individually manually studied
implementation_status: examples not executed
license: CC-BY-SA-2.5 prose; code terms depend on original date
platform: Web APIs and studio tooling; not Roblox APIs
source_prose_words: 471
---

# MDN — DocumentPictureInPicture: requestWindow() method

Related: [Topic index](INDEX.md) · [Scope and conversion guide](../READ%20ME.md) · [Transient activation](../glossary/Glossary-Transient_activation--246fe34a03.md) · [DOMException](Web-API-DOMException--e2b088cb9e.md) · [Using the Document Picture-in-Picture API](Web-API-Document_Picture-in-Picture_API-Using--54ec14fbed.md) · [Window](Web-API-Window--0813be973f.md) · [Promise](../web-javascript/Web-JavaScript-Reference-Global_Objects-Promise--2ba1291742.md) · [RangeError](../web-javascript/Web-JavaScript-Reference-Global_Objects-RangeError--e552f82174.md)

> **Evidence:** licensed primary reference, automatically converted from a pinned source. Not a manual study or a tested SMASH implementation. Web-specific syntax must not be pasted into Luau.

## Attribution and scope

Original authors: **MDN contributors**. [Canonical page](https://developer.mozilla.org/en-US/docs/Web/API/DocumentPictureInPicture/requestWindow) · [Pinned source](https://github.com/mdn/content/blob/c6a89971a820ca6b76479a7ffc1b32c09aae2415/files/en-us/web/api/documentpictureinpicture/requestwindow/index.md) · [Contributor history](https://github.com/mdn/content/commits/c6a89971a820ca6b76479a7ffc1b32c09aae2415/files/en-us/web/api/documentpictureinpicture/requestwindow/index.md).

Prose and this converted prose derivative: [CC BY-SA 2.5](https://creativecommons.org/licenses/by-sa/2.5/). Code examples have date-dependent CC0 or MIT terms; [complete upstream license](../Records/MDN-LICENSE.txt). Changes: local navigation, provenance metadata, template fallbacks and linked rather than copied media. Dynamic compatibility tables and executable samples are not bundled.

- page-type: `web-api-instance-method`
- browser-compat: `api.DocumentPictureInPicture.requestWindow`

## Reference text

*[secure context required]*

The **`requestWindow()`** method of the
[DocumentPictureInPicture](https://developer.mozilla.org/en-US/docs/Web/API/DocumentPictureInPicture) interface opens the Picture-in-Picture window for the current main browsing context. It returns a [Promise](../web-javascript/Web-JavaScript-Reference-Global_Objects-Promise--2ba1291742.md) that fulfills with a [Window](Web-API-Window--0813be973f.md) instance representing the browsing context inside the Picture-in-Picture window.

The `requestWindow()` method requires [transient activation](../glossary/Glossary-Transient_activation--246fe34a03.md), i.e., it must be invoked in response to a user action such as a mouse click or button press.

## Syntax

```js-nolint
requestWindow()
requestWindow(options)
```

### Parameters

- `options` *[optional]*
  - : An options object containing the following properties:
    - `disallowReturnToOpener` *[optional]*
      - : A boolean value. When set to `true`, this option hints to the browser that it should not display a UI control that enables the user to return to the originating tab and close the Picture-in-Picture window. Defaults to `false`.

        For example, in Chrome's implementation of this feature, the provided UI control is a "back to tab" button in the Picture-in-Picture window's top bar:

        [Source image: browser window containing an embedded video player and multiple control buttons, with a back to tab button in the top bar, highlighted with a red box](https://developer.mozilla.org/en-US/docs/Web/API/DocumentPictureInPicture/requestWindow/back-to-tab-button.png)

    - `height` *[optional]*
      - : A non-negative number representing the height to set for the Picture-in-Picture window's viewport, in pixels. Defaults to `0`.
    - `preferInitialWindowPlacement` *[optional]*
      - : A boolean value, which defaults to `false`. When set to `true`, it causes the Picture-in-Picture window to always appear back at the position and size it initially opened at, when it is closed and then reopened. By contrast, if `preferInitialWindowPlacement` is `false` the Picture-in-Picture window's size and position will be remembered when closed and reopened — it will reopen at its previous position and size, for example as set by the user.

    - `width` *[optional]*
      - : A non-negative number representing the width to set for the Picture-in-Picture window's viewport, in pixels. Defaults to `0`.

> [!NOTE]
> If one of `height` or `width` is specified, the other one must be too, otherwise an error is thrown. If both values are not specified, specified as 0, or set too large, the browser will clamp or ignore the values as appropriate to provide a reasonable user experience. The clamped size will vary depending on implementation, display size, and other factors.

### Return value

A [Promise](../web-javascript/Web-JavaScript-Reference-Global_Objects-Promise--2ba1291742.md) that fulfills with a [Window](Web-API-Window--0813be973f.md) object instance representing the browsing context inside the Picture-in-Picture window.

### Exceptions

- `NotSupportedError` [DOMException](Web-API-DOMException--e2b088cb9e.md)
  - : Thrown if the API has been explicitly disabled (for example via browser settings).
- `NotAllowedError` [DOMException](Web-API-DOMException--e2b088cb9e.md)
  - : Thrown if:
    - `requestWindow()` is not called from a top-level `window` object.
    - `requestWindow()` is called from the `window` object of the Picture-in-Picture window (i.e., [DocumentPictureInPicture.window](https://developer.mozilla.org/en-US/docs/Web/API/DocumentPictureInPicture/window)).
    - `requestWindow()` is called without [transient activation](../glossary/Glossary-Transient_activation--246fe34a03.md).
- [RangeError](../web-javascript/Web-JavaScript-Reference-Global_Objects-RangeError--e552f82174.md)
  - : Thrown if only one of `height` and `width` are set, or if `height` and `width` are set with negative values.

## Examples

```js
const videoPlayer = document.getElementById("player");

// …

// Open a Picture-in-Picture window with all options set
const pipWindow = await window.documentPictureInPicture.requestWindow({
  width: videoPlayer.clientWidth,
  height: videoPlayer.clientHeight,
  disallowReturnToOpener: true,
  preferInitialWindowPlacement: true,
});

// …
```

## Specifications

[Specification links — open upstream](https://developer.mozilla.org/en-US/docs/Web/API/DocumentPictureInPicture/requestWindow)

## Browser compatibility

[Browser compatibility table — open upstream](https://developer.mozilla.org/en-US/docs/Web/API/DocumentPictureInPicture/requestWindow)

## See also

- [Document Picture-in-Picture API](https://developer.mozilla.org/en-US/docs/Web/API/Document%20Picture-in-Picture%20API)
- [Using the Document Picture-in-Picture API](Web-API-Document_Picture-in-Picture_API-Using--54ec14fbed.md)
