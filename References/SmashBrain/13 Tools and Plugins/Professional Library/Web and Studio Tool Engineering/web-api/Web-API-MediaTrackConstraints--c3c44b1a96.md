---
title: MDN — MediaTrackConstraints
date: '2026-10-24'
tags:
- research
- studio-knowledge
- mdn
type: imported-reference
source_url: https://developer.mozilla.org/en-US/docs/Web/API/MediaTrackConstraints
source_revision: c6a89971a820ca6b76479a7ffc1b32c09aae2415
source_sha256: 8cf085efb6d0e6ec1ccd06156afdfdf4bed83a0527d78fdfc3b0849a1c3b81d4
review_status: automatically-converted; not individually manually studied
implementation_status: examples not executed
license: CC-BY-SA-2.5 prose; code terms depend on original date
platform: Web APIs and studio tooling; not Roblox APIs
source_prose_words: 1799
---

# MDN — MediaTrackConstraints

Related: [Topic index](INDEX.md) · [Scope and conversion guide](../READ%20ME.md) · [MediaDevices: getDisplayMedia() method](Web-API-MediaDevices-getDisplayMedia--a364fca208.md) · [MediaDevices: getSupportedConstraints() method](Web-API-MediaDevices-getSupportedConstraints--d75f4cd18a.md) · [MediaDevices: getUserMedia() method](Web-API-MediaDevices-getUserMedia--6061ff2ca4.md) · [MediaStreamTrack](Web-API-MediaStreamTrack--2bb1ac6396.md) · [MediaStreamTrack: applyConstraints() method](Web-API-MediaStreamTrack-applyConstraints--207be8176d.md) · [MediaStreamTrack: getConstraints() method](Web-API-MediaStreamTrack-getConstraints--869cb5e0b7.md)

> **Evidence:** licensed primary reference, automatically converted from a pinned source. Not a manual study or a tested SMASH implementation. Web-specific syntax must not be pasted into Luau.

## Attribution and scope

Original authors: **MDN contributors**. [Canonical page](https://developer.mozilla.org/en-US/docs/Web/API/MediaTrackConstraints) · [Pinned source](https://github.com/mdn/content/blob/c6a89971a820ca6b76479a7ffc1b32c09aae2415/files/en-us/web/api/mediatrackconstraints/index.md) · [Contributor history](https://github.com/mdn/content/commits/c6a89971a820ca6b76479a7ffc1b32c09aae2415/files/en-us/web/api/mediatrackconstraints/index.md).

Prose and this converted prose derivative: [CC BY-SA 2.5](https://creativecommons.org/licenses/by-sa/2.5/). Code examples have date-dependent CC0 or MIT terms; [complete upstream license](../Records/MDN-LICENSE.txt). Changes: local navigation, provenance metadata, template fallbacks and linked rather than copied media. Dynamic compatibility tables and executable samples are not bundled.

- page-type: `web-api-interface`
- spec-urls: `['https://w3c.github.io/mediacapture-main/#dom-mediatrackconstraints', 'https://w3c.github.io/mediacapture-screen-share/#extensions-to-mediatrackconstraintset']`

## Reference text

The **`MediaTrackConstraints`** dictionary is used to describe a set of media capabilities and the value or values each can take on.

A constraints dictionary is passed into the [applyConstraints()](Web-API-MediaStreamTrack-applyConstraints--207be8176d.md) method of the [MediaStreamTrack](Web-API-MediaStreamTrack--2bb1ac6396.md) interface to allow a script to establish a set of exact (required) values or ranges and/or preferred values or ranges of values for the track.

The most recently-requested set of custom constraints can be retrieved by calling [getConstraints()](Web-API-MediaStreamTrack-getConstraints--869cb5e0b7.md).

Objects of this type may also be passed to:

- The [MediaDevices.getUserMedia()](Web-API-MediaDevices-getUserMedia--6061ff2ca4.md) method, to specify constraints on a media stream requested from hardware such as a camera or microphone.

- The [MediaDevices.getDisplayMedia()](Web-API-MediaDevices-getDisplayMedia--a364fca208.md) method, to specify constraints on a media stream requested from a screen or window capture.

## Constraints

The following types are used to specify a constraint for a property.
They allow you to specify one or more `exact` values from which one must be the parameter's value, or a set of `ideal` values which should be used if possible.
You can also specify a single value (or an array of values) which the user agent will do its best to match once all more stringent constraints have been applied.

To learn more about how constraints work, see [Capabilities, constraints, and settings](Web-API-Media_Capture_and_Streams_API-Constraints--6ece2e7c33.md).

> [!NOTE]
> `min` and `exact` values are not permitted in constraints used in [MediaDevices.getDisplayMedia()](Web-API-MediaDevices-getDisplayMedia--a364fca208.md) calls — they produce a `TypeError` — but they are allowed in constraints used in [MediaStreamTrack.applyConstraints()](Web-API-MediaStreamTrack-applyConstraints--207be8176d.md) calls.

### ConstrainBoolean

The `ConstrainBoolean` constraint type is used to specify a constraint for a property whose value is a Boolean value.
Its value may either be set to a Boolean (`true` or `false`) or an object containing the following properties:

- `exact`
  - : A Boolean which must be the value of the property.
    If the property can't be set to this value, matching will fail.
- `ideal`
  - : A Boolean specifying an ideal value for the property.
    If possible, this value will be used, but if it's not possible, the user agent will use the closest possible match.

### ConstrainBooleanOrDOMString

The `ConstrainBooleanOrDOMString` constraint type is used to specify a constraint for a property whose value is a Boolean or string value. It can take values as specified in the [`ConstrainBoolean`](#constrainboolean) and [`ConstrainDOMString`](#constraindomstring) sections.

### ConstrainDouble

The `ConstrainDouble` constraint type is used to specify a constraint for a property whose value is a double-precision floating-point number.
Its value may either be set to a number or an object containing the following properties:

- `max`
  - : A decimal number specifying the largest permissible value of the property it describes.
    If the value cannot remain equal to or less than this value, matching will fail.
- `min`
  - : A decimal number specifying the smallest permissible value of the property it describes.
    If the value cannot remain equal to or greater than this value, matching will fail.
- `exact`
  - : A decimal number specifying a specific, required, value the property must have to be considered acceptable.
- `ideal`
  - : A decimal number specifying an ideal value for the property.
    If possible, this value will be used, but if it's not possible, the user agent will use the closest possible match.

### ConstrainDOMString

The `ConstrainDOMString` constraint type is used to specify a constraint for a property whose value is a string.
Its value may either be set to a string, an array of strings, or an object containing the following properties:

- `exact`
  - : A string or an array of strings, one of which must be the value of the property.
    If the property can't be set to one of the listed values, matching will fail.
- `ideal`
  - : A string or an array of strings, specifying ideal values for the property.
    If possible, one of the listed values will be used, but if it's not possible, the user agent will use the closest possible match.

### ConstrainULong

The `ConstrainULong` constraint type is used to specify a constraint for a property whose value is an integer.
Its value may either be set to a number or an object containing the following properties:

- `max`
  - : An integer specifying the largest permissible value of the property it describes.
    If the value cannot remain equal to or less than this value, matching will fail.
- `min`
  - : An integer specifying the smallest permissible value of the property it describes.
    If the value cannot remain equal to or greater than this value, matching will fail.
- `exact`
  - : An integer specifying a specific, required, value the property must have to be considered acceptable.
- `ideal`
  - : An integer specifying an ideal value for the property.
    If possible, this value will be used, but if it's not possible, the user agent will use the closest possible match.

## Instance properties

Some combination—but not necessarily all—of the following properties will exist on the object.
This may be because a given browser doesn't support the property, or because it doesn't apply
For example, because [RTP](https://developer.mozilla.org/en-US/docs/Glossary/RTP) doesn't provide some of these values during negotiation of a WebRTC connection, a track associated with a [RTCPeerConnection](Web-API-RTCPeerConnection--b0bba0765f.md) will not include certain values, such as [facingMode](Web-API-MediaTrackConstraints-facingMode--5e8cc588fc.md) or [groupId](Web-API-MediaTrackConstraints-groupId--2aabae44a6.md).

### Instance properties of all media tracks

- [deviceId](Web-API-MediaTrackConstraints-deviceId--284db09f98.md)
  - : A [`ConstrainDOMString`](#constraindomstring) object specifying a device ID or an array of device IDs which are acceptable and/or required.
- [groupId](Web-API-MediaTrackConstraints-groupId--2aabae44a6.md)
  - : A [`ConstrainDOMString`](#constraindomstring) object specifying a group ID or an array of group IDs which are acceptable and/or required.

### Instance properties of audio tracks

- [autoGainControl](Web-API-MediaTrackConstraints-autoGainControl--145feb8c73.md)
  - : A [`ConstrainBoolean`](#constrainboolean) object which specifies whether automatic gain control is preferred and/or required.
- [channelCount](Web-API-MediaTrackConstraints-channelCount--365750667d.md)
  - : A [`ConstrainULong`](#constrainulong) specifying the channel count or range of channel counts which are acceptable and/or required.
- [echoCancellation](Web-API-MediaTrackConstraints-echoCancellation--0fc3f8777d.md)
  - : A [`ConstrainBooleanOrDOMString`](#constrainbooleanordomstring) object specifying whether or not echo cancellation is preferred and/or required, and if supported, what type.
- [latency](Web-API-MediaTrackConstraints-latency--1f0a2ec4e7.md)
  - : A [`ConstrainDouble`](#constraindouble) specifying the latency or range of latencies which are acceptable and/or required.
- [noiseSuppression](Web-API-MediaTrackConstraints-noiseSuppression--f79658c591.md)
  - : A [`ConstrainBoolean`](#constrainboolean) which specifies whether noise suppression is preferred and/or required.
- [sampleRate](Web-API-MediaTrackConstraints-sampleRate--6ccc8e7834.md)
  - : A [`ConstrainULong`](#constrainulong) specifying the sample rate or range of sample rates which are acceptable and/or required.
- [sampleSize](Web-API-MediaTrackConstraints-sampleSize--59fa69ac9b.md)
  - : A [`ConstrainULong`](#constrainulong) specifying the sample size or range of sample sizes which are acceptable and/or required.
- [volume](https://developer.mozilla.org/en-US/docs/Web/API/MediaTrackConstraints/volume) *[deprecated]* [Upstream template: Non-standard_Inline]
  - : A [`ConstrainDouble`](#constraindouble) specifying the volume or range of volumes which are acceptable and/or required.

### Instance properties of image tracks

- `whiteBalanceMode`
  - : A [String](../web-javascript/Web-JavaScript-Reference-Global_Objects-String--f51671f85b.md) specifying one of `"none"`, `"manual"`, `"single-shot"`, or `"continuous"`.
- `exposureMode`
  - : A [String](../web-javascript/Web-JavaScript-Reference-Global_Objects-String--f51671f85b.md) specifying one of `"none"`, `"manual"`, `"single-shot"`, or `"continuous"`.
- `focusMode`
  - : A [String](../web-javascript/Web-JavaScript-Reference-Global_Objects-String--f51671f85b.md) specifying one of `"none"`, `"manual"`, `"single-shot"`, or `"continuous"`.
- `pointsOfInterest`
  - : The pixel coordinates on the sensor of one or more points of interest.
    This is either an object in the form { x:_value_, y:_value_ } or an array of such objects, where _value_ is a double-precision integer.
- `exposureCompensation`
  - : A [`ConstrainDouble`](#constraindouble) (a double-precision integer) specifying f-stop adjustment by up to ±3.
- `colorTemperature`
  - : A [`ConstrainDouble`](#constraindouble) (a double-precision integer) specifying a desired color temperature in degrees kelvin.
- `iso`
  - : A [`ConstrainDouble`](#constraindouble) (a double-precision integer) specifying a desired iso setting.
- `brightness`
  - : A [`ConstrainDouble`](#constraindouble) (a double-precision integer) specifying a desired brightness setting.
- `contrast`
  - : A [`ConstrainDouble`](#constraindouble) (a double-precision integer) specifying the degree of difference between light and dark.
- `saturation`
  - : A [`ConstrainDouble`](#constraindouble) (a double-precision integer) specifying the degree of color intensity.
- `sharpness`
  - : A [`ConstrainDouble`](#constraindouble) (a double-precision integer) specifying the intensity of edges.
- `focusDistance`
  - : A [`ConstrainDouble`](#constraindouble) (a double-precision integer) specifying distance to a focused object.
- `zoom`
  - : A [`ConstrainDouble`](#constraindouble) (a double-precision integer) specifying the desired focal length.
- `torch`
  - : A boolean value defining whether the fill light is continuously connected, meaning it stays on as long as the track is active.

### Instance properties of video tracks

- [aspectRatio](Web-API-MediaTrackConstraints-aspectRatio--7f00590c5c.md)
  - : A [`ConstrainDouble`](#constraindouble) specifying the video [aspect ratio](https://developer.mozilla.org/en-US/docs/Glossary/aspect%20ratio) or range of aspect ratios which are acceptable and/or required.
- [facingMode](Web-API-MediaTrackConstraints-facingMode--5e8cc588fc.md)
  - : A [`ConstrainDOMString`](#constraindomstring) object specifying a facing or an array of facings which are acceptable and/or required.
- [frameRate](Web-API-MediaTrackConstraints-frameRate--fb6fe9e561.md)
  - : A [`ConstrainDouble`](#constraindouble) specifying the frame rate or range of frame rates which are acceptable and/or required.
- [height](Web-API-MediaTrackConstraints-height--acc2471fa3.md)
  - : A [`ConstrainULong`](#constrainulong) specifying the video height or range of heights which are acceptable and/or required.
- [width](Web-API-MediaTrackConstraints-width--7b6c9ea077.md)
  - : A [`ConstrainULong`](#constrainulong) specifying the video width or range of widths which are acceptable and/or required.
- `resizeMode`
  - : A [`ConstrainDOMString`](#constraindomstring) object specifying a mode or an array of modes the UA can use to derive the resolution and frame rate of a video track.
    Allowed values are:
    - `crop-and-scale`
      - : The user agent can use cropping and downscaling of resolution or frame rate on the raw output from the hardware/OS, in order to satisfy other constraints.
        This constraint allows developers to get a downscaled video even if the particular format indicated by their constraints is not natively supported by the hardware.
    - `none`
      - : The user agent uses the resolution provided by the underlying hardware, such as a camera or its driver, or the OS.

    If `resizeMode` is unspecified the browser will choose a resolution based on a [fitness distance](https://w3c.github.io/mediacapture-main/#dfn-fitness-distance) that considers the specified constraints and _both_ of the allowed values.

### Instance properties of shared screen tracks

These constraints apply to the `video` property of the object passed into [getDisplayMedia()](Web-API-MediaDevices-getDisplayMedia--a364fca208.md) to obtain a stream for screen sharing.

- [displaySurface](Web-API-MediaTrackConstraints-displaySurface--43b8cf56d3.md)
  - : A [`ConstrainDOMString`](#constraindomstring) which specifies the types of display surface that may be selected by the user.
    This may be a single one of the following strings, or a list of them to allow multiple source surfaces:
    - `browser`
      - : The stream contains the contents of a single browser tab selected by the user.
    - `monitor`
      - : The stream's video track contains the entire contents of one or more of the user's screens.
    - `window`
      - : The stream contains a single window selected by the user for sharing.

- [logicalSurface](Web-API-MediaTrackConstraints-logicalSurface--cc52a80d2d.md)
  - : A [`ConstrainBoolean`](#constrainboolean) value which may contain a single Boolean value or a set of them, indicating whether or not to allow the user to choose source surfaces which do not directly correspond to display areas.
    These may include backing buffers for windows to allow capture of window contents that are hidden by other windows in front of them, or buffers containing larger documents that need to be scrolled through to see the entire contents in their windows.

- [suppressLocalAudioPlayback](Web-API-MediaTrackConstraints-suppressLocalAudioPlayback--83f7a0d489.md) *[experimental]*
  - : A [`ConstrainBoolean`](#constrainboolean) value describing the requested or mandatory constraints placed upon the value of the [`suppressLocalAudioPlayback`](Web-API-MediaStreamTrack-getSettings--db5dee0684.md) constrainable property.
    This property controls whether the audio playing in a tab will continue to be played out of a user's local speakers when the tab is captured.

- [restrictOwnAudio](Web-API-MediaTrackConstraints-restrictOwnAudio--0ed4e18976.md) *[experimental]*
  - : A [`ConstrainBoolean`](#constrainboolean) value that specifies the requested or mandatory constraints placed on the value of the [`restrictOwnAudio`](Web-API-MediaStreamTrack-getSettings--db5dee0684.md) constrainable property.
    This property controls whether the system audio originating from the capturing tab is filtered out of the screen capture.

## Specifications

[Specification links — open upstream](https://developer.mozilla.org/en-US/docs/Web/API/MediaTrackConstraints)

## See also

- [Media Capture and Streams API](Web-API-Media_Capture_and_Streams_API--10b7810a4d.md)
- [Capabilities, constraints, and settings](Web-API-Media_Capture_and_Streams_API-Constraints--6ece2e7c33.md)
- [Screen Capture API](Web-API-Screen_Capture_API--a1d20ba07f.md)
- [Using the Screen Capture API](Web-API-Screen_Capture_API-Using_Screen_Capture--184d7208d8.md)
- [MediaStreamTrack.getConstraints()](Web-API-MediaStreamTrack-getConstraints--869cb5e0b7.md)
- [MediaStreamTrack.applyConstraints()](Web-API-MediaStreamTrack-applyConstraints--207be8176d.md)
- [MediaDevices.getUserMedia()](Web-API-MediaDevices-getUserMedia--6061ff2ca4.md)
- [MediaDevices.getDisplayMedia()](Web-API-MediaDevices-getDisplayMedia--a364fca208.md)
- [MediaDevices.getSupportedConstraints()](Web-API-MediaDevices-getSupportedConstraints--d75f4cd18a.md)
- [MediaStreamTrack.getSettings()](Web-API-MediaStreamTrack-getSettings--db5dee0684.md)
