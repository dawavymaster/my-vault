---
title: MDN — Screen Capture API
date: '2026-10-24'
tags:
- research
- studio-knowledge
- mdn
type: imported-reference
source_url: https://developer.mozilla.org/en-US/docs/Web/API/Screen_Capture_API
source_revision: c6a89971a820ca6b76479a7ffc1b32c09aae2415
source_sha256: dcb08a001cbe9b3f913c2148d679f9bf4d7bfb4d75b7d8f1e39929dc305db4ec
review_status: automatically-converted; not individually manually studied
implementation_status: examples not executed
license: CC-BY-SA-2.5 prose; code terms depend on original date
platform: Web APIs and studio tooling; not Roblox APIs
source_prose_words: 1075
---

# MDN — Screen Capture API

Related: [Topic index](INDEX.md) · [Scope and conversion guide](../READ%20ME.md) · [Transient activation](../glossary/Glossary-Transient_activation--246fe34a03.md) · [CaptureController](Web-API-CaptureController--9b4921e5f7.md) · [CaptureController: decreaseZoomLevel() method](Web-API-CaptureController-decreaseZoomLevel--f4ffc88fc0.md) · [CaptureController: forwardWheel() method](Web-API-CaptureController-forwardWheel--9ed7778d30.md) · [CaptureController: increaseZoomLevel() method](Web-API-CaptureController-increaseZoomLevel--f693a7cae4.md) · [CaptureController: resetZoomLevel() method](Web-API-CaptureController-resetZoomLevel--e4bdaf9d3e.md)

> **Evidence:** licensed primary reference, automatically converted from a pinned source. Not a manual study or a tested SMASH implementation. Web-specific syntax must not be pasted into Luau.

## Attribution and scope

Original authors: **MDN contributors**. [Canonical page](https://developer.mozilla.org/en-US/docs/Web/API/Screen_Capture_API) · [Pinned source](https://github.com/mdn/content/blob/c6a89971a820ca6b76479a7ffc1b32c09aae2415/files/en-us/web/api/screen_capture_api/index.md) · [Contributor history](https://github.com/mdn/content/commits/c6a89971a820ca6b76479a7ffc1b32c09aae2415/files/en-us/web/api/screen_capture_api/index.md).

Prose and this converted prose derivative: [CC BY-SA 2.5](https://creativecommons.org/licenses/by-sa/2.5/). Code examples have date-dependent CC0 or MIT terms; [complete upstream license](../Records/MDN-LICENSE.txt). Changes: local navigation, provenance metadata, template fallbacks and linked rather than copied media. Dynamic compatibility tables and executable samples are not bundled.

- page-type: `web-api-overview`
- browser-compat: `['api.MediaDevices.getDisplayMedia', 'api.CropTarget', 'api.RestrictionTarget']`
- spec-urls: `['https://w3c.github.io/mediacapture-screen-share/', 'https://screen-share.github.io/element-capture/', 'https://w3c.github.io/mediacapture-region/', 'https://w3c.github.io/mediacapture-surface-control/']`

## Reference text

[MDN DefaultAPISidebar — Screen Capture API](https://developer.mozilla.org/en-US/docs/Web/API/Screen_Capture_API)

The Screen Capture API introduces additions to the existing Media Capture and Streams API to let the user select a screen or portion of a screen (such as a window) to capture as a media stream. This stream can then be recorded or shared with others over the network.

## Screen Capture API concepts and usage

The Screen Capture API is relatively simple to use. Its main method is [MediaDevices.getDisplayMedia()](Web-API-MediaDevices-getDisplayMedia--a364fca208.md), whose job is to ask the user to select a screen or portion of a screen to capture in the form of a [MediaStream](Web-API-MediaStream--61019d13ad.md).

To start capturing video from the screen, you call `getDisplayMedia()` on `navigator.mediaDevices`:

```js
captureStream =
  await navigator.mediaDevices.getDisplayMedia(displayMediaOptions);
```

The [Promise](../web-javascript/Web-JavaScript-Reference-Global_Objects-Promise--2ba1291742.md) returned by `getDisplayMedia()` resolves to a [MediaStream](Web-API-MediaStream--61019d13ad.md) which streams the captured display surface.

See the article [Using the Screen Capture API](Web-API-Screen_Capture_API-Using_Screen_Capture--184d7208d8.md) for a more in-depth look at how to use the API to capture screen contents as a stream.

### Screen capture extensions

The Screen Capture API has additional features that extend its capabilities:

#### Limiting the screen area captured in the stream

- The **Element Capture API** restricts the captured region to a specified rendered DOM element and its descendants.
- The **Region Capture API** crops the captured region to the area of the screen in which a specified DOM element is rendered.

See [Using the Element Capture and Region Capture APIs](Web-API-Screen_Capture_API-Element_Region_Capture--6e96b77b4e.md) to learn more.

#### Controlling the captured screen area

The **Captured Surface Control API** allows the capturing application to provide limited control over the captured display surface, for example zooming and scrolling its contents.

See [Using the Captured Surface Control API](Web-API-Screen_Capture_API-Captured_Surface_Control--183add5fbc.md) to learn more.

## Interfaces

- [BrowserCaptureMediaStreamTrack](https://developer.mozilla.org/en-US/docs/Web/API/BrowserCaptureMediaStreamTrack)
  - : Represents a single video track; extends the [MediaStreamTrack](Web-API-MediaStreamTrack--2bb1ac6396.md) class with methods to limit the part of a self-capture stream (for example, a user's screen or window) that is captured.
- [CaptureController](Web-API-CaptureController--9b4921e5f7.md)
  - : Provides methods that can be used to further manipulate a captured display surface (captured via [MediaDevices.getDisplayMedia()](Web-API-MediaDevices-getDisplayMedia--a364fca208.md)). A `CaptureController` object is associated with a captured display surface by passing it into a `getDisplayMedia()` call as the value of the options object's `controller` property.
- [CropTarget](https://developer.mozilla.org/en-US/docs/Web/API/CropTarget)
  - : Provides a static method, [fromElement()](Web-API-CropTarget-fromElement_static--3142a4087c.md), which returns a [CropTarget](https://developer.mozilla.org/en-US/docs/Web/API/CropTarget) instance that can be used to crop a captured video track to the area in which a specified element is rendered.
- [RestrictionTarget](https://developer.mozilla.org/en-US/docs/Web/API/RestrictionTarget)
  - : Provides a static method, [fromElement()](Web-API-RestrictionTarget-fromElement_static--c69166df05.md), which returns a [RestrictionTarget](https://developer.mozilla.org/en-US/docs/Web/API/RestrictionTarget) instance that can be used to restrict a captured video track to a specified DOM element.

## Additions to the MediaDevices interface

- [MediaDevices.getDisplayMedia()](Web-API-MediaDevices-getDisplayMedia--a364fca208.md)
  - : The `getDisplayMedia()` method is added to the `MediaDevices` interface. Similar to [getUserMedia()](Web-API-MediaDevices-getUserMedia--6061ff2ca4.md), this method creates a promise that resolves with a [MediaStream](Web-API-MediaStream--61019d13ad.md) containing the display area selected by the user, in a format that matches the specified options.

## Additions to existing dictionaries

The Screen Capture API adds properties to the following dictionaries defined by other specifications.

### MediaTrackConstraints

- [MediaTrackConstraints.displaySurface](Web-API-MediaTrackConstraints-displaySurface--43b8cf56d3.md)
  - : A [`ConstrainDOMString`](Web-API-MediaTrackConstraints--c3c44b1a96.md) indicating what type of display surface is to be captured. The value is one of `browser`, `monitor`, or `window`.
- [MediaTrackConstraints.logicalSurface](Web-API-MediaTrackConstraints-logicalSurface--cc52a80d2d.md)
  - : Indicates whether or not the video in the stream represents a logical display surface (that is, one which may not be entirely visible onscreen, or may be completely offscreen). A value of `true` indicates a logical display surface is to be captured.
- [MediaTrackConstraints.suppressLocalAudioPlayback](Web-API-MediaTrackConstraints-suppressLocalAudioPlayback--83f7a0d489.md)
  - : Controls whether the audio playing in a tab will continue to be played out of a user's local speakers when the tab is captured, or whether it will be suppressed. A value of `true` indicates that it will be suppressed.

### MediaStreamTrack.getSettings()

There are additional properties in the object returned by [MediaStreamTrack.getSettings()](Web-API-MediaStreamTrack-getSettings--db5dee0684.md).

- [`cursor`](Web-API-MediaStreamTrack-getSettings--db5dee0684.md)
  - : A string which indicates whether or not the display surface currently being captured includes the mouse cursor, and if so, whether it's only visible while the mouse is in motion or if it's always visible. The value is one of `always`, `motion`, or `never`.
- [`displaySurface`](Web-API-MediaStreamTrack-getSettings--db5dee0684.md)
  - : A string indicating what type of display surface is currently being captured. The value is one of `browser`, `monitor`, or `window`.
- [`logicalSurface`](Web-API-MediaStreamTrack-getSettings--db5dee0684.md)
  - : A boolean value, which is `true` if the video being captured doesn't directly correspond to a single onscreen display area.
- [`suppressLocalAudioPlayback`](Web-API-MediaStreamTrack-getSettings--db5dee0684.md)
  - : A boolean value, which is `true` if the audio being captured is not played out of the user's local speakers.
- [`screenPixelRatio`](Web-API-MediaStreamTrack-getSettings--db5dee0684.md)
  - : A number representing the ratio of the physical size of a pixel on the captured display surface (displayed at its physical resolution) to the logical size of a CSS pixel on the capturing screen (displayed at its logical resolution). It cannot be used as a constraint or capability.

### MediaDevices.getSupportedConstraints()

There are three additional properties in the object returned by [MediaDevices.getSupportedConstraints()](Web-API-MediaDevices-getSupportedConstraints--d75f4cd18a.md).

- `displaySurface`
  - : A boolean, which is `true` if the current environment supports the [MediaTrackConstraints.displaySurface](Web-API-MediaTrackConstraints-displaySurface--43b8cf56d3.md) constraint.
- `logicalSurface`
  - : A boolean, which is `true` if the current environment supports the constraint [MediaTrackConstraints.logicalSurface](Web-API-MediaTrackConstraints-logicalSurface--cc52a80d2d.md).
- `suppressLocalAudioPlayback`
  - : A boolean, which is `true` if the current environment supports the constraint [MediaTrackConstraints.suppressLocalAudioPlayback](Web-API-MediaTrackConstraints-suppressLocalAudioPlayback--83f7a0d489.md).

## Security considerations

Websites that support [Permissions Policy](../web-http/Web-HTTP-Guides-Permissions_Policy--0160633b3a.md) (either using the HTTP [Permissions-Policy](../web-http/Web-HTTP-Reference-Headers-Permissions-Policy--b472a318ae.md) header or the [iframe](../web-html/Web-HTML-Reference-Elements-iframe--10294105bd.md) attribute [`allow`](../web-html/Web-HTML-Reference-Elements-iframe--10294105bd.md)) can specify a desire to use the Screen Capture API using the directive [display-capture](https://developer.mozilla.org/en-US/docs/Web/HTTP/Reference/Headers/Permissions-Policy/display-capture):

```html
<iframe allow="display-capture" src="/some-other-document.html">…</iframe>
```

A site can also specify a desire to use the [Captured Surface Control API](Web-API-Screen_Capture_API-Captured_Surface_Control--183add5fbc.md) via the [captured-surface-control](https://developer.mozilla.org/en-US/docs/Web/HTTP/Reference/Headers/Permissions-Policy/captured-surface-control) directive. Specifically, the [forwardWheel()](Web-API-CaptureController-forwardWheel--9ed7778d30.md), [increaseZoomLevel()](Web-API-CaptureController-increaseZoomLevel--f693a7cae4.md), [decreaseZoomLevel()](Web-API-CaptureController-decreaseZoomLevel--f4ffc88fc0.md), and [resetZoomLevel()](Web-API-CaptureController-resetZoomLevel--e4bdaf9d3e.md) methods are controlled by this directive.

The default allowlist for both directives is `self`, which permits any content within the same origin use Screen Capture.

These methods are considered _powerful features_, which means that even if permission is allowed via a `Permissions-Policy`, the user will still be prompted for permission to use them. The [Permissions API](Web-API-Permissions_API--f6a5cf408a.md) can be used to query the aggregate permission (from both the website and the user) for using the listed features.

In addition, the specification requires that a user has recently interacted with the page to use these features — this means that [transient activation](../glossary/Glossary-Transient_activation--246fe34a03.md) is required. See the individual method pages for more details.

## Specifications

[Specification links — open upstream](https://developer.mozilla.org/en-US/docs/Web/API/Screen_Capture_API)

## Browser compatibility

[Browser compatibility table — open upstream](https://developer.mozilla.org/en-US/docs/Web/API/Screen_Capture_API)

## See also

- [Using the Screen Capture API](Web-API-Screen_Capture_API-Using_Screen_Capture--184d7208d8.md)
- [Using the Element Capture and Region Capture APIs](Web-API-Screen_Capture_API-Element_Region_Capture--6e96b77b4e.md)
- [Using the Captured Surface Control API](Web-API-Screen_Capture_API-Captured_Surface_Control--183add5fbc.md)
- [MediaDevices.getDisplayMedia()](Web-API-MediaDevices-getDisplayMedia--a364fca208.md)
