---
title: MDN — Picture-in-Picture API
date: '2026-10-24'
tags:
- research
- studio-knowledge
- mdn
type: imported-reference
source_url: https://developer.mozilla.org/en-US/docs/Web/API/Picture-in-Picture_API
source_revision: c6a89971a820ca6b76479a7ffc1b32c09aae2415
source_sha256: 76a050f4c530c4c1e62e8d38382e4f63c416a463e233c9b106c4799986c44083
review_status: automatically-converted; not individually manually studied
implementation_status: examples not executed
license: CC-BY-SA-2.5 prose; code terms depend on original date
platform: Web APIs and studio tooling; not Roblox APIs
source_prose_words: 1043
---

# MDN — Picture-in-Picture API

Related: [Topic index](INDEX.md) · [Scope and conversion guide](../READ%20ME.md) · [Document](Web-API-Document--50ea3a2869.md) · [Document: exitPictureInPicture() method](Web-API-Document-exitPictureInPicture--6639a3fa28.md) · [Document: pictureInPictureElement property](Web-API-Document-pictureInPictureElement--fc138334cf.md) · [Document Picture-in-Picture API](Web-API-Document_Picture-in-Picture_API--6777910169.md) · [Element](Web-API-Element--269bf6482f.md) · [HTMLVideoElement](Web-API-HTMLVideoElement--58d89a788e.md)

> **Evidence:** licensed primary reference, automatically converted from a pinned source. Not a manual study or a tested SMASH implementation. Web-specific syntax must not be pasted into Luau.

## Attribution and scope

Original authors: **MDN contributors**. [Canonical page](https://developer.mozilla.org/en-US/docs/Web/API/Picture-in-Picture_API) · [Pinned source](https://github.com/mdn/content/blob/c6a89971a820ca6b76479a7ffc1b32c09aae2415/files/en-us/web/api/picture-in-picture_api/index.md) · [Contributor history](https://github.com/mdn/content/commits/c6a89971a820ca6b76479a7ffc1b32c09aae2415/files/en-us/web/api/picture-in-picture_api/index.md).

Prose and this converted prose derivative: [CC BY-SA 2.5](https://creativecommons.org/licenses/by-sa/2.5/). Code examples have date-dependent CC0 or MIT terms; [complete upstream license](../Records/MDN-LICENSE.txt). Changes: local navigation, provenance metadata, template fallbacks and linked rather than copied media. Dynamic compatibility tables and executable samples are not bundled.

- page-type: `web-api-overview`
- browser-compat: `api.PictureInPictureWindow`

## Reference text

[MDN DefaultAPISidebar — Picture-in-Picture API](https://developer.mozilla.org/en-US/docs/Web/API/Picture-in-Picture_API)

The **Picture-in-Picture API** enables websites to create a floating, always-on-top video window.
This allows users to continue consuming media while they interact with other sites or applications on their device.

> [!NOTE]
> You can run code when the always-on-top window is programmatically opened, using the [enterpictureinpicture](https://developer.mozilla.org/en-US/docs/Web/API/HTMLVideoElement/enterpictureinpicture_event) event. However, this event isn't fired when the browser itself (rather than your code) triggers moving content into the always-on-top window. This can occur, for example, due to the content being occluded, by the displayed tab being switched, or by the user selecting a "picture-in-picture" option from a video's context menu or the browser chrome.
>
> To run code in response to such actions, set up a media session action handler using [MediaSession.setActionHandler()](Web-API-MediaSession-setActionHandler--a353f1496b.md) with a `type` of `enterpictureinpicture`.

> [!NOTE]
> The [Document Picture-in-Picture API](Web-API-Document_Picture-in-Picture_API--6777910169.md) extends the Picture-in-Picture API to allow the always-on-top window to be populated with _any_ arbitrary HTML content, not just a video.

## Concepts and usage

It is often helpful to play video in a separate window to the rest of your website, allowing you to continue to watch while keeping associated app content in view, or even to view some other website.
You could achieve this by just opening a regular new browser window, but this has two major issues:

1. You have to handle sharing of state information between the two windows.
2. The additional app window doesn't always stay on top, and can therefore get hidden by other windows.

The Picture-in-Picture API for `<video>` solves these problems, managing most of the complexity of placing a single [video](../web-html/Web-HTML-Reference-Elements-video--d2898f71cf.md) element into a separate always-on-top window.

### Adding controls

If media action handlers have been set via the [Media Session API](Web-API-Media_Session_API--22e15a4862.md), then appropriate controls for those actions will be added by the browser to the picture-in-picture overlay. For example, if a `"nexttrack"` action has been set, then a skip button might be displayed in the picture-in-picture view. There is no support for adding custom HTML buttons or controls.

### Controlling styling

The [:picture-in-picture](../web-css/Web-CSS-Reference-Selectors--picture-in-picture--f99195ccd2.md) [CSS](../web-css/Web-CSS--2f6ea8623d.md) [pseudo-class](../web-css/Web-CSS-Reference-Selectors-Pseudo-classes--ab576c8b21.md) matches the video element currently in picture-in-picture mode, allowing you to configure your stylesheets to automatically adjust the size, style, or layout of content when a video switches back and forth between picture-in-picture and traditional presentation modes.

### Security considerations

The availability of picture-in-picture mode can be controlled using [Permissions Policy](../web-http/Web-HTTP-Guides-Permissions_Policy--0160633b3a.md). The picture-in-picture mode feature is identified by the string `"picture-in-picture"`, with a default allowlist value of `*`, meaning that picture-in-picture mode is permitted in top-level document contexts, as well as to nested browsing contexts loaded from the same origin as the top-most document.

## Interfaces

- [PictureInPictureWindow](https://developer.mozilla.org/en-US/docs/Web/API/PictureInPictureWindow)
  - : Represents the floating video window; contains [width](https://developer.mozilla.org/en-US/docs/Web/API/PictureInPictureWindow/width) and [height](https://developer.mozilla.org/en-US/docs/Web/API/PictureInPictureWindow/height) properties, and an [onresize](https://developer.mozilla.org/en-US/docs/Web/API/PictureInPictureWindow/resize_event) event handler property.
- [PictureInPictureEvent](https://developer.mozilla.org/en-US/docs/Web/API/PictureInPictureEvent)
  - : Represents picture-in-picture-related events, including [enterpictureinpicture](https://developer.mozilla.org/en-US/docs/Web/API/HTMLVideoElement/enterpictureinpicture_event), [leavepictureinpicture](https://developer.mozilla.org/en-US/docs/Web/API/HTMLVideoElement/leavepictureinpicture_event) and [resize](https://developer.mozilla.org/en-US/docs/Web/API/PictureInPictureWindow/resize_event).

## Instance methods

The Picture-in-Picture API adds methods to the [HTMLVideoElement](Web-API-HTMLVideoElement--58d89a788e.md) and [Document](Web-API-Document--50ea3a2869.md) interfaces to allow toggling of the floating video window.

### Instance methods on the HTMLVideoElement interface

- [HTMLVideoElement.requestPictureInPicture()](Web-API-HTMLVideoElement-requestPictureInPicture--d0856d6b85.md)
  - : Requests that the user agent enters the video into picture-in-picture mode

### Instance methods on the Document interface

- [Document.exitPictureInPicture()](Web-API-Document-exitPictureInPicture--6639a3fa28.md)
  - : Requests that the user agent returns the element in picture-in-picture mode back into its original box.

## Instance properties

The Picture-in-Picture API augments the [HTMLVideoElement](Web-API-HTMLVideoElement--58d89a788e.md), [Document](Web-API-Document--50ea3a2869.md), and [ShadowRoot](Web-API-ShadowRoot--5907a1a93f.md) interfaces with properties that can be used to determine if the floating video window mode is supported and available, if picture-in-picture mode is currently active, and which video is floating.

### Instance properties on the HTMLVideoElement interface

- [HTMLVideoElement.disablePictureInPicture](https://developer.mozilla.org/en-US/docs/Web/API/HTMLVideoElement/disablePictureInPicture)
  - : The `disablePictureInPicture` property will provide a hint to the user agent to not suggest the picture-in-picture to users or to request it automatically.

### Instance properties on the Document interface

- [Document.pictureInPictureEnabled](https://developer.mozilla.org/en-US/docs/Web/API/Document/pictureInPictureEnabled)
  - : The `pictureInPictureEnabled` property tells you whether or not it is possible to engage picture-in-picture mode. This is `false` if picture-in-picture mode is not available for any reason (e.g., the [`"picture-in-picture"` feature](https://developer.mozilla.org/en-US/docs/Web/HTTP/Reference/Headers/Permissions-Policy/picture-in-picture) has been disallowed, or picture-in-picture mode is not supported).

### Instance properties on the Document or ShadowRoot interfaces

- [Document.pictureInPictureElement](Web-API-Document-pictureInPictureElement--fc138334cf.md) / [ShadowRoot.pictureInPictureElement](https://developer.mozilla.org/en-US/docs/Web/API/ShadowRoot/pictureInPictureElement)
  - : The `pictureInPictureElement` property tells you which [Element](Web-API-Element--269bf6482f.md) is currently being displayed in the floating window (or in the shadow DOM). If this is `null`, the document (or shadow DOM) has no node currently in picture-in-picture mode.

## Events

_The Picture-in-Picture API defines three events, which can be used to detect when picture-in-picture mode is toggled and when the floating video window is resized._

- [enterpictureinpicture](https://developer.mozilla.org/en-US/docs/Web/API/HTMLVideoElement/enterpictureinpicture_event)
  - : Sent to a [HTMLVideoElement](Web-API-HTMLVideoElement--58d89a788e.md) when it enters picture-in-picture mode.
- [leavepictureinpicture](https://developer.mozilla.org/en-US/docs/Web/API/HTMLVideoElement/leavepictureinpicture_event)
  - : Sent to a [HTMLVideoElement](Web-API-HTMLVideoElement--58d89a788e.md) when it leaves picture-in-picture mode.
- [resize](https://developer.mozilla.org/en-US/docs/Web/API/PictureInPictureWindow/resize_event)
  - : Sent to a [PictureInPictureWindow](https://developer.mozilla.org/en-US/docs/Web/API/PictureInPictureWindow) when it changes size.

## Examples

### Toggling picture-in-picture mode

In this example, we have a [video](../web-html/Web-HTML-Reference-Elements-video--d2898f71cf.md) element in a web page, a [button](../web-html/Web-HTML-Reference-Elements-button--7f37a65258.md) to toggle picture-in-picture, and an element to log information relevant for the example.
The [button](../web-html/Web-HTML-Reference-Elements-button--7f37a65258.md) element is `disabled` initially until we've determined browser support.

```html
<video
  src="/shared-assets/videos/friday.mp4"
  id="video"
  muted
  controls
  loop
  width="300"></video>

<button id="pip-button" disabled>Toggle PiP</button>
<pre id="log"></pre>
```

```css hidden
body {
  font:
    14px "Open Sans",
    sans-serif;
  padding: 0.5em;
}

button {
  display: block;
  margin-block: 1rem;
}
```

We first check if the browser supports PiP with `document.pictureInPictureEnabled`, and if it's not supported, we log that information to the `<pre>` element.
If it is available in the browser, we can enable the toggle to enter and exit PiP.

For the controls, an event listener on the [button](../web-html/Web-HTML-Reference-Elements-button--7f37a65258.md) element calls a `togglePictureInPicture()` function that we've defined.
In `togglePictureInPicture()`, an `if` statement checks the value of the [document](Web-API-Document--50ea3a2869.md)'s `pictureInPictureElement` attribute.

- If the value is `null`, no video is in a floating window, so we can request the video to enter picture-in-picture mode.
  We do that by calling [HTMLVideoElement.requestPictureInPicture()](Web-API-HTMLVideoElement-requestPictureInPicture--d0856d6b85.md) on the [video](../web-html/Web-HTML-Reference-Elements-video--d2898f71cf.md) element.
- If the value is not `null`, an element is currently in picture-in-picture mode.
  We can then call [document.exitPictureInPicture()](Web-API-Document-exitPictureInPicture--6639a3fa28.md) to bring the video back into its initial box, exiting picture-in-picture mode.

```js
const video = document.getElementById("video");
const pipButton = document.getElementById("pip-button");
const log = document.getElementById("log");

if (document.pictureInPictureEnabled) {
  pipButton.removeAttribute("disabled");
} else {
  log.innerText = "PiP not supported. Check browser compatibility for details.";
}

function togglePictureInPicture() {
  if (document.pictureInPictureElement) {
    document.exitPictureInPicture();
  } else {
    video.requestPictureInPicture();
  }
}

pipButton.addEventListener("click", togglePictureInPicture);
```

```css
:picture-in-picture {
  outline: 5px dashed green;
}
```

Clicking the "Toggle PiP" button lets the user toggle between playing the video in the page and in a floating window:

[Interactive live sample — open upstream](https://developer.mozilla.org/en-US/docs/Web/API/Picture-in-Picture_API)

## Specifications

[Specification links — open upstream](https://developer.mozilla.org/en-US/docs/Web/API/Picture-in-Picture_API)

## Browser compatibility

[Browser compatibility table — open upstream](https://developer.mozilla.org/en-US/docs/Web/API/Picture-in-Picture_API)

## See also

- [HTMLVideoElement.requestPictureInPicture()](Web-API-HTMLVideoElement-requestPictureInPicture--d0856d6b85.md)
- [HTMLVideoElement.disablePictureInPicture](https://developer.mozilla.org/en-US/docs/Web/API/HTMLVideoElement/disablePictureInPicture)
- [Document.pictureInPictureEnabled](https://developer.mozilla.org/en-US/docs/Web/API/Document/pictureInPictureEnabled)
- [Document.exitPictureInPicture()](Web-API-Document-exitPictureInPicture--6639a3fa28.md)
- [Document.pictureInPictureElement](Web-API-Document-pictureInPictureElement--fc138334cf.md)
- [:picture-in-picture](../web-css/Web-CSS-Reference-Selectors--picture-in-picture--f99195ccd2.md)
- The [Document Picture-in-Picture API](Web-API-Document_Picture-in-Picture_API--6777910169.md)
