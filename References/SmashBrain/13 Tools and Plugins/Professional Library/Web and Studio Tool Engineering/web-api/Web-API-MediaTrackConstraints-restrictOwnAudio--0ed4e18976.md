---
title: 'MDN — MediaTrackConstraints: restrictOwnAudio property'
date: '2026-10-24'
tags:
- research
- studio-knowledge
- mdn
type: imported-reference
source_url: https://developer.mozilla.org/en-US/docs/Web/API/MediaTrackConstraints/restrictOwnAudio
source_revision: c6a89971a820ca6b76479a7ffc1b32c09aae2415
source_sha256: 0ad1aa36174901279603b53a84f4a3eaa5c19f79bcefbe638e10f444e37520a6
review_status: automatically-converted; not individually manually studied
implementation_status: examples not executed
license: CC-BY-SA-2.5 prose; code terms depend on original date
platform: Web APIs and studio tooling; not Roblox APIs
source_prose_words: 332
upstream_status:
- experimental
---

# MDN — MediaTrackConstraints: restrictOwnAudio property

Related: [Topic index](INDEX.md) · [Scope and conversion guide](../READ%20ME.md) · [MediaDevices: getDisplayMedia() method](Web-API-MediaDevices-getDisplayMedia--a364fca208.md) · [MediaDevices: getSupportedConstraints() method](Web-API-MediaDevices-getSupportedConstraints--d75f4cd18a.md) · [MediaStreamTrack](Web-API-MediaStreamTrack--2bb1ac6396.md) · [MediaStreamTrack: getSettings() method](Web-API-MediaStreamTrack-getSettings--db5dee0684.md) · [MediaTrackConstraints](Web-API-MediaTrackConstraints--c3c44b1a96.md) · [Media Capture and Streams API (Media Stream)](Web-API-Media_Capture_and_Streams_API--10b7810a4d.md)

> **Evidence:** licensed primary reference, automatically converted from a pinned source. Not a manual study or a tested SMASH implementation. Web-specific syntax must not be pasted into Luau.

## Attribution and scope

Original authors: **MDN contributors**. [Canonical page](https://developer.mozilla.org/en-US/docs/Web/API/MediaTrackConstraints/restrictOwnAudio) · [Pinned source](https://github.com/mdn/content/blob/c6a89971a820ca6b76479a7ffc1b32c09aae2415/files/en-us/web/api/mediatrackconstraints/restrictownaudio/index.md) · [Contributor history](https://github.com/mdn/content/commits/c6a89971a820ca6b76479a7ffc1b32c09aae2415/files/en-us/web/api/mediatrackconstraints/restrictownaudio/index.md).

Prose and this converted prose derivative: [CC BY-SA 2.5](https://creativecommons.org/licenses/by-sa/2.5/). Code examples have date-dependent CC0 or MIT terms; [complete upstream license](../Records/MDN-LICENSE.txt). Changes: local navigation, provenance metadata, template fallbacks and linked rather than copied media. Dynamic compatibility tables and executable samples are not bundled.

- page-type: `web-api-instance-property`
- browser-compat: `api.MediaStreamTrack.applyConstraints.restrictOwnAudio_constraint`

## Reference text

[MDN SeeCompatTable](https://developer.mozilla.org/en-US/docs/Web/API/MediaTrackConstraints/restrictOwnAudio)

The [MediaTrackConstraints](Web-API-MediaTrackConstraints--c3c44b1a96.md) dictionary's **`restrictOwnAudio`** property is a [`ConstrainBoolean`](Web-API-MediaTrackConstraints--c3c44b1a96.md) that specifies the requested or mandatory constraints placed on the value of the [`restrictOwnAudio`](Web-API-MediaStreamTrack-getSettings--db5dee0684.md) constrainable property.

This property controls whether system audio originating from the capturing tab is filtered out of screen capture, allowing for cleaner screen recordings in some cases. For example, if the capturing web page itself is playing embedded audio or video, that audio would be included in the capture. Since this could lead to an undesirable echo or interfere with the intended audio sources from other tabs or applications, removing it from the capture is desirable.

If needed, you can determine whether or not this constraint is supported by checking
the value of [`restrictOwnAudio`](Web-API-MediaDevices-getSupportedConstraints--d75f4cd18a.md), as returned
by [MediaDevices.getSupportedConstraints()](Web-API-MediaDevices-getSupportedConstraints--d75f4cd18a.md). However,
this is rarely necessary since browsers typically ignore any constraints they don't recognize.

## Value

A [`ConstrainBoolean`](Web-API-MediaTrackConstraints--c3c44b1a96.md) value.

If the value is `true`, the user agent will attempt to remove any audio originating from the tab that called [MediaDevices.getDisplayMedia()](Web-API-MediaDevices-getDisplayMedia--a364fca208.md) to initiate screen capture. If removal of audio via processing fails, the user agent may exclude all audio originating from the capturing tab.

> [!NOTE]
> If the captured display surface doesn't include system audio, this setting will have no effect.

If the value is given as `exact`, that field's boolean value indicates an exact requirement for the `restrictOwnAudio` feature; if the user agent can't meet this requirement, the request will result in an error.

If the value is `false`, the user agent will not attempt to restrict any system audio originating from the capturing tab.

## Examples

```js
let isCapturingTabSystemAudioRestricted = displayStream
  .getAudioTracks()[0]
  .getSettings().restrictOwnAudio;
```

The [Constraint exerciser](Web-API-Media_Capture_and_Streams_API-Constraints--6ece2e7c33.md) example shows how to use media track constraints.

## Specifications

[Specification links — open upstream](https://developer.mozilla.org/en-US/docs/Web/API/MediaTrackConstraints/restrictOwnAudio)

## Browser compatibility

[Browser compatibility table — open upstream](https://developer.mozilla.org/en-US/docs/Web/API/MediaTrackConstraints/restrictOwnAudio)

## See also

- [Media Capture and Streams API](Web-API-Media_Capture_and_Streams_API--10b7810a4d.md)
- [Capabilities, constraints, and settings](Web-API-Media_Capture_and_Streams_API-Constraints--6ece2e7c33.md)
- [MediaTrackConstraints](Web-API-MediaTrackConstraints--c3c44b1a96.md)
- [MediaDevices.getSupportedConstraints()](Web-API-MediaDevices-getSupportedConstraints--d75f4cd18a.md)
- [MediaStreamTrack](Web-API-MediaStreamTrack--2bb1ac6396.md)
