---
title: 'MDN — MediaDevices: getDisplayMedia() method'
date: '2026-10-24'
tags:
- research
- studio-knowledge
- mdn
type: imported-reference
source_url: https://developer.mozilla.org/en-US/docs/Web/API/MediaDevices/getDisplayMedia
source_revision: c6a89971a820ca6b76479a7ffc1b32c09aae2415
source_sha256: 2cd5e4ff9c70613979a37ba13d32048597854135582a8e1441d4e856a77e7047
review_status: automatically-converted; not individually manually studied
implementation_status: examples not executed
license: CC-BY-SA-2.5 prose; code terms depend on original date
platform: Web APIs and studio tooling; not Roblox APIs
source_prose_words: 1423
---

# MDN — MediaDevices: getDisplayMedia() method

Related: [Topic index](INDEX.md) · [Scope and conversion guide](../READ%20ME.md) · [CaptureController](Web-API-CaptureController--9b4921e5f7.md) · [DOMException](Web-API-DOMException--e2b088cb9e.md) · [MediaDevices](Web-API-MediaDevices--b5cbc18a23.md) · [MediaDevices: getUserMedia() method](Web-API-MediaDevices-getUserMedia--6061ff2ca4.md) · [MediaStream](Web-API-MediaStream--61019d13ad.md) · [MediaStream Recording API](Web-API-MediaStream_Recording_API--de99f33d53.md)

> **Evidence:** licensed primary reference, automatically converted from a pinned source. Not a manual study or a tested SMASH implementation. Web-specific syntax must not be pasted into Luau.

## Attribution and scope

Original authors: **MDN contributors**. [Canonical page](https://developer.mozilla.org/en-US/docs/Web/API/MediaDevices/getDisplayMedia) · [Pinned source](https://github.com/mdn/content/blob/c6a89971a820ca6b76479a7ffc1b32c09aae2415/files/en-us/web/api/mediadevices/getdisplaymedia/index.md) · [Contributor history](https://github.com/mdn/content/commits/c6a89971a820ca6b76479a7ffc1b32c09aae2415/files/en-us/web/api/mediadevices/getdisplaymedia/index.md).

Prose and this converted prose derivative: [CC BY-SA 2.5](https://creativecommons.org/licenses/by-sa/2.5/). Code examples have date-dependent CC0 or MIT terms; [complete upstream license](../Records/MDN-LICENSE.txt). Changes: local navigation, provenance metadata, template fallbacks and linked rather than copied media. Dynamic compatibility tables and executable samples are not bundled.

- page-type: `web-api-instance-method`
- browser-compat: `api.MediaDevices.getDisplayMedia`

## Reference text

*[secure context required]*

The **`getDisplayMedia()`** method of the [MediaDevices](Web-API-MediaDevices--b5cbc18a23.md) interface prompts the user to select and grant permission to capture the contents of a display or portion thereof (such as a window) as a [MediaStream](Web-API-MediaStream--61019d13ad.md).

The resulting stream can then be recorded using the [MediaStream Recording API](Web-API-MediaStream_Recording_API--de99f33d53.md) or transmitted as part of a [WebRTC](Web-API-WebRTC_API--69874c4967.md) session.

See [Using the Screen Capture API](Web-API-Screen_Capture_API-Using_Screen_Capture--184d7208d8.md) for more details and an example.

## Syntax

```js-nolint
getDisplayMedia()
getDisplayMedia(options)
```

### Parameters

- `options` *[optional]*
  - : An object specifying requirements for the returned [MediaStream](Web-API-MediaStream--61019d13ad.md).
    The options for `getDisplayMedia()` work in the same as the [constraints](Web-API-MediaDevices-getUserMedia--6061ff2ca4.md) for the [MediaDevices.getUserMedia()](Web-API-MediaDevices-getUserMedia--6061ff2ca4.md) method, although in that case only `audio` and `video` can be specified.
    The list of possible option properties for `getDisplayMedia()` is as follows:
    - `video` *[optional]*
      - : A boolean or a [MediaTrackConstraints](Web-API-MediaTrackConstraints--c3c44b1a96.md) instance; the default value is `true`.
        If this option is omitted or set to `true`, the returned [MediaStream](Web-API-MediaStream--61019d13ad.md) will contain a video track.
        Since `getDisplayMedia()` requires a video track, if this option is set to `false` the promise will reject with a `TypeError`.
    - `audio` *[optional]*
      - : A boolean or a [MediaTrackConstraints](Web-API-MediaTrackConstraints--c3c44b1a96.md) instance; the default value is `false`.
        A value of `true` indicates that the returned [MediaStream](Web-API-MediaStream--61019d13ad.md) will contain an audio track, if audio is supported and available for the display surface chosen by the user.
    - `controller` *[experimental]* *[optional]*
      - : A [CaptureController](Web-API-CaptureController--9b4921e5f7.md) object instance containing methods that can be used to further manipulate the capture session if included.
    - `monitorTypeSurfaces` *[experimental]* *[optional]*
      - : An enumerated value specifying whether the browser should offer entire screens in the screen capture options presented to the user alongside tab and window options.
        This option is intended to protect companies from leakage of private information through employee error when using video conferencing apps.
        Possible values are:
        - `include`: Hints that the browser should include screen options.
        - `exclude`: Hints that screen options should be excluded.

        > [!NOTE]
        > You cannot set `monitorTypeSurfaces: "exclude"` at the same time as [`displaySurface: "monitor"`](Web-API-MediaTrackConstraints-displaySurface--43b8cf56d3.md) as the two settings are contradictory.
        > Trying to do so will result in the `getDisplayMedia()` call failing with a `TypeError`.

    - `preferCurrentTab` [Upstream template: non-standard_inline] *[experimental]* *[optional]*
      - : A boolean; a value of `true` instructs the browser to offer the current tab as the most prominent capture source, that is, as a separate "This Tab" option in the "Choose what to share" options presented to the user.
        This is useful as many app types generally just want to share the current tab.
        For example, a slide deck app might want to let the user stream the current tab containing the presentation to a virtual conference.
    - `selfBrowserSurface` *[experimental]* *[optional]*
      - : An enumerated value specifying whether the browser should allow the user to select the current tab for capture.
        This helps to avoid the "infinite hall of mirrors" effect experienced when a video conferencing app inadvertently shares its own display.
        Possible values are:
        - `include`: Hints that the browser should include the current tab in the choices offered for capture.
        - `exclude`: Hints that the current tab should be excluded from the choices.
    - `surfaceSwitching` *[experimental]* *[optional]*
      - : An enumerated value specifying whether the browser should display a control to allow the user to dynamically switch the shared tab during screen-sharing.
        This is more convenient than having to go through the whole sharing process again each time a user wants to switch the shared tab.
        Possible values are:
        - `include`: Hints that the browser should include the control.
        - `exclude`: Hints that the control should not be shown.
    - `systemAudio` *[experimental]* *[optional]*
      - : An enumerated value that hints whether the browser should include system audio among the possible audio sources offered to the user when a monitor is shared.
        Possible values are:
        - `include`: Hints that the browser should include the system audio in the list of choices.
        - `exclude`: Hints that system audio should be excluded from the choices shown.

        Browsers may ignore this hint and determine which audio sources to offer, sometimes based on operating system constraints.
        For this reason the returned stream might contain no audio track even when `audio` is `true` and `systemAudio` is `include`.
        In Chrome ([documentation](https://developer.chrome.com/docs/web-platform/screen-sharing-controls#systemAudio)), `systemAudio: "include"` does not guarantee that system audio will be available, but `systemAudio: "exclude"` prevents system audio from being offered when sharing a screen (audio from a shared browser tab or window may still be available).
    - `windowAudio` *[experimental]* *[optional]*
      - : An enumerated value that hints to the browser what audio sharing option the user should be presented with alongside window sharing options. Possible values are:
        - `exclude`: Hints that audio should not be shareable when a window sharing option is chosen.
        - `window`: Hints that when a window sharing option is chosen, only audio originating from that window should be shared.
        - `system`: Hints that when a window sharing option is chosen, all system audio should be shared.

> [!NOTE]
> For most of these options, a default value is not mandated by the spec. For standalone options, where a default is not mentioned, see the [Browser compatibility](#browser_compatibility) section for browser-specific defaults.

> [!NOTE]
> See the article [Capabilities, constraints, and settings](Web-API-Media_Capture_and_Streams_API-Constraints--6ece2e7c33.md) for a lot more detail on how these options work.

### Return value

A [Promise](../web-javascript/Web-JavaScript-Reference-Global_Objects-Promise--2ba1291742.md) that resolves to a [MediaStream](Web-API-MediaStream--61019d13ad.md) containing a video track whose contents come from a user-selected screen area, as well as an optional audio track.

> [!NOTE]
> Browser support for audio tracks varies, both in terms of whether or not they're supported at all by the media recorder and in terms of the audio sources supported.
> Check the [compatibility table](#browser_compatibility) for details for each browser.

### Exceptions

- `AbortError` [DOMException](Web-API-DOMException--e2b088cb9e.md)
  - : Thrown if an error or failure does not match any of the other exceptions listed here.
- `InvalidStateError` [DOMException](Web-API-DOMException--e2b088cb9e.md)
  - : Thrown if the call to `getDisplayMedia()` was not made from code running due to a [transient activation](https://developer.mozilla.org/en-US/docs/Glossary/transient%20activation), such as an event handler.
    Or if the browser context is not fully active or does not focused.
    Or if the `controller` options has been already used in creating another [MediaStream](Web-API-MediaStream--61019d13ad.md).
- `NotAllowedError` [DOMException](Web-API-DOMException--e2b088cb9e.md)
  - : Thrown if the permission to access a screen area was denied by the user, or the current browsing instance is not permitted access to screen sharing (for example by a [Permissions Policy](../web-http/Web-HTTP-Guides-Permissions_Policy--0160633b3a.md)).
- `NotFoundError` [DOMException](Web-API-DOMException--e2b088cb9e.md)
  - : Thrown if no sources of screen video are available for capture.
- `NotReadableError` [DOMException](Web-API-DOMException--e2b088cb9e.md)
  - : Thrown if the user selected a screen, window, tab, or another source of screen data, but a hardware or operating system level error or lockout occurred, preventing the sharing of the selected source.
- `OverconstrainedError` [DOMException](Web-API-DOMException--e2b088cb9e.md)
  - : Thrown if, after creating the stream, applying any specified constraints fails because no compatible stream could be generated.
- [TypeError](../web-javascript/Web-JavaScript-Reference-Global_Objects-TypeError--6d994e6ace.md)
  - : Thrown if the specified `options` include values that are not permitted when calling `getDisplayMedia()`, for example a `video` property set to false, or if any specified [MediaTrackConstraints](Web-API-MediaTrackConstraints--c3c44b1a96.md) are not permitted.
    `min` and `exact` values are not permitted in constraints used in `getDisplayMedia()` calls.

## Security

Because `getDisplayMedia()` could be used in nefarious ways, it can be a source of significant privacy and security concerns.
For that reason, the specification details measures browsers are required to take in order to fully support `getDisplayMedia()`.

- The specified options can't be used to limit the choices available to the user.
  Instead, they must be applied after the user chooses a source, in order to generate output that matches the options.
- The go-ahead permission to use `getDisplayMedia()` cannot be persisted for reuse.
  The user must be prompted for permission every time.
- [Transient user activation](../web-security/Web-Security-Defenses-User_activation--971dd5fee9.md) is required.
  The user has to interact with the page or a UI element in order for this feature to work.
- Browsers are encouraged to provide a warning to users about sharing displays or windows that contain browsers, and to keep a close eye on what other content might be getting captured and shown to other users.

## Examples

In the example below a `startCapture()` method is created, which initiates screen capture given a set of options specified by the `displayMediaOptions` parameter.

```js
const displayMediaOptions = {
  video: {
    displaySurface: "browser",
  },
  audio: {
    suppressLocalAudioPlayback: false,
  },
  preferCurrentTab: false,
  selfBrowserSurface: "exclude",
  systemAudio: "include",
  surfaceSwitching: "include",
  monitorTypeSurfaces: "include",
};

async function startCapture(displayMediaOptions) {
  let captureStream;

  try {
    captureStream =
      await navigator.mediaDevices.getDisplayMedia(displayMediaOptions);
  } catch (err) {
    console.error(`Error: ${err}`);
  }
  return captureStream;
}
```

This uses [await](../web-javascript/Web-JavaScript-Reference-Operators-await--a592a78f72.md) to asynchronously wait for `getDisplayMedia()` to resolve with a [MediaStream](Web-API-MediaStream--61019d13ad.md) which contains the display contents as requested by the specified options.
The stream is then returned to the caller for use, perhaps for adding to a WebRTC call using [RTCPeerConnection.addTrack()](Web-API-RTCPeerConnection-addTrack--e62c53e13c.md) to add the video track from the stream.

> [!NOTE]
> The [Screen sharing controls](https://chrome.dev/screen-sharing-controls/) demo provides a complete implementation that allows you to create a screen capture with your choice of `getDisplayMedia()` constraints and options.

## Specifications

[Specification links — open upstream](https://developer.mozilla.org/en-US/docs/Web/API/MediaDevices/getDisplayMedia)

## Browser compatibility

[Browser compatibility table — open upstream](https://developer.mozilla.org/en-US/docs/Web/API/MediaDevices/getDisplayMedia)

## See also

- [Screen Capture API](Web-API-Screen_Capture_API--a1d20ba07f.md)
- [Using the Screen Capture API](Web-API-Screen_Capture_API-Using_Screen_Capture--184d7208d8.md)
- [Media Capture and Streams API](Web-API-Media_Capture_and_Streams_API--10b7810a4d.md)
- [WebRTC API](Web-API-WebRTC_API--69874c4967.md)
- [getUserMedia()](Web-API-MediaDevices-getUserMedia--6061ff2ca4.md): Capturing media from a
  camera and/or microphone
